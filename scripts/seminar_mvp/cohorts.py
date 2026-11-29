"""Input contract and descriptive aggregates for the ABIDE I seminar audit."""

import csv
import hashlib
import io
from collections import Counter
from dataclasses import dataclass
from decimal import Decimal

GROUPS = (("1", "1"), ("1", "2"), ("2", "1"), ("2", "2"))
GROUP_LABELS = ("ASD masculino", "ASD femenino", "Control masculino", "Control femenino")
FIELDS = (
    "SUB_ID", "FILE_ID", "SITE_ID", "DX_GROUP", "SEX", "AGE_AT_SCAN",
    "both_hemispheres", "n_regions_available", "complete_68_regions",
    "invalid_thickness_values", "qc_anat_rater_2", "qc_anat_rater_3",
)
MISSING = {"", "NA", "N/A", "-9999", "-9999.0"}
AGE_STEP = 2


@dataclass(frozen=True)
class Participant:
    site: str
    group: tuple[str, str]
    age: Decimal | None
    complete: bool
    invalid: bool
    anatomy: str

    def missing(self):
        return (
            self.age is None, not self.site, not self.group[0], not self.group[1],
        )


def clean(value):
    value = value.strip()
    return "" if value.upper() in MISSING else value


def read_input(path):
    data = path.read_bytes()
    reader = csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""))
    header = reader.fieldnames or []
    if len(set(header)) != len(header) or not set(FIELDS).issubset(header):
        raise ValueError("El derivado tiene encabezados duplicados o le faltan campos requeridos.")
    rows, subjects, files = [], set(), set()
    for record in reader:
        try:
            if None in record or any(value is None for value in record.values()):
                raise ValueError("Número de campos incompatible con el encabezado.")
            subject, file_id, site, dx, sex, age_text, bilateral, n_regions, complete, invalid, qa2, qa3 = (
                clean(record[field]) for field in FIELDS
            )
            if not subject or not file_id or file_id == "no_filename":
                raise ValueError("Identificador requerido ausente.")
            if subject in subjects or file_id in files:
                raise ValueError("Identificador de persona o archivo duplicado.")
            if dx not in ("", "1", "2") or sex not in ("", "1", "2"):
                raise ValueError("Código de diagnóstico o sexo desconocido.")
            age = Decimal(age_text) if age_text else None
            if age is not None and (not age.is_finite() or age < 0):
                raise ValueError("Edad inválida.")
            n_regions, invalid = int(n_regions), int(invalid)
            if (bilateral != "1" or not 0 <= invalid <= n_regions <= 68
                    or complete != str(int(n_regions == 68))):
                raise ValueError("Banderas de integridad contradictorias.")
        except ArithmeticError:
            raise ValueError(f"Fila {reader.line_num}: edad inválida.") from None
        except ValueError as error:
            # int() errors may echo raw input. Keep errors free of individual values.
            reason = "Entero inválido en banderas." if type(error) is ValueError and (
                str(error).startswith("invalid literal")
            ) else str(error)
            raise ValueError(f"Fila {reader.line_num}: {reason}") from None
        subjects.add(subject)
        files.add(file_id)
        anatomy = "missing" if not qa2 or not qa3 else "ok" if qa2 == qa3 == "OK" else "non_ok"
        rows.append(Participant(site, (dx, sex), age, complete == "1", invalid > 0, anatomy))
    if not rows:
        raise ValueError("El derivado bilateral está vacío.")
    return rows, hashlib.sha256(data).hexdigest()


def percentile(ordered_ages, percent):
    index = Decimal(len(ordered_ages) - 1) * percent / 100
    lower = int(index)
    upper = min(lower + 1, len(ordered_ages) - 1)
    return ordered_ages[lower] + (index - lower) * (ordered_ages[upper] - ordered_ages[lower])


def age_bin(age):
    return None if age is None else int(age // AGE_STEP) * AGE_STEP


def define_cohorts(rows):
    complete = [row for row in rows if row.complete and not row.invalid]
    ages = sorted(row.age for row in complete if row.age is not None)
    bounds = (percentile(ages, 10), percentile(ages, 90)) if ages else None
    window = [row for row in complete if row.age is not None and bounds[0] <= row.age <= bounds[1]]
    anatomy = [row for row in complete if row.anatomy == "ok"]
    flow = {
        "bilateral": {"included": len(rows)},
        "complete": {
            "included": len(complete),
            "regions_incomplete_only": sum(not row.complete and not row.invalid for row in rows),
            "values_invalid_only": sum(row.complete and row.invalid for row in rows),
            "regions_incomplete_and_values_invalid": sum(not row.complete and row.invalid for row in rows),
        },
        "age_window": {
            "included": len(window),
            "age_missing": len(complete) - len(ages),
            "outside_window": len(ages) - len(window),
        },
        "anatomical_sensitivity": {
            "included": len(anatomy),
            "anatomy_missing": sum(row.anatomy == "missing" for row in complete),
            "anatomy_non_ok": sum(row.anatomy == "non_ok" for row in complete),
        },
    }
    cohorts = dict(bilateral=rows, complete=complete, age_window=window, anatomical_sensitivity=anatomy)
    return cohorts, flow, bounds


def aggregate(cohorts):
    bilateral = cohorts["bilateral"]
    sites = sorted({row.site for row in bilateral})
    groups = [*GROUPS, *sorted({row.group for row in bilateral} - set(GROUPS))]
    observed_bins = [age_bin(row.age) for row in bilateral if row.age is not None]
    bins = list(range(min(observed_bins), max(observed_bins) + AGE_STEP, AGE_STEP)) if observed_bins else []
    by_site, by_age, summary = [], [], {}
    for name, rows in cohorts.items():
        site_counts = Counter((row.site, row.group) for row in rows)
        age_counts = Counter((row.site, row.group, age_bin(row.age)) for row in rows)
        start_site, start_age = len(by_site), len(by_age)
        for site in sites:
            for dx, sex in groups:
                key = (site, (dx, sex))
                cell = dict(cohort=name, site=site, diagnosis=dx, sex=sex)
                by_site.append(dict(cell, n=site_counts[key]))
                for lower in [*bins, None]:
                    upper = None if lower is None else lower + AGE_STEP
                    by_age.append(dict(cell, age_lower=lower, age_upper_exclusive=upper,
                                       n=age_counts[(*key, lower)]))
        n_site = sum(row["n"] for row in by_site[start_site:])
        n_age = sum(row["n"] for row in by_age[start_age:])
        if n_site != len(rows) or n_age != len(rows):
            raise ValueError(f"Los denominadores de {name} no coinciden.")
        summary[name] = {
            "n": len(rows),
            "site_table_total": n_site,
            "age_table_total": n_age,
            "n_with_incomplete_covariates": sum(any(row.missing()) for row in rows),
            "missing_covariates": dict(zip(
                ("age", "site", "diagnosis", "sex"), map(sum, zip(*(row.missing() for row in rows))),
            )) if rows else dict.fromkeys(("age", "site", "diagnosis", "sex"), 0),
        }
    return by_site, by_age, summary, bins


def verify_flow(flow):
    for child, parent in (
        ("complete", "bilateral"), ("age_window", "complete"), ("anatomical_sensitivity", "complete"),
    ):
        if sum(flow[child].values()) != flow[parent]["included"]:
            raise ValueError(f"El flujo de {child} no reconcilia con {parent}.")

# Índice de revisión y propuesta

Actualización: **2026-11-29**. Destinatarios: Eilen, Camilo y Natalia.
Foco actual: decisión de coste y precisión en SD5 tras el piloto técnico.

## Estado y autorización actuales

- Etapa: tres MVP descriptivos implementados. El
  [MVP de forma de la edad](10_AGE_BASIS_MVP.md) complementa los MVP de
  [soporte](08_SEMINAR_MVP.md) y [robustez por sitio](09_DESIGN_ROBUSTNESS_MVP.md).
- Eilen, Camilo y Natalia aprobaron G1, el plan `2bf5b6c` y el piloto
  condicionado a los controles, según la [comunicación conjunta](05_TEAM_DECISIONS.md#registro-de-revisión-conjunta).
  El equipo adoptó la configuración `5a349d4` y autorizó iniciar SD3.
- El [plan científico](06_SCIENTIFIC_DEVELOPMENT_PLAN.md#secuencia-y-aceptación)
  ordena los MVP 4–9. La [ficha de G1](06_SCIENTIFIC_DEVELOPMENT_PLAN.md#ficha-de-g1-para-revisión-conjunta)
  reúne las decisiones para aprobar el protocolo y el alcance del piloto.
- La [verificación local](05_TEAM_DECISIONS.md#preparación-de-g1-tras-el-mvp-3)
  reprodujo los 28 archivos de los tres MVP y confirmó las 2.077 huellas.
  La [revisión adversarial](review/05_ADVERSARIAL_REVIEW.md#utilidad-científica-del-contraste-de-135-a-173-años)
  recomienda conservar el contraste corto como sensibilidad metodológica.
- Los tres MVP descriptivos y el dictamen previo constan en `origin/main`
  desde `0d2d85a`.
- Los [controles de SD3](06_SCIENTIFIC_DEVELOPMENT_PLAN.md#evidencia-de-los-controles-de-sd3)
  verificaron las matrices y el generador. La regla G3 excluye SBL de D por
  tener una sola fila y deja 533 filas en 19 sitios.
- El [piloto de SD4](06_SCIENTIFIC_DEVELOPMENT_PLAN.md#evidencia-del-piloto-y-decisión-de-sd5)
  completó 120 estudios. La estabilidad de colas entre B=499 y B=999 quedó
  sin demostrar para la tolerancia aprobada.
- Siguiente acción. Deliberar en SD5 sobre el B final, el coste efectivo,
  R y el alcance. E01–E02 y R01–R02 siguen reservadas. La reproducción por
  otro integrante sigue pendiente.
- [Encaje con GNA y NeuroCo](review/05_ADVERSARIAL_REVIEW.md#encaje-con-gna-y-neuroco-al-2026-11-29).
  La revisión pública identifica el enriquecimiento de controles de EEG como
  primer caso compartido y NeuroKids como extensión cortical posible.
  Son propuestas de colaboración pendientes de discutir.

## Modo de entrega

**Showcase académico.** El primer hito es el [MVP descriptivo del semillero](08_SEMINAR_MVP.md),
con hasta 18 horas técnicas y presupuesto de cómputo de USD 0. Si la reproducción
o la verificación quedan pendientes, el plan del MVP define qué evidencia
puede entregarse. El protocolo inferencial continúa sujeto a
G1 y a la aprobación conjunta del plan de ejecución.

Camilo autorizó integrar y publicar cambios verificados directamente en
`main` e incluir la revisión del semillero y el plan del MVP en la
[PR #2](https://github.com/camiloandcu/cortical-contrast-calibration/pull/2).
La [guía de colaboración](07_COLLABORATION_GUIDE.md) describe el flujo.
Una aprobación cubre el alcance acordado. Las ramas, las PR y OpenSpec se usan
cuando aporten a la entrega. Cualquier adopción de Production se documentará
mediante una decisión explícita.

## Antecedente de octubre

El comité rechaza el planteamiento inicial. El diseño revisado pasa a propuesta: factibilidad **4/5**, publicabilidad **3/5**, innovación **3/5**, ponderado **3,50/5**. El pase es condicional a controles y piloto; no acredita novedad definitiva ni resultados.

Acuerdo del 2026-10-12: mantener el alcance y fijar **4/4/4** como meta de reevaluación si el piloto demuestra viabilidad, utilidad y aporte adicional. Las notas actuales siguen en **4/3/3**; [condiciones detalladas en la propuesta](03_REFINED_PROPOSAL.md).

## Orden de lectura

Para trabajar con sus propios agentes: [acuerdos vigentes](05_TEAM_DECISIONS.md),
[plan operativo propuesto](06_SCIENTIFIC_DEVELOPMENT_PLAN.md) y
[guía de colaboración](07_COLLABORATION_GUIDE.md). Los archivos individuales
mencionados como rutas se reconstruyen localmente; no forman parte del repo.

1. [Evidencia y candidatos](review/01_EVIDENCE_AND_CANDIDATES.md): antecedentes cercanos, aporte posible y qué respaldan los datos.
2. [Comité de revisión de pares](review/02_PEER_REVIEW.md): críticas, puntuación por criterio y condiciones para continuar.
3. [Propuesta refinada](03_REFINED_PROPOSAL.md): pregunta, estimando, diseño, validación y límites.
4. [Respuesta a las revisiones](review/03_REVISION_RESPONSE.md): cambios concretos y críticas todavía abiertas.
5. [Comprobación adicional del antecedente y suplemento](review/04_COMPETITOR_VERIFICATION.md).
6. [Ficha de los datasets y hoja para tres personas](01_DATASET_REVIEW.md): grupos, variables y decisiones compartidas.
7. [Descargas](02_DOWNLOAD_GUIDE.md) e [inventario completo](04_COLUMN_INVENTORY.md).

## Tablas para inspección

- Grosor cortical e identificadores (`data/derived/abide1_freesurfer_thickness.csv`, generado localmente).
- Inventario de columnas (`data/derived/column_inventory.csv`, generado localmente).
- [Conteos por sitio y grupo](../literature/abide_design_site_groups.csv).
- [Celdas de edad](../literature/abide_design_age_cells.csv) y [soporte descriptivo](../literature/abide_design_support.csv).
- [Fuentes bibliográficas](../literature/papers.csv) y [datasets](../literature/datasets.csv).
- [Manifiesto de adquisición](../data/download_manifest.csv).

La revisión asistida por agentes no reemplaza una revisión humana ni garantiza
novedad/publicación. Los conteos son observados; hipótesis, calibración y métodos
siguen sin validación ejecutada. Consultar el registro actual de autorización y
los parámetros pendientes antes de pasar a inferencia.


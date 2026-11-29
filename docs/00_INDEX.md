# Índice de revisión y propuesta

Actualización: **2026-11-29**. Destinatarios: Camilo y dos integrantes del equipo.
Foco actual: robustez del contraste por edad y sitio en ABIDE I.

## Estado y autorización actuales

- Etapa: MVP descriptivo y [MVP de robustez](09_DESIGN_ROBUSTNESS_MVP.md)
  implementados. Pendiente la reproducción por otro integrante para la
  aceptación del equipo.
- [MVP técnico](08_SEMINAR_MVP.md): tablas, figuras e informe local. La preparación
  de la exposición quedó fuera de esta entrega por decisión de Camilo.
- [Registro de decisiones](05_TEAM_DECISIONS.md): alcance y pendientes del
  protocolo inferencial.
- [Revisión adversarial e investigación](review/05_ADVERSARIAL_REVIEW.md):
  correcciones de estimabilidad, límites predictivos y antecedentes adicionales.
- Evidencia: [implementación y verificaciones](08_SEMINAR_MVP.md#evidencia-de-implementación--2026-11-29).
  [Reproducción desde el README](../README.md#ejecutar-el-mvp-descriptivo).
- El primer MVP ya está en `origin/main`. Los resultados del segundo MVP
  y la evidencia de verificación están en el [plan de robustez](09_DESIGN_ROBUSTNESS_MVP.md#resultados-y-verificación).
- Publicación del segundo MVP pendiente. La sesión de Codex volvió a bloquear
  el push a `main` con la regla de inicio. Los commits verificados quedaron
  en `main` local.
- Siguiente acción científica. El equipo reproduce los resultados y discute
  si comparar edades más cercanas responde una pregunta útil. G1 sigue
  pendiente para el protocolo inferencial.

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


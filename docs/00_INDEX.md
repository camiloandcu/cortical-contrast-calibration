# Índice de revisión y propuesta

Actualización: **2026-11-28**. Destinatarios: Camilo y dos integrantes del equipo.
Foco actual: fortalecer la propuesta y planificar una demostración rigurosa
para semilleristas y profesores, con posible continuidad en neuroimagen/GNA.

## Estado y autorización actuales

- Etapa: revisión de fundamento y especificación del MVP académico.
- Camilo aprobó la revisión documental, bibliografía y plan de MVP de una
  persona: 4 días × 6 horas, con agentes. Los tres prepararán la exposición.
  El [registro de decisiones](05_TEAM_DECISIONS.md) preserva el alcance y los
  pendientes del protocolo inferencial; no se inventan votos individuales.
- [Revisión adversarial e investigación](review/05_ADVERSARIAL_REVIEW.md):
  correcciones de estimabilidad, límites predictivos y antecedentes adicionales.
- [MVP y calendario](08_SEMINAR_MVP.md): construir y verificar auditoría antes
  de preparar Canva. Presentación de 10 min + 2 de preguntas; fecha supuesta
  jueves 2026-12-03, pendiente de confirmación exacta. Plantilla no recibida.
- Siguiente acción: implementar el incremento descriptivo del MVP según su
  alcance aprobado; no se desarrolló en esta revisión. No ejecutar modelos
  corticales, armonización o simulaciones por inferencia de este plan documental.
- Evidencia actual: conteos locales reconciliados; revisión independiente
  **PASS documental y plan**; cinco DOI y un PMID de la revisión comprobados.
  Verificación del repositorio: 50 archivos, 106 enlaces locales, cero errores.
  No acredita implementación, calibración ni contacto con GNA.

## Modo de entrega

**Showcase académico.** El primer hito es el [MVP descriptivo del semillero](08_SEMINAR_MVP.md),
con 24 horas de ejecución y presupuesto de cómputo de USD 0. Si la reproducción
o la verificación quedan pendientes, reducir la exposición a la evidencia
verificada según el plan del MVP. El protocolo inferencial continúa sujeto a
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


# Revisión adversarial para el semillero

Fecha: **2026-11-28**. Insumos: propuesta y acuerdos del 2026-10-17,
plan operativo, evidencia bibliográfica y aclaraciones actuales de Camilo.
Público: semilleristas y profesores de neurociencias; 10 minutos más 2 de
preguntas. Criterios: rigor, aplicabilidad y posibilidad de continuar con GNA.
Camilo confirmó que se refiere a John Fredy Ochoa Gómez y desea orientación
científica y una reunión para evaluar continuidad. No se contactó al grupo.

## Dictamen y argumento defendible

**REVISAR.** El núcleo útil es separar qué contraste se puede identificar,
qué predicciones requieren extrapolación y cómo evaluar después la incertidumbre.
No se necesita proponer un algoritmo nuevo ni encontrar diferencias cerebrales
significativas para justificar una presentación rigurosa.

Se realizó una revisión en contexto separado del protocolo previo a estos
cambios. Sus hallazgos se integran abajo; no equivale a aprobación humana ni a
validación de las modificaciones. La revisión del paquete final se registrará
en esta misma sección, sin sustituir el dictamen histórico de octubre.

| Hallazgo y localizador previo | Consecuencia | Corrección y evidencia pendiente |
|---|---|---|
| Mayor: §4 y G3 equiparaban ausencia de rango completo con contraste no estimable | Rechazo incorrecto de contrastes identificables | §4 comprueba pertenencia de l_W al espacio fila por SVD; separa restricciones de software. Falta implementación y verificación |
| Mayor: §4/9 prometían un mapa operativo sin demostrar suficiencia de los diagnósticos | Un mismo diseño puede tener coberturas distintas al cambiar el generador | Se distinguen estimabilidad, soporte, precisión y calibración; se informa diagnóstico continuo y se limita toda regla a escenarios evaluados |
| Mayor: §6 comparte W entre varias de las 16 celdas | No alcanza para validar un predictor general de fallo | Una regla predictiva requerirá una enmienda con diseños variados, referencia básica y evaluación reservada por familias de diseño |
| Mayor: §1 no incluía Bridgeford como antecedente conceptual | Sobreestimar la originalidad de soporte y abstención | Tabla de competidores actualizada; se mantiene únicamente una contribución específica candidata |
| Mayor: §5/7 contrastaba inferencia ingenua con bootstrap, sin delimitar ComBat+Cor | Mejorar frente a una referencia débil no demuestra aporte adicional | Control aditivo con inferencia conjunta; justificar compatibilidad del referente corregido antes de una reivindicación metodológica |
| Mayor: §6–8 y plan de 12 semanas no caben en 24 horas de una persona | Riesgo de código insuficientemente revisado y conclusiones prematuras | MVP descriptivo con cierre al día 3; presentación basada en salidas verificadas durante el día 4 |

La estimabilidad de un contraste no exige identificar todos los coeficientes.
La documentación primaria de [estimability 2.0.0](https://cran.r-project.org/web/packages/estimability/refman/estimability.html),
apartados Details y nonest.basis, sustenta la comprobación mediante espacio fila
o núcleo. Consultada el 2026-11-28; no se instaló el paquete.

## Investigación rápida dirigida

**Pregunta:** ¿qué antecedentes y límites obligan a cambiar el aporte y el MVP?
Método: revisión rápida, complementaria al índice existente; presupuesto de
búsqueda y revisión de hasta una hora, con una investigación independiente
acotada y una revisión del protocolo. Parada: cubrir antecedentes, corrección
algebraica, límites inferenciales y conexión con la audiencia. No es revisión
sistemática ni búsqueda exhaustiva hasta 2026.

Fuentes: búsqueda web con inspección posterior en PMC/PubMed, documentación
primaria, editor y Universidad de Antioquia. Consultas reproducibles:

- ComBat harmonization common support confounding uncertainty confidence intervals neuroimaging 2025 2026
- estimability linear contrast rank deficient design matrix row space
- Morris White Crowther simulation studies ADEMP Monte Carlo standard error
- Fredy GNA neurociencias Antioquia; site:udea.edu.co Fredy neurociencias
- ComBat models for harmonization of resting-state EEG features in multisite studies

Inclusión: fuentes que cambian validez, originalidad, factibilidad o conexión
documentada con neuroimagen/GNA. Exclusión: publicidad, perfiles de terceros
como sustento científico y nuevas modalidades sin utilidad para decidir el MVP.
Deduplicación por DOI; Li electrónico 2021 y volumen 2023 son un mismo estudio.
La búsqueda complementaria no revalida todos los registros anteriores.

| Fuente primaria / localizador | Qué respalda | Límite para esta propuesta |
|---|---|---|
| Bridgeford et al. (2025), [10.1162/imag_a_00458](https://pmc.ncbi.nlm.nih.gov/articles/PMC12319767/), §2.3, §3.2 y §4 | Ya relaciona solapamiento, confusión y abstención en neuroimagen | Trata conectomas y efectos de lote; no valida el contraste cortical triple. Su mínimo de software no es una regla transferible |
| Li et al. (electrónico 2021; volumen 2023), [10.1093/biostatistics/kxab039](https://pmc.ncbi.nlm.nih.gov/articles/PMC10449015/), resumen, §2 y §3 | La corrección en dos etapas induce correlación; ComBat+Cor aborda su inferencia | Expresión génica; no demuestra que una etapa siempre gane ni que el referente se transfiera sin adaptación |
| Sun et al. (2022), [10.1016/j.neuroimage.2022.119509](https://pmc.ncbi.nlm.nih.gov/articles/PMC9648725/), §2.6, §3.4–3.7 y §4 | Ya compara interacciones corticales y sensibilidad al rango de edad | PTSD; diferencias entre métodos sin verdad conocida no identifican el correcto |
| Morris et al. (2019), [10.1002/sim.8086](https://doi.org/10.1002/sim.8086), tabla 1 y §5.2–5.3 | ADEMP y precisión Monte Carlo deben orientar simulaciones | Un piloto pequeño sirve para depurar y costear, no para acreditar calibración |
| Jaramillo-Jimenez et al. (2024), [10.1016/j.clinph.2024.09.019](https://pubmed.ncbi.nlm.nih.gov/39369552/), autoría, afiliaciones y resumen | Ochoa-Gomez es coautor de una comparación ComBat en EEG multicéntrico; figura afiliación NeuroCo | Solo se inspeccionó ficha y resumen. No verifica cobertura del contraste propuesto ni interés personal en continuar |

Reynolds conserva la comprobación de [texto y suplemento](04_COMPETITOR_VERIFICATION.md).
Su lectura histórica no se presenta como una reproducción nueva. Las aperturas
alternativas fallidas y la inspección incompleta de suplementos/correcciones se
mantienen como límites. Los cinco DOI de la tabla resolvieron en Crossref sin
alerta de retractación en esa comprobación; esto verifica identidad, no ausencia
exhaustiva de correcciones ni apoyo de cada afirmación.

Los registros nuevos y niveles de acceso están en [papers.csv](../../literature/papers.csv).
No se redistribuyen artículos ni se añaden fuentes descargadas al repositorio.

## Relevancia para GNA: hecho, inferencia y desconocido

**Hecho:** la [página docente de Bioingeniería UdeA](https://www.udea.edu.co/wps/portal/udea/web/inicio/unidades-academicas/ingenieria/estudiar-facultad/pregrados/bioingenieria/Contenido/asMenuLateral/docentes-bioingenieria)
identifica a John Fredy Ochoa Gómez y sus vínculos con GNA y Neuropsicología y
Conducta. Consulta: 2026-11-28. No se le atribuye la coordinación general de GNA.

**Inferencia:** un proyecto que haga verificables los límites de comparaciones
multicéntricas tiene una conexión metodológica plausible con su publicación.
Para la exposición conviene mostrar esa conexión y pedir crítica de la siguiente
fase, manteniendo MRI y autismo como caso de trabajo.

**Desconocido:** prioridades actuales de Fredy, disponibilidad de tutoría, datos
internos y posibilidad de incorporación. No prometer acceso, colaboración ni
traslado de resultados entre EEG y MRI. El cierre propuesto solicita orientación
y una reunión; no supone aceptación.

## Decisión y comprobaciones de esta revisión

Camilo aprobó el alcance documental y el plan de MVP el 2026-11-28. El
[MVP](../08_SEMINAR_MVP.md) define aceptación y orden de trabajo; su auditoría
descriptiva no valida calibración ni produce un hallazgo anatómico.

Se recontó la tabla local sin ajustar modelos: bilateral 1.035; completas 1.027
(ASD masculino 437, ASD femenino 62, control masculino 433, control femenino 95);
filtro ilustrativo de anatomía 773. Coinciden con los agregados existentes.
Son conteos verificados, no resultados nuevos de armonización.

**Revisión posterior de las correcciones: PASS documental y plan**, 2026-11-28,
en contexto separado. Sin hallazgos materiales abiertos para este alcance;
no acredita implementación, reproducción, tiempos reales ni resultado visual.
Aceptación del futuro incremento: criterios del MVP, incluidos los controles
del contraste si esa función se incorpora.

Comprobaciones: cinco DOI y un PMID de este documento resueltos sin problemas;
los cuatro DOI explícitos de la propuesta también resuelven y se comprobó su
identidad, incluida la fecha electrónica 2021 y volumen 2023 del mismo Li;
repositorio con 50 archivos y 106 enlaces locales, cero errores; revisión del
diff sin errores de espacios. La implementación del MVP, reproducción por otro
integrante y ensayo con resultados reales son trabajos posteriores. El
protocolo completo conserva sus puertas científicas.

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

## Utilidad científica del contraste de 13,5 a 17,3 años

**Dictamen técnico del 2026-11-29. Conservar el contraste como sensibilidad
metodológica y mantener descriptiva la rama empírica de ABIDE I.** Las edades
se eligieron por soporte de covariables dentro de la ventana P20–P80. La
separación de 3,8 años queda por debajo del mínimo operativo de 4 años del
MVP 2. Ese mínimo sigue vigente para la decisión de ese MVP. La selección
por soporte permite estudiar inferencia en un diseño observado con mejor
representación cerca de los extremos. Harían falta una hipótesis regional
previa y evidencia independiente para priorizar ese intervalo como pregunta
neurobiológica. [Regla y selección de edades](../09_DESIGN_ROBUSTNESS_MVP.md).

En la cohorte completa, el contraste lineal de 3,8 años es el de 8,4 años
multiplicado por `3,8/8,4`. Su error estándar se multiplica por el mismo
factor. La razón de factores de varianza amplio/corto es 4,886, igual a
`(8,4/3,8)²`. Bajo el mismo ajuste, ambos dan el mismo estadístico de
prueba de pendiente. Permitir curvatura hace que importen las edades
concretas. Para una curva cuadrática, el contraste dividido por la separación
es la derivada en el punto medio, que queda en 15,4 y 15,8 años para los
dos pares. La cercanía de esos puntos medios limita la interpretación de los
pares como etapas distintas. [Definición del contraste](../03_REFINED_PROPOSAL.md)
y [factores de varianza del MVP 3](../10_AGE_BASIS_MVP.md#resultados-para-la-decisión-técnica-de-g1).

**Prueba desde las partes interesadas.** Estas son objeciones analíticas
planteadas desde cada rol.

- **Neurodesarrollo y GNA.** La adolescencia es un período plausible para
  estudiar el grosor cortical. Tamnes y colaboradores documentaron patrones
  longitudinales en ese período. El estudio longitudinal de Andrews y
  colaboradores sobre autismo llega aproximadamente hasta los 13 años. El
  estudio multicéntrico de Bedford y colaboradores incluye ABIDE I y sirve
  de antecedente, con solapamiento de muestras. Para dar prioridad biológica
  a los 13,5–17,3 años se necesitarían una predicción regional defendible y
  un seguimiento independiente que abarque ambas edades y represente los
  cuatro grupos. Una hipótesis de pubertad requeriría medirla.
  [Tamnes et al., 2017](https://pubmed.ncbi.nlm.nih.gov/28242797/),
  [Andrews et al., 2024](https://www.nature.com/articles/s41380-024-02592-8.pdf),
  [Bedford et al., 2020](https://docs.autismresearchcentre.com/papers/2019_Bedford_Large-scale_analysis_sex_age_intelligence.pdf).
- **Métodos y revisión editorial.** Para las mismas edades cortas, la
  ventana P20–P80 conserva los mismos recuentos y sitios contribuyentes en
  las ocho celdas de los extremos. Su factor teórico de varianza es 15,15
  veces el de la cohorte completa con la base lineal y 10,60 veces con la
  cuadrática. El ajuste compartido también usa observaciones fuera de esas
  celdas. Si se incluye el contraste en el bloque D, su aporte se evaluará
  comparando cobertura, anchura y fallos con verdades preespecificadas y
  condiciones reservadas. Se deberán fijar las mismas edades al comparar
  poblaciones y definir la verdad y los pesos de cada diseño antes de
  ejecutar. Así se puede examinar si cambian las decisiones de inferencia.
  [Resultados del MVP 3](../10_AGE_BASIS_MVP.md#resultados-para-la-decisión-técnica-de-g1)
  y [protocolo de evaluación](../03_REFINED_PROPOSAL.md).
- **Personas autistas y lectura clínica.** Alrededor de 13,5 años hay 10
  participantes con diagnóstico de autismo y sexo registrado femenino en
  siete sitios en `[12,14)`. Alrededor de 17,3 años hay cinco en cuatro
  sitios en `[16,18)`. Las ocho celdas agrupadas siguen ocupadas al retirar
  cualquier sitio. Quedan por establecer el soporte dentro de los sitios,
  el control de calidad de superficies y la precisión empírica. Cualquier
  ilustración futura quedaría circunscrita a las asociaciones transversales
  de la muestra elegible, con un mapa de extrapolación e intervalos cuya
  calibración se haya evaluado. Una diferencia transversal entre edades
  tampoco establece cambios individuales ni utilidad clínica.
  [MVP 3](../10_AGE_BASIS_MVP.md) (tabla generada `endpoint_support.csv`),
  [Bedford et al., 2023, control de calidad de superficies](https://api.repository.cam.ac.uk/server/api/core/bitstreams/dfaccd05-4393-4ddc-917b-c77c1c4532f0/content).

La revisión independiente del cálculo confirmó el escalamiento lineal y
los conteos. La [decisión técnica de G1](../05_TEAM_DECISIONS.md#decisión-técnica-de-g1-tras-el-mvp-3)
registra el lugar del contraste en el diseño y la aprobación conjunta pendiente.

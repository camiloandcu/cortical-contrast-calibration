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

## Encaje con GNA y NeuroCo al 2026-11-29

Revisión exploratoria de fuentes públicas para orientar una posible
colaboración. Se consultaron GNA, UdeA, Boston University, ReDLat, PubMed,
revistas, repositorios de los autores y ClinicalTrials.gov. Las búsquedas
combinaron «GNA» o «NeuroCo» con «ABIDE», «autismo», «NeuroKids», «PSEN1»,
«cortical thickness», «EEG», «harmonization», «ReDLat» y «SEREAL». Se
priorizaron proyectos recientes y antecedentes que cambian una decisión de
diseño. La búsqueda se limitó a evidencia pública y no identificó un proyecto
de estos equipos centrado en ABIDE. La cartera interna y la demanda de una
herramienta siguen sin confirmarse.

- **GNA.** Su línea institucional es estructura, función y alteraciones del
  sistema nervioso en el ciclo vital. Incluye neurociencia clínica,
  neurogenética, Neurobanco, neurobiología, neurofisiología y neuroquímica.
  El programa clínico cubre neurodesarrollo y neurodegeneración, con
  Alzheimer, demencia frontotemporal, Huntington, Parkinson y CADASIL.
  [Investigación](https://gna.org.co/investigacion/) ·
  [Portafolio, §4](https://gna.org.co/wp-content/uploads/2025/07/20250729-Brochure-digital_liviano.pdf)
- **NeuroCo.** La UdeA lo registra como semillero adscrito a GRUNECO, con
  líneas de neuroimagen y EEG. Su ficha documenta estadística, conectividad,
  adquisición, reconstrucción, aprendizaje automático y dispositivos
  portátiles. Los antecedentes incluyen detección de artefactos y EEG portátil
  en anestesia. En 2026 se publicaron SOVABIDS, conversor de EEG a BIDS, y un
  estudio de fiabilidad longitudinal con datos abiertos de adultos sanos.
  El semillero también figura en el programa ESI+JI 2026.
  [Ficha UdeA, sección NeuroCo](https://www.udea.edu.co/wps/portal/udea/web/inicio/unidades-academicas/medicina/investigacion/semilleros/Contenido/asMenuLateral/semilleros-activos) ·
  [SOVABIDS](https://doi.org/10.21105/joss.10146) ·
  [Artículo de fiabilidad](https://doi.org/10.1016/j.bspc.2026.109484) ·
  [Datos de fiabilidad](https://nemar.org/dataset/on007176) ·
  [Programa ESI+JI, ST15](https://www.udea.edu.co/wps/wcm/connect/udea/a382c50f-0a34-4487-a42a-bb29ba001e31/Stand%2Bde%2BSemilleros%2Bde%2BInvestigaci%C3%B3n.pdf?CVID=pQLLcEu&MOD=AJPERES)

| Línea o proyecto | Evidencia pública y oportunidad de adaptación |
| --- | --- |
| NeuroKids | GNA y Boston University describen MRI, pubertad, hormonas y cognición en visitas anuales de una cohorte pediátrica de 7–16 años. Un resumen de octubre de 2026 informa resultados cognitivos y conductuales preliminares. Un informe de soporte por edad, etapa puberal, sexo, grupo y visita ayudaría a escoger un contraste o reforzar una visita. [MAPP Lab](https://sites.bu.edu/mapplab/neurokids/) · [Resumen de congreso](https://academic.oup.com/acn/article/41/Supplement_2/ii42/8875495) |
| Grosor cortical en Alzheimer autosómico dominante | Fox-Fuller et al. (2021), §§2.1 y 2.4–2.5, analizaron 211 familiares de 9–59 años de dos cohortes con escáneres de 1,5 T y 3 T en el mismo hospital, con FreeSurfer 6.0. Es el antecedente más próximo a la pregunta sobre grosor cortical. Conviene comprobar soporte por cohorte y adquisición antes de ajustar, dado que cohorte y potencia de escáner coincidían. [Estudio cortical](https://doi.org/10.1002/dad2.12233) |
| ComBat y enriquecimiento de controles de EEG | Jaramillo-Jimenez et al. (2024) compararon variantes de ComBat en EEG de reposo. Henao Isaza et al. (2026), con afiliaciones a NeuroCo, GNA y GRUNECO, combinaron cuatro cohortes con armonización y emparejamiento 2:1, 5:1 y 10:1. UdeA1 y UdeA2 aportaron 79 portadores y 89 controles en total. SRM y CHBMP aportaron otros 69 controles y cero portadores, con equipos distintos. Los autores ya muestran solapamiento en puntaje de propensión. La extensión propuesta comprueba el soporte de un contraste concreto por cohorte y adquisición, antes y después de emparejar. [ComBat](https://pubmed.ncbi.nlm.nih.gov/39369552/) · [PLOS ONE, adquisición y figura 5](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0343722) |
| EEG portátil de doble tarea | El resumen de 2025 con afiliaciones a GNA, NeuroCo y GRUNECO describe OpenBCI en 37 portadores asintomáticos y 42 no portadores. La extensión sería revisar pares tarea simple/doble tras control de calidad y, si cambia el equipo, comprobar comparabilidad mediante grabaciones puente. [Resumen de congreso](https://doi.org/10.1002/alz70856_103932) |
| ReDLat2 y COLBOS | ReDLat2 anunció en junio de 2026 una nueva fase regional de demencia y envejecimiento con participación de GNA. Su manual anterior documenta distintos escáneres. En ReDLat sería pertinente auditar qué centros y diagnósticos sostienen una comparación. El análisis COLBOS de 2026 combinó difusión, T1, PET y cognición con un único escáner MRI. Ofrece un ejemplo para auditar quién queda al exigir varias modalidades. BrainLat es candidato para una prueba pública, pendiente de verificar los campos y condiciones de la versión elegida. [ReDLat2](https://red-lat.com/redlat2-a-new-era-for-dementia-research-in-latin-america/) · [Manual MRI](https://theunitedconsortium.com/wp-content/uploads/2021/06/2020.10-ReDLat-MRI-Collection-Manual.V2-2021.06.05.pdf) · [COLBOS, §§2.1 y 2.3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13254689/) · [BrainLat](https://doi.org/10.1038/s41597-023-02806-8) |
| API Colombia, DIAN y seguimiento digital | API Colombia 1 publicó sus resultados en 2026. API Colombia 2 figura en reclutamiento en Medellín, con 240 personas previstas, y el patrocinador anunció la primera asignación aleatoria en octubre de 2026. GNA lista además DIAN-TU, DIAN-OBS, Enroll-HD, SEREAL y GPS Cerebral. El listado institucional por sí solo deja abierta la vigencia de cada proyecto. [API 1](https://www.sciencedirect.com/science/article/pii/S1474442225004260) · [Registro API 2](https://clinicaltrials.gov/study/NCT06996730) · [Actualización de Banner](https://www.bannerhealth.com/newsroom/press-releases/major-alzheimers-prevention-trial-testing-single-and-combo-therapy-assigns-first-participant) · [Proyectos clínicos](https://gna.org.co/neurociencia-clinica/) |

Para EEG portátil ya existe APPLEE, un preprocesador publicado por autores
del equipo. El informe propuesto usaría el resultado del control de
calidad para contar cuántas personas conservan ambas tareas en cada grupo
y equipo. [Código de APPLEE](https://github.com/GNACo/APPLEE)

### Prioridad propuesta

1. **Primer caso compartido.** Anexar al flujo de EEG publicado un informe de
   edad × sexo × grupo por cohorte y equipo antes y después de emparejar.
   Separar cantidad de controles de comparaciones dentro de un protocolo.
   Comenzar con la tabla de adquisición y el suplemento S1. Las tres tablas
   integradas de neuroHarmonize para el grupo de riesgo incluyen cohorte,
   identificador, visita, grupo, sexo y edad. Se contaron las filas por
   `database` y `group` en los libros
   `S1 File/Data_integration_ic_neuroHarmonize_G1_*to1.xlsx`. Los tres
   contienen 158 filas de control. Las filas de portadores son 79, 31 y 15
   para las razones rotuladas 2:1, 5:1 y 10:1, respectivamente. La unidad aquí
   es la fila. En BIOMARCADORES, las 77 filas de control tienen 17 valores
   distintos de `participant_id` publicado en cada tabla. Conviene
   confirmar con los autores qué representan esas etiquetas, las visitas
   y la correspondencia con las entradas previas al emparejamiento antes
   de interpretar independencia, retención o particiones de validación.
   El suplemento permite empezar por los contrastes entre conjuntos ya
   integrados. OpenNeuro ds007427 v1.0.2 aporta EEG y metadatos, con cohorte
   o sitio ausentes en la cabecera de la tabla de participantes.
   [Suplemento S1](https://doi.org/10.1371/journal.pone.0343722.s002) ·
   [Material derivado](https://zenodo.org/records/18686053) ·
   [OpenNeuro v1.0.2](https://doi.org/10.18112/openneuro.ds007427.v1.0.2)
   Como segunda etapa, comparar un referente con solo metadatos frente al
   EEG, con transformaciones aprendidas en entrenamiento y particiones por
   persona y cohorte. Una cohorte con solo controles informa el desempeño
   en esa clase. La discriminación externa requiere ambos grupos. Si se
   reproduce el procesamiento de señales, fijar la revisión del software y
   comprobar la pertinencia de las correcciones públicas de octubre y
   noviembre de 2026 para las variables elegidas.
   [Cambios del código de EEG](https://github.com/GRUNECO/eeg_harmonization#readme)
2. **Mejor extensión del trabajo cortical.** Definir con NeuroKids un
   contraste y auditar personas y visitas por edad, etapa puberal y grupo.
   Distinguir visitas faltantes de exclusiones por calidad y contar familias
   si el diseño lo requiere. La estimabilidad y precisión longitudinales
   requieren un modelo que represente las observaciones repetidas y su
   dependencia. Se puede diseñar la salida con metadatos sintéticos y
   ejecutarla localmente sobre datos autorizados cuando exista acuerdo.
3. **Aplicación futura.** Probar un informe local sobre metadatos BIDS como
   salida posterior a la conversión. En planificación de adquisición, puede
   comparar redistribuciones con el mismo número de cupos y mostrar cuáles
   recuperan soporte para el contraste. Un cálculo de precisión exigiría
   supuestos explícitos sobre varianza y dependencia. Si cambia un equipo,
   se puede comparar el valor de adquirir más registros con el de medir a
   algunas de las mismas personas en los dos equipos. Probar si el informe
   cambia una decisión verificable antes de ampliar la herramienta.

ABIDE I aporta la demostración reproducible de la auditoría. La transferencia
propuesta corresponde a las preguntas de diseño descritas en estas fuentes.
La ejecución en otra cohorte y sus decisiones científicas requieren un
acuerdo separado. Esta revisión no cambia SD5.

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

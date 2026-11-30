# Plan operativo científico — propuesta para revisión conjunta

Estado: **plan `2bf5b6c` y configuración `5a349d4` aprobados; SD3 autorizado**. Complementa el
[protocolo](03_REFINED_PROPOSAL.md), sin reemplazar sus fórmulas, escenarios
o reglas. Los [acuerdos y pendientes](05_TEAM_DECISIONS.md) distinguen decisiones
comunicadas por Camilo de aprobación conjunta. Las tres personas revisan las decisiones científicas.

**Actualización 2026-11-29.** Los MVP 1–3 aportan la evidencia descriptiva
de SD1. La ficha de G1 de este plan reúne las propuestas que las tres personas
recibieron para aprobación en la revisión de Git indicada. El [registro de decisiones](05_TEAM_DECISIONS.md#registro-de-revisión-conjunta)
conserva la aprobación comunicada y el alcance.

Objetivo operativo: en tres meses producir una evaluación reproducible de
elegibilidad y calibración del contraste Θ o una conclusión de inviabilidad
bien documentada. Un manuscrito y una recomendación dependen de precisión y
utilidad demostradas; no son entregables garantizados.

## Pregunta, datos y resultado interpretable

| Pregunta | Entradas verificadas | Trabajo previsto | Decisión apoyada |
|---|---|---|---|
| ¿El diseño sostiene el contraste? | Edad, sexo/diagnóstico codificados, sitio e identificadores ABIDE I | W=[X,Z], prueba del contraste por espacio fila, condición, celdas, concentración y factor de varianza; regla previa a efectos | Separar estimabilidad, extrapolación y precisión; restricciones de software aparte |
| ¿Se preserva el punto y se calibra incertidumbre? | Covariables fijas; 68 medidas para calibrar escala/dependencia; verdad generada | E1/H0/H1, control OLS, escenarios y bootstrap completos | Elegir procedimiento para ese objetivo/diseño, sin atribuir biología verdadera a ABIDE |
| ¿Es útil fuera del desarrollo? | Escenarios y semillas reservados, definidos previamente | Sesgo, cobertura, anchura, fallos y error MC | Recomendar condicionalmente o entregar solo diagnósticos/límites |

Mantener unidad persona y dependencia regional, valores ausentes y procedencia.
La referencia de 1.027 filas completas no es una muestra empírica confirmatoria.
El filtro anatómico de 773 es sensibilidad; no certifica superficies. No añadir
FIQ, ADOS, medicación, ABIDE II ni imágenes originales sin revisar selección,
estimando y alcance. Edad transversal no es desarrollo longitudinal.

## Secuencia y aceptación

Semanas relativas al inicio acordado, dentro del plazo de tres meses. Si el
proyecto ya tiene fecha límite externa, prevalece y se ajusta el alcance.

SD1 corresponde a los MVP 1–3. Los números de MVP siguientes identifican
incrementos del plan existente y sus puntos de decisión.

| MVP y dependencia | Pregunta | Entregable | Aceptación y decisión habilitada |
|---|---|---|---|
| **4 · SD2** (semana 2), con evidencia de SD1 | ¿Qué contraste, condiciones e inferencia se pueden comprometer antes de ver efectos? | Protocolo, ficha de G1 y evidencia descriptiva reproducida | Tres aprobaciones explícitas de G1 y del mismo plan, con alcance del piloto. Habilita SD3 bajo ese alcance. |
| **5 · SD3** (3–4), con G1 aprobado | ¿Cada procedimiento implementa el contraste, las protecciones y la verdad especificados? | Entorno versionado, generador verificable, matrices E1/H0/H1, control OLS y casos de fallo | G3 documenta el diseño después de exclusiones. G4/G5 verifican la identidad OLS, la inferencia conjunta, las matrices protegidas, la verdad y la repetición determinista. Investigar discrepancias antes de pasar al piloto. |
| **6 · SD4–SD5** (5–6), con controles aceptados | ¿Es ejecutable el benchmark y qué R/B cabe con precisión defendible? | Piloto técnico en las cuatro celdas observadas de A, con fallos, tiempo y RAM, y presupuesto proyectado. Configuración de evaluación versionada | G6/G7 revisan estabilidad técnica, resolución de colas y recursos efectivos. El equipo congela R/B, el subconjunto de estabilidad, versiones y semillas y autoriza la evaluación, acuerda reducir el alcance o para. |
| **7 · SD6** (7–9), con evaluación autorizada | ¿Qué métodos preservan el contraste y calibran intervalos bajo las condiciones definidas? ¿Se sostiene la conclusión bajo dependencia y forma reservadas? | Lotes reanudables, resultados pareados por región/celda, denominadores totales y válidos, incertidumbre MC, estratos reservados | G8 exige aplicar los criterios congelados y reportar imprecisión y fallos. Permite recomendar un procedimiento para los diseños evaluados o abstenerse. |
| **8 · SD7** (10), condicionado a G3, G9, evaluación previa y alcance aprobado | ¿Hay una ilustración transversal interpretable con soporte, QC de superficies e intervalos defendibles? | Auditoría empírica. Si el equipo autoriza la ilustración, sensibilidad de selección e influencia con filas, X, edades y pesos iguales entre métodos | G9 decide si procede Θ, el C̄ preespecificado o solo auditoría. La decisión técnica vigente conserva la rama descriptiva. |
| **9 · SD8** (11–12), con las etapas anteriores resueltas según alcance | ¿Qué resultado reproducible cambia la decisión analítica? | Síntesis de resultados y límites, con evidencia de reproducción y borrador metodológico si procede | Otra persona del equipo reproduce al menos un lote. El equipo acuerda una conclusión condicionada, negativa o inconclusa y decide si hay base para manuscrito. |

Cada tarea tendrá un ejecutor temporal para evitar ediciones simultáneas,
sin dividir la autoridad científica por disciplina. El registro del entregable
conserva objetivo, revisión, comprobaciones e incertidumbres. Una persona
distinta de quien ejecutó reproduce al menos un lote antes de aceptar
resultados finales.

## Ficha de G1 para revisión conjunta

### Diseño, contraste y elegibilidad

- **Núcleo.** Conservar 11,6 y 20,0 años, las 1.027 filas completas y la edad
  lineal para el diseño observado de escasez. Usar la base cuadrática
  jerárquica del MVP 3 en las sensibilidades. Conservar el control artificial
  por cuantiles de sitio de la [propuesta, §6](03_REFINED_PROPOSAL.md#6-verdad-generada-y-matriz-de-escenarios-finita).
  Como modificación para G1, se propone conservar los mismos extremos y la
  misma función estructural en años en los dos diseños. La comparación abarca
  el balance, el tamaño y la distribución de edades del diseño artificial.
  Fijar el centrado y la escala de la función generadora en la cohorte
  observada de A. Cada diseño conserva sus propias filas, centrado y escala
  de ajuste y sus pesos totales `w_j=n_j/N`, comunes a los cuatro grupos.
  Excluir lotes unitarios para todos los métodos y recalcular soporte y pesos
  según §4.
- **Bloque D, sujeto al presupuesto de evaluación.** Definir dos celdas de
  diseño restringido en la ventana P20–P80 `[12,22)` (534 filas antes de G3),
  con técnica de localización y escala,
  bajo señal nula y alternativa. Emparejar cada celda con su análoga de A
  observada, derivando de A el contraste secundario de 13,5 y 17,3 años
  sin volver a generar ni ajustar por el mero cambio de extremos. Usar el
  mismo `m_rj(a,s,d)` en años y la misma escala generadora por región en
  ambos diseños, con pesos `n_j/1027` y `n_j/533`, respectivamente, después
  de excluir el lote unitario SBL en D. D toma
  las filas de la misma réplica de A, con idénticos residuos y parámetros
  técnicos por sitio. Para este par se propone centrar las perturbaciones
  técnicas con los pesos de A y conservar `γ` y `δ` al restringir filas.
  Los pesos de D se usan en su objetivo estructural. Recentrar `δ` con esos
  pesos cambiaría la escala residual y mezclaría los dos efectos.
  Calcular cada verdad desde la función estructural estandarizada con sus
  propios pesos. Con la media compartida lineal de A, la verdad corta es
  cero bajo nulo y `t_r·0,15σ_r·3,8/8,4` bajo alternativa en ambos diseños,
  porque los interceptos de sitio se cancelan. Una media con interacción
  específica de sitio exigiría recalcular y podría dar verdades distintas.
  En D interesa el cambio de rendimiento al restringir filas a edades fijas.
  Los recuentos y sitios contribuyentes en las ocho celdas agrupadas coinciden
  entre las poblaciones para cada retirada y sin retiradas. En el diseño sin
  retiradas, la ventana tiene un factor de varianza 15,15 veces mayor en la
  base lineal y 10,60 veces mayor en la cuadrática, bajo errores independientes
  de varianza unitaria. Los 3,8 años de separación quedan por debajo del
  mínimo operativo de 4 años del MVP 2.
  Comparar extremos dentro de la cohorte completa con la base cuadrática
  cuando se evalúe curvatura en C. La prueba lineal de pendiente coincide al
  reescalar el contraste dentro del mismo ajuste.
  [Resultados del MVP 3](10_AGE_BASIS_MVP.md#resultados-para-la-decisión-técnica-de-g1).
- **Elegibilidad.** Para discutir la grilla de §4, en las matrices lineales
  del MVP 3 sin retiradas, el mínimo recuento agrupado por extremo/grupo es
  2 para el contraste amplio y 5 para ambos diseños cortos. La condición SVD
  con la parametrización del MVP queda entre 30,47 y 36,18. La máxima
  concentración observada es 28,56 % en la cohorte completa y 26,31 % en la
  ventana corta. Así, con esos diagnósticos, el amplio falla los tres mínimos
  de recuento candidatos; las dos configuraciones cortas pasan 3 y 5 pero
  fallan 10. Las tres pasan los límites candidatos de condición y solo pasan
  el límite de concentración de 0,50 en la base lineal. La corta conserva
  soporte agrupado tras las retiradas, mientras que la amplia pierde una
  celda con CALTECH. Las comparaciones se refieren a recuento agrupado en bins
  de dos años. G1 debe definir si también requiere aportes mínimos por sitio,
  cómo usa retiradas y concentración y qué transformación de W adopta para
  el umbral de condición. G3 aplica la regla elegida a las filas definitivas.
  Los umbrales son candidatos y la rama empírica sigue como auditoría.

### Escenarios, controles y separación de evaluación

La [matriz de §6](03_REFINED_PROPOSAL.md#6-verdad-generada-y-matriz-de-escenarios-finita)
contiene 16 celdas principales. Orden propuesto para identificarlas antes de
ejecutar. Cada par se ordena nulo, alternativa.

| Celdas | Condición | Uso previsto |
|---|---|---|
| A01–A02 | Observado, sin técnica | Piloto y evaluación principal con semillas distintas |
| A03–A04 | Observado, localización y escala | Piloto y evaluación principal con semillas distintas |
| A05–A06 | Balanceado artificial, sin técnica | Evaluación principal |
| A07–A08 | Balanceado artificial, localización y escala | Evaluación principal |
| B01–B02 | Observado, solo localización; control OLS separado | Evaluación principal |
| C01–C02 | Observado, localización y escala; curva común bajo nulo y curva triple fuera de base bajo alternativa | Evaluación principal con sensibilidad cuadrática preespecificada. La curva sinusoidal de C02 sigue fuera de base. |
| D01–D02 | P20–P80, localización y escala | Evaluación principal, con referencia A03–A04 a las mismas edades |
| E01–E02 | Observado, localización y escala; misma diagonal de Σ con λ=1 | Evaluación reservada |

Modificación propuesta para cumplir la reserva de perturbación de §6. Dos
celdas suplementarias reservadas, R01–R02, con las filas y la técnica de
A03–A04, `λ=0,60` y medias adversarias de C01–C02. Anclar la función de C02
a 11,6 y 20,0 años y obtener la verdad evaluando esa función en los extremos.
La reserva prueba la combinación de una dependencia nueva con curvas ya
preespecificadas en C.
Son 16 celdas principales más dos reservadas suplementarias en esta propuesta,
con las corridas de sensibilidad presupuestadas aparte. El equipo debe
confirmar parámetros, cuáles sensibilidades se ejecutarán y el costo de la
reserva antes de aprobar. El protocolo actual evalúa diseños preespecificados.
Si se quiere derivar una regla que prediga calibración en diseños nuevos,
se requiere una enmienda previa con familias de diseño reservadas y criterios
de clasificación explícitos.

- **SD3.** E1 usa GLS factible sobre originales con X jerárquica e
  interceptos de sitio. H0 protege `1 + base(edad) + S + D`; H1 protege X
  completa. Verificar columnas, codificación, interacciones, rangos y
  contraste en las matrices que utiliza el software. Usar la misma
  implementación y configuración EB en H0/H1, con las 68 regiones y el mismo
  ajuste final. Verificar la identidad puntual OLS con la tolerancia de §5
  y una referencia independiente para los intervalos OLS conjuntos.
  Calcular la verdad desde la función generadora y probar recuperación en
  casos de control con resultado conocido. Fijar la receta de calibración
  y verificar la implementación en SD3, antes de exponer el piloto.
- **Piloto.** `R=30` por A01–A04 (120 estudios), con `B=99` técnico propuesto
  para comprobar tiempos, memoria, estados de fallo y reanudación. Antes
  de correr, acordar los límites efectivos y el subconjunto técnico que se
  repetirá con `B=499/999` para estimar coste y estabilidad de cuantiles.
  Fijar el subconjunto por identificadores antes de correr y reutilizar los
  sorteos iniciales cuando se amplíe B. Medir cuantiles y anchuras puntuales
  y familiares si se propone reportar ambos. Los resultados del piloto
  permiten reparar código y decidir viabilidad.
  La cobertura operativa, el sesgo, la anchura y los errores tipo I que
  sustenten una recomendación corresponden a la evaluación con R/B finales.
- **Evaluación.** Mantener raíces de semillas distintas para controles,
  piloto, evaluación principal y reservada. Versionar el algoritmo de
  derivación con identificadores de escenario, réplica externa y réplica
  bootstrap. Definir grupos de emparejamiento para que los métodos vean las
  mismas simulaciones y A03–A04 compartan los sorteos correspondientes con
  D. Congelar reglas y configuración antes de la evaluación. E01–E02 y
  R01–R02 quedan fuera del piloto, de la depuración y de la selección de
  reglas, con resultados accesibles después de congelar el procedimiento.
  Registrar fallos sobre todos los intentos y métricas pareadas según §8.

### Decisiones que deben constar en la aprobación

| Decisión | Evidencia y parámetros para revisión |
|---|---|
| Diseño y elegibilidad | Confirmar núcleo, edades del balanceado, D, población y verdad en cada comparación. Revisar bins, condición, concentración, retiradas y lotes unitarios con las fichas de los MVP 1–3. Confirmar la rama empírica descriptiva. |
| Comparadores, calibración y fallos | Confirmar E1/H0/H1 y los criterios de SD3. Acordar especificación de GLS (límites de escala, convergencia y máximos), familia EB, ajuste de referencia y regularización de Σ. SD3 deja versión ejecutable, matrices, pruebas y códigos de fallo antes del piloto. |
| Reserva y reproducibilidad | Aprobar la tabla de celdas, parámetros adversarios, emparejamientos, algoritmo y raíces de semillas, aislamiento de la reserva y ubicación persistente. Confirmar reglas para cualquier cambio previo a abrir la evaluación. |
| Inferencia y precisión | Confirmar las tres regiones de §8, intervalos completos y referencias de §7, método y nivel de intervalos MC, criterio familiar, sesgo relativo 0,05 y mínimo propuesto de 95 % de réplicas bootstrap válidas. Para clasificar cobertura puntual, la regla propuesta exige que todo el intervalo MC quede dentro de 0,93–0,97. Acordar tolerancias de estabilidad de cuantiles y anchuras y cómo clasificar fallos antes de evaluar. Para Bonferroni de tres regiones, B=499 representa aproximadamente cuatro sorteos esperados por cola antes de fallos. |
| Recursos y autorización | Aprobar B técnico, subconjunto de estabilidad, horas CPU y tope RAM efectivos, margen de interrupción, calendario y almacenamiento. Mantener USD 0. Aprobar expresamente SD3 y el piloto condicionado a sus controles. Congelar R/B finales y autorizar evaluación en SD5 con medidas del piloto. |

Al cerrar G1, reconciliar la propuesta y este plan en la revisión aprobada.
Los elementos pendientes de SD3 se verifican antes del piloto, y cualquier
cambio científico al plan revisado vuelve a los tres integrantes.

### Configuración candidata para cerrar G1

Valores aprobados el 2026-11-29 en la revisión `5a349d4` para los campos
que `2bf5b6c` dejó abiertos. El alcance
aprobado conserva E1/H0/H1, las 68 regiones en EB, las tres regiones
principales de §8 y la rama empírica descriptiva.

| Campo | Configuración propuesta y comprobación |
|---|---|
| Regla de G3 | Auditar los diseños preespecificados sin volver a seleccionar ventanas ni edades. Exigir estimabilidad a `10⁻¹⁰` y reportar sensibilidad a `10⁻⁸/10⁻¹²`. Documentar soporte con ≥5 por celda agrupada extremo/grupo, condición ≤100 en la parametrización del MVP 3 y concentración máxima por sitio ≤0,50. Informar aportes de sitio y marcar el soporte como frágil si una retirada vacía una celda agrupada. Conservar A como escasez y D como sensibilidad metodológica aunque fallen diagnósticos. El mínimo de 4 años sigue aplicando a la decisión histórica del MVP 2. Reportar rango y restricciones de software por separado. |
| E1 | Inicializar con OLS conjunto en `W`. Alternar mínimos cuadrados con pesos `1/v_j` y varianzas de sitio iguales a la media de los residuos al cuadrado del sitio. Acotar `v_j` entre `10⁻⁴` y `10⁴` veces la media residual cuadrática del ajuste inicial, con tope de 200 iteraciones y cambio máximo de `10⁻⁶` en log-varianzas. Reajustar con los pesos finales. Registrar límites activos, fallo de rango, varianza inicial degenerada y falta de convergencia. Para el intervalo convencional, usar el error estándar GLS con las varianzas de sitio estimadas tratadas como fijas y cuantiles normales. |
| EB y calibración | Probar en SD3 ComBat paramétrico de localización y escala con EB, misma versión y opciones para H0/H1. Para la calibración de Σ, usar residuos del E1 sobre originales divididos por escalas de sitio relativas. Definir la escala relativa como la raíz de `v_j` normalizada por su media geométrica ponderada por `n_j/N` dentro de cada región. Calcular covarianza muestral y aplicar λ=0,20 hacia su diagonal. Usar la misma receta de residuos en el generador bootstrap, con la media e interceptos estimados por E1. Registrar matrices y escalas y fallar explícitamente ante diagonal degenerada. SD3 verifica la implementación y fija sus versiones antes del piloto. |
| Escenarios y semillas | Adoptar las 16 celdas principales de la ficha y R01–R02 con λ=0,60 como reserva suplementaria. Usar SHA-256 sobre un arreglo JSON UTF-8 de campos ordenados `[raíz, grupo, réplica externa, réplica interna, componente]`. Proponer las raíces `abide1-g1-control-v1`, `abide1-g1-piloto-v1`, `abide1-g1-evaluacion-v1` y `abide1-g1-reserva-v1`. Usar los 128 bits iniciales en orden de bytes de mayor a menor peso con PCG64. Fijar el orden de sitios, filas y regiones y numerar réplicas desde 1, con índice interno 0 para el estudio externo. Cada par A–D comparte grupo en evaluación y D restringe la réplica de A. Verificar reproducción y ausencia de semillas reutilizadas entre grupos distintos. |
| Piloto y recursos | `R=30` y `B=99` por A01–A04. Repetir la réplica externa 1 de cada celda con prefijos anidados `B=499/999`. Proponer una tarea a la vez, un hilo de cómputo por tarea, tope de 8 horas CPU y 4 GiB de RAM, con checkpoints locales excluidos de Git y USD 0. Detener al alcanzar un tope y llevar a SD5 una proyección con 25 % de margen para interrupciones. Contabilizar también tiempo de pared y fallos. |
| Inferencia y precisión | Contabilizar fallos en el denominador operativo y emitir intervalos bootstrap solo con ≥95 % de réplicas internas válidas. Usar intervalos de Wilson bilaterales al 95 % para tasas Monte Carlo y el criterio de contención de §8 para cobertura puntual. Registrar cobertura familiar Bonferroni como métrica secundaria con su intervalo MC. Como tolerancia técnica, proponer cambio ≤`0,05σ_r` por límite del intervalo al pasar de B=499 a 999 en el subconjunto del piloto. El subconjunto orienta la decisión de coste y estabilidad. SD5 fija el B final y la comprobación de estabilidad de evaluación antes de abrir la reserva. |

- Un contraste estimable en W deficiente se registra como tal. La exigencia
  operativa de rango completo de esta versión de E1 se registra aparte, igual
  que las restricciones de H0/H1. Un límite activo de varianza se informa
  como alerta en un ajuste convergente. Falta de convergencia, rango
  incompatible, varianza inicial degenerada o cálculo no finito invalidan E1.
- Para bootstrap, generar las 68 regiones de la misma persona como
  `Y*_{ir}=(Wβ̂)_{ir}+δ̂_{jr} ε*_{ir}`, con interceptos de sitio en W y
  `ε*_i ~ N(0,Σ̂)` independiente por persona. Usar `Θ̃=l_W'β̂` y las mismas
  tablas bootstrap entre métodos dentro del diseño. Si la covarianza
  regularizada no permite una factorización estable, registrar el fallo y
  revisar la receta en SD3. Cada diseño ajusta su generador bootstrap a
  sus propias filas.
- Para la huella de semillas usar JSON compacto sin espacios, decimales
  enteros y etiquetas ASCII. Usar como grupo el ID de celda, salvo los
  emparejamientos D01 con A03 y D02 con A04. Usar `site-location` y
  `site-scale` con ambos índices en 0 para sorteos técnicos fijos por
  celda, y `outer-error` con índice interno 0 para los residuos externos.
  Usar `bootstrap-error` con los índices de ambas réplicas y el ID de
  celda propio para el bootstrap. E01–E02 y R01–R02 usan la raíz de reserva.
- Aplicar las 8 horas CPU al piloto completo, sumando intentos y
  reanudaciones, incluidos los prefijos de estabilidad. Registrar las
  tareas interrumpidas y reanudar solo desde el último checkpoint completo
  compatible. La propuesta usa disco persistente de la estación de trabajo
  del proyecto bajo `data/derived/`, excluido de Git. La persistencia y la
  capacidad disponible se verifican antes del piloto.

El [registro conjunto](05_TEAM_DECISIONS.md#registro-de-revisión-conjunta)
deja constancia de la adopción. Los límites de cómputo son topes del piloto. SD5
fijará el calendario, coste y alcance efectivo de la evaluación con el
rendimiento medido. Una instalación o entorno queda identificado con sus
versiones en SD3, y los controles preceden a cualquier corrida del piloto.

## Cómputo en Colab gratuito

**Hecho verificado el 2026-10-17:** Colab no garantiza recursos ni publica una
cuota fija; las sesiones pueden interrumpirse y sus máquinas son temporales.
Fuente: [FAQ oficial](https://research.google.com/colaboratory/faq.html).
Tres integrantes no equivalen a un presupuesto garantizado de horas por día.

**Diseño propuesto:** CPU primero; no asumir aceleración GPU para GLS/ComBat.
Cada integrante trabaja interactivamente en su propia sesión con unidades
independientes previamente asignadas. No convertir las sesiones en workers
distribuidos ni usar cuentas adicionales para eludir límites del servicio.

Antes de evaluación, implementar tareas identificadas por
`scenario_id / replicate_id / config_hash / seed`. Una réplica genera las
68 regiones y alimenta los tres métodos, preservando comparación pareada.
Semillas derivadas de identificadores estables; no de la persona, hora o sesión.
No dividir EB por regiones para abaratarlo.

Guardar por lote resultados y checkpoints atómicos, commit, configuración,
versiones, verdad, semillas, estado/fallos, tiempo, RAM y denominadores. La
reanudación debe saltar solo tareas completas con configuración idéntica;
agregar sin duplicados y rechazar mezclas de versiones. Estas capacidades
están **por implementar**, no disponibles en los scripts descriptivos actuales.

La ubicación persistente la decide el equipo antes de correr; autorizar por
separado cualquier conexión de cuenta (por ejemplo Drive). No guardar tokens
en notebooks ni comprometer checkpoints individuales en Git. Los notebooks
que se publiquen deben revisarse con salidas limpias.

El piloto medirá segundos por estudio/bootstrap, RAM y coste de recuperación.
Sumar `R × coste por réplica completa` por cada celda principal o suplementaria
y añadir el coste de sensibilidades, incluyendo B, fallos, transferencia y
margen de interrupciones declarado. Para diseños, bases y condiciones fuera
del piloto, SD5 debe justificar una cota de tiempo y RAM por tarea a partir
del tamaño, las dimensiones de X y los límites de iteración acordados.
Si la cota no es defendible, no comprometer esos lotes en la evaluación.
Comparar la proyección con las horas realmente disponibles medidas por los integrantes. R=1.000–2.000 y
B=499/999 siguen siendo propuestas sujetas a precisión; no promesas de ejecución.

Si no cabe: priorizar una evaluación menor previamente acordada y precisa,
posponer sensibilidades opcionales o declarar que no se puede responder.
No rebajar R/B silenciosamente, borrar fallos ni usar escenarios reservados
para elegir una regla. La adquisición de cómputo queda fuera del presupuesto.

## Alcance anterior a la aprobación de G1

Antes de G1 se compartió el repositorio, se verificaron fuentes y se
auditaron covariables. La instalación de implementaciones de investigación,
la calibración del generador y las simulaciones empezaron con el alcance
del [acuerdo conjunto](05_TEAM_DECISIONS.md#registro-de-revisión-conjunta).
El [MVP de robustez](09_DESIGN_ROBUSTNESS_MVP.md) aportó a SD1
la retirada de sitios con edades fijas y una comparación de ventanas. El
[MVP de forma de la edad](10_AGE_BASIS_MVP.md) compara bases lineal y
cuadrática y sustenta la [decisión técnica de G1](05_TEAM_DECISIONS.md#decisión-técnica-de-g1-tras-el-mvp-3).
La auditoría descriptiva propuesta no se presenta como regla de calibración
validada. Una regla predictiva general requerirá variar y reservar diseños,
además de los escenarios actuales; véase §4 de la propuesta.

## Evidencia de los controles de SD3

Verificado con el plan y configuración aprobados en `2bf5b6c` y `5a349d4`,
Python 3.13.14, NumPy 2.5.3 y SciPy 1.18.1.

| Puerta | Evidencia local | Resultado |
|---|---|---|
| G3 | Matrices para A observado y balanceado y para D, en bases lineal y cuadrática. Registro de rango, espectro, estimabilidad, celdas, concentraciones, pesos y exclusiones. | A observado tiene 1.027 filas en 20 sitios; su contraste amplio sigue estimable y pierde una celda al retirar CALTECH. A balanceado tiene 1.052 filas. D conserva 533 filas en 19 sitios al excluir SBL, con mínimo agrupado de cinco en los extremos. Los diseños son admisibles para los tres comparadores. |
| G4 | Recuperación de coeficientes conocidos y control aditivo OLS. Intervalo conjunto reproducido mediante residualización de sitio y pseudoinversa. | Errores absolutos máximos `2,00×10⁻¹⁵` (coeficientes), `1,11×10⁻¹⁵` (identidad puntual) y `1,67×10⁻¹⁵` (intervalos). |
| G5 | Matrices E1/H0/H1 inspeccionadas, recuperación de verdad estructural, igualdad de filas comunes A–D, verificación de semillas y prefijos bootstrap, casos de fallo e intervalos con denominadores explícitos. | 18 matrices, 359.640 semillas comprobadas y 10 réplicas bootstrap de control válidas. Se calibró la referencia de nivel, escala y dependencia en 68 regiones. La rama empírica conserva su alcance descriptivo. |

Para ComBat paramétrico se usa una implementación local en doble precisión
con iteración acotada y convergencia explícita. Las matrices protegidas de
H0 y H1 coincidieron con las matrices que usa neuroCombat 0.2.12 tras su
conversión a `float32`. En seis comparaciones lineales y cuadráticas, la
máxima diferencia de los valores armonizados fue `1,81×10⁻⁶ mm`.
La revisión independiente también contrastó el resultado con una
implementación escalar y obtuvo diferencia máxima `2,38×10⁻¹¹ mm`.
[Código de referencia de neuroCombat](https://github.com/Jfortin1/neuroCombat).

Reproducir desde la raíz con el derivado local existente y una ruta nueva.
La referencia externa se usa para verificar y queda fuera del entorno mínimo
del piloto. Instalar ambas listas si se ejecutan también las pruebas de los
MVP descriptivos.

```bash
uv pip install --python .venv/bin/python -r requirements-cortical-benchmark.txt
uv pip install --python .venv/bin/python neuroCombat==0.2.12 pandas==3.1.1
OPENBLAS_NUM_THREADS=1 .venv/bin/python scripts/verify_cortical_benchmark.py \
  --input data/derived/abide1_freesurfer_thickness.csv \
  --output data/derived/cortical-controls --compare-upstream
```

`summary.json` identifica la entrada, versiones, código y controles.
`private_matrices.npz` y `local_reference_parameters.npz` se conservan fuera
de Git junto con el derivado. Los controles usan la raíz de semillas de SD3.

## Evidencia del piloto y decisión de SD5

El 2026-11-29 se completaron los 120 estudios de A01–A04 y 15.480 sorteos
bootstrap internos únicos. Cada celda tuvo 30 estudios con prefijo B=99.
La primera réplica de cada celda incluyó los prefijos B=499 y B=999 en la
misma serie. Los tres métodos completaron todos los ajustes externos e
internos en las 68 regiones. Las tres regiones principales alcanzaron el
mínimo de réplicas válidas en todos los intervalos del piloto. No hubo
interrupciones y el coste fue USD 0. El proceso consumió **697,2 segundos CPU**,
con un pico RSS de **280,8 MiB** y 742,8 segundos de pared sumados por tarea.
La ejecución usó un hilo, la raíz `abide1-g1-piloto-v1` y el código de
`34aa517`. Las condiciones reservadas permanecen cerradas.

| Estabilidad de límites, B=499 a B=999 | Límites que cambiaron más de `0,05σ_r` | Mayor cambio de límite | Mayor cambio de anchura |
|---|---:|---:|---:|
| Puntual | 1 de 108 | `0,0525σ_r` | `0,0633σ_r` |
| Bonferroni de tres regiones | 7 de 108 | `0,0737σ_r` | `0,1080σ_r` |

El recuento incluye los tres métodos, las tres regiones principales, los
dos límites y el contraste amplio en A01–A04. A03–A04 aportan además el
contraste corto para la futura comparación a edades fijas. Los cambios de
límites y anchuras coinciden entre las variantes básica y de error plug-in
al ampliar B dentro del mismo estudio. El piloto estableció viabilidad
técnica local en A observado. La estabilidad según la tolerancia aprobada
quedó sin demostrar para ese subconjunto, en especial en las colas
Bonferroni. La cobertura y el sesgo comparativo se deciden con la evaluación.

**Proyección para SD5.** El cociente máximo observado entre CPU del estudio
y sorteos internos fue 0,06961 s por sorteo, incluidos los ajustes externos
y la escritura. Aplicando esa tasa a `celdas × R × B` y añadiendo el 25 % de
margen acordado, con R=1.000 las cuatro celdas observadas de A tomarían unas
48 h CPU con B=499 y 97 h con B=999. Si las otras celdas costaran lo mismo,
las 16 principales más las 2 suplementarias tomarían 217 o 435 h CPU,
respectivamente, antes de los análisis adicionales por base. Con R=2.000
se duplicarían esos valores. La extrapolación es condicional. En SD5 falta
justificar las cotas para los diseños y bases fuera del piloto y contrastar
la carga con la capacidad efectiva del equipo. Como referencia de precisión,
si la cobertura observada fuera exactamente 0,95, Wilson al 95 % daría
`[0,9347; 0,9619]` con 1.000 estudios y `[0,9396; 0,9587]` con 2.000.
Las tasas cerca de los márgenes requieren considerar resultados inconclusos.

**Decisión pendiente de SD5.** Acordar el presupuesto CPU y calendario
efectivos, la cota por tarea fuera de A observado y la respuesta al criterio
de estabilidad. Las opciones del plan son comprobar un B mayor en un
subconjunto técnico preespecificado, acordar un alcance menor que preserve
los controles y la separación de la reserva, o declarar que la precisión
requerida no cabe. Congelar R/B y el alcance antes de abrir la evaluación.

Recalcular los denominadores, límites, anchuras y coste desde los
checkpoints sin generar más sorteos. Ajustar `--controls` a la carpeta de
control cuya huella consta en el manifiesto del piloto.

```bash
OPENBLAS_NUM_THREADS=1 .venv/bin/python scripts/summarize_cortical_pilot.py \
  --controls data/derived/cortical-controls
```

La salida `data/derived/cortical-pilot/technical-evidence.json` de la
ejecución tiene SHA-256
`62299a95ea89add7b7783e2d69f5c9ef31734aba82df04af7b71e4314fa9cb73`.
El ejecutor registra configuración y huellas por estudio en `state.json`.
La CLI `scripts/run_cortical_pilot.py` exige el `summary.json` de control
con la misma entrada, versiones y código. El bloqueo local y el registro
CPU son comunes a todo el piloto. Una interrupción capturable contabiliza
el intento y conserva los checkpoints completos. Después de una caída sin
registro final, el ejecutor pide reconciliar el consumo antes de reanudar.

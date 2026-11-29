# Plan operativo científico — propuesta para revisión conjunta

Estado: **borrador; no autoriza ejecución científica**. Complementa el
[protocolo](03_REFINED_PROPOSAL.md), sin reemplazar sus fórmulas, escenarios
o reglas. Los [acuerdos y pendientes](05_TEAM_DECISIONS.md) distinguen decisiones
comunicadas por Camilo de aprobación conjunta. Las tres personas revisan las decisiones científicas.

**Actualización 2026-11-29.** Los MVP 1–3 aportan la evidencia descriptiva
de SD1. La ficha de G1 de este plan reúne las propuestas que las tres personas
deben revisar en la misma revisión de Git. El [registro de decisiones](05_TEAM_DECISIONS.md)
conserva el estado de aprobación.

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
- **Bloque D propuesto, sujeto al presupuesto.** Definir dos celdas de diseño restringido en la
  ventana P20–P80 `[12,22)` (534 filas), con técnica de localización y escala,
  bajo señal nula y alternativa. Emparejar cada celda con su análoga de A
  observada, derivando de A el contraste secundario de 13,5 y 17,3 años
  sin volver a generar ni ajustar por el mero cambio de extremos. Usar el
  mismo `m_rj(a,s,d)` en años y la misma escala generadora por región en
  ambos diseños, con pesos `n_j/1027` y `n_j/534`, respectivamente. D toma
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

## Trabajo antes de la configuración inferencial aprobada

Permitido ahora: compartir el repositorio, reconstruir/verificar fuentes,
revisar documentos y auditar descriptivamente covariables. Pendiente de G1:
instalar implementaciones de investigación, ajustar modelos, calibrar el
generador con ajustes o ejecutar simulaciones. El MVP implementa la parte
descriptiva de SD1; la aceptación conjunta y la decisión de elegibilidad siguen
pendientes. El [MVP de robustez](09_DESIGN_ROBUSTNESS_MVP.md) aporta a SD1
la retirada de sitios con edades fijas y una comparación de ventanas. El
[MVP de forma de la edad](10_AGE_BASIS_MVP.md) compara bases lineal y
cuadrática y sustenta la [decisión técnica de G1](05_TEAM_DECISIONS.md#decisión-técnica-de-g1-tras-el-mvp-3).
La auditoría descriptiva propuesta no se presenta como regla de calibración
validada. Una regla predictiva general requerirá variar y reservar diseños,
además de los escenarios actuales; véase §4 de la propuesta.

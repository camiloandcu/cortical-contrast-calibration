# MVP de sensibilidad a la forma de la edad

Camilo autorizó cerrar el tercer MVP descriptivo y tomar la decisión técnica
de G1. Esta revisión usa solo covariables y banderas. La aprobación conjunta
de G1 y del plan de ejecución corresponde a los tres integrantes.

## Reglas congeladas antes de ejecutar

- Comparación principal de sensibilidad a **13,5 y 17,3 años** en la cohorte
  completa y en la ventana P20–P80 del [segundo MVP](09_DESIGN_ROBUSTNESS_MVP.md).
  Mantener la regla de cuatro años del segundo MVP. La comparación de 3,8
  años es una pregunta nueva, condicionada a relevancia científica.
- Control de escasez de **11,6 y 20,0 años** en la cohorte completa.
- Por cada conjunto de filas, comparar la base lineal existente con una base
  que añade el cuadrado de la edad estandarizada, residualizado respecto a
  intercepto y edad lineal. Añadir la interacción de cada término cuadrático
  con sexo, diagnóstico y ambos. Usar la misma transformación al evaluar
  el contraste. Mantener filas y edades entre bases.
- Retirar un sitio a la vez dentro de cada población y par de edades.
  Reconstruir ambas bases con las mismas filas restantes. Conservar las
  edades fijas y las tolerancias SVD del primer MVP.
- Informar rango, residuo, estabilidad, soporte por extremo y grupo,
  concentración por sitio y grupo, y factor de varianza bajo errores
  independientes de varianza unitaria. Comparar el cociente cuadrático/lineal
  solo para las mismas filas y el mismo contraste. La elegibilidad
  inferencial y la cobertura se evalúan en sus etapas respectivas.

## Decisión que permite para G1

Si el contraste estrecho es estimable bajo ambas bases tras todas las
retiradas y conserva observaciones en las ocho celdas agrupadas, conservarlo
como sensibilidad de diseño para revisión del equipo. Si falla alguna de
esas condiciones, mantenerlo como diagnóstico descriptivo. El escenario
amplio completo permanece como referencia de escasez de la simulación.
La base lineal sigue siendo la opción principal propuesta y la cuadrática
una prueba de sensibilidad. La decisión técnica debe documentar qué
evidencia respalda avanzar a revisión del protocolo y qué impide autorizar
la ejecución.

## Entrega y criterios de verificación

Comando local, ficha HTML, tablas agregadas y resumen con huellas. Verificar
que ambas bases comparten filas y edades, recalcular una comparación con
otra parametrización, comprobar casos sintéticos donde la base lineal es
estimable y la cuadrática puede fallar, y reproducir las salidas del tercer
MVP y de ambos MVP previos en un clon limpio.

## Resultados para la decisión técnica de G1

| Población y edades (años) | n | Lineal | Cuadrática | Razón cuadrática/lineal |
|---|---:|---:|---:|---:|
| Completa, 13,5 y 17,3 | 1.027 | 0,00997 | 0,02248 | 2,25 |
| P20–P80, 13,5 y 17,3 | 534 | 0,15109 | 0,23821 | 1,58 |
| Completa, 11,6 y 20,0 | 1.027 | 0,04872 | 0,10092 | 2,07 |

Los valores son factores de varianza bajo errores independientes de varianza
unitaria. Las tres configuraciones tienen rango 27/27 con la base lineal y
31/31 con la cuadrática. Ambas bases mantienen estimabilidad con las tres
tolerancias en las 60 retiradas. A edades cortas, ambas poblaciones conservan
soporte agrupado en las ocho celdas tras cada retirada. En el control amplio,
retirar CALTECH deja una celda agrupada vacía.

Para la misma comparación corta, el factor de la ventana es 15,15 veces el de
la cohorte completa con la base lineal y 10,60 veces con la cuadrática.
Para ese par de edades, los recuentos de las ocho celdas y los sitios que
aportan a cada una coinciden entre poblaciones al comparar la misma retirada,
incluido el diseño sin retiradas. La menor razón cuadrática/lineal dentro de la ventana describe su sensibilidad
relativa a añadir curvatura. Los niveles absolutos dependen de las filas
disponibles. Los factores no miden precisión empírica.

La [decisión técnica de G1](05_TEAM_DECISIONS.md#decisión-técnica-de-g1-tras-el-mvp-3)
registra la recomendación y los pendientes de aprobación.

## Verificación

Pasaron 15 pruebas automatizadas. Una revisión estadística independiente
reconstruyó los 63 pares con monomios por grupo, una referencia de sitio
alternativa y factorización QR. Coincidieron soporte, estimabilidad y
concentración y, con una diferencia absoluta máxima inferior a 10⁻¹⁵,
los 126 factores de varianza. La revisión científica verificó la
coherencia de G1, G3 y SD3 en el registro de decisiones.

Un clon limpio reconstruyó el derivado y reprodujo los 28 archivos de los
tres MVP byte a byte. El verificador local confirmó las 2.077 huellas
del manifiesto. La reproducción por otro integrante queda pendiente.

Reglas en `f483468`, código en `f3c2f9b` y `79c2988` y pruebas en `cdc5e7e`.

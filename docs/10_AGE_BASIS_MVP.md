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

# MVP de robustez del contraste por edad y sitio

Camilo autorizó el 2026-11-29 iniciar el segundo MVP descriptivo. Se adopta
el alcance recomendado de 12–16 horas como tope de planificación, con los
datos locales y cómputo de costo cero. El resultado es una ficha de decisión
para el semillero y GNA. El [primer MVP](08_SEMINAR_MVP.md) y el [plan
científico](06_SCIENTIFIC_DEVELOPMENT_PLAN.md) conservan su alcance.

## Pregunta y reglas fijadas antes de ejecutar

¿Qué comparación de edades sigue siendo estimable al retirar un sitio y
dónde pierde el respaldo de observaciones cercanas a las edades del contraste?
El análisis usa el modelo lineal compartido con interceptos de sitio del
primer MVP y solo sus covariables y banderas de integridad.

- Usar la cohorte completa con 68 regiones válidas. Replicar como referencia
  la ventana inclusiva P10–P90 del primer MVP.
- Definir tres ventanas nuevas con percentiles agrupados P15–P85, P20–P80
  y P25–P75, calculados en la cohorte completa con edad observada. Conservar
  los bins íntegros de dos años dentro de cada intervalo. Redondear el extremo
  inferior hacia arriba y el superior hacia abajo al múltiplo par más cercano.
  Estas tres ventanas incluyen el borde inferior y excluyen el superior.
  Registrar ventanas vacías y duplicadas, si aparecen.
- En la cohorte completa fijar a0 y a1 con P25 y P75 de las filas con
  covariables completas, por el método del primer MVP. Hacer lo mismo
  por separado en cada ventana. Evaluar las ventanas como contrastes
  distintos cuando cambien las edades o la población.
- Dentro de cada configuración retirar cada sitio que aporta a la matriz
  exactamente una vez. Mantener a0 y a1, reconstruir la matriz y registrar
  estimabilidad, factor de varianza bajo errores independientes de varianza
  unitaria y su razón respecto a la matriz original. La referencia de sitio,
  la media, la escala y las proporciones de sitio pueden cambiar al recomponer
  la muestra. Los interceptos de sitio se cancelan en el contraste compartido.
- Registrar por extremo y grupo cuántas personas y sitios aportan al bin de
  pertenencia, y si retirar algún sitio deja el recuento agrupado en cero.
  Comparar también el mínimo entre las ocho celdas extremo × grupo y la
  mayor concentración de peso cuadrático entre sitios.

## Decisión descriptiva preespecificada

Una ventana entra a discusión si cumple simultáneamente estas condiciones.

1. Conserva al menos cuatro años de separación entre edades de contraste.
2. Mejora, frente a la cohorte completa, el mínimo número de sitios que
   aporta a una celda extremo × grupo. Conserva o mejora el mínimo recuento
   agrupado y mantiene o reduce la máxima concentración por sitio.
3. Tiene estimabilidad estable con las tres tolerancias del primer MVP,
   tanto en el diseño completo de la ventana como al retirar cada sitio.
   Ninguna retirada deja una celda agrupada extremo × grupo vacía.

Si varias cumplen, destacar la de mayor separación entre edades y, en caso
de empate, menor concentración máxima por sitio. Si la evidencia no distingue
dos ventanas tras esos criterios, mostrar ambas. Si ninguna cumple, conservar
la cohorte completa como referencia descriptiva de escasez para la discusión
del futuro piloto. Estos criterios son operativos para esta ficha. La
elegibilidad inferencial y la precisión quedan pendientes de aprobación
y evaluación. G1 y el plan de ejecución gobiernan el trabajo con modelos de
grosor, armonización y simulación.

## Entrega y verificación

Un comando local reutiliza la entrada y las dependencias del primer MVP y
entrega tablas de configuraciones, retirada de sitios y soporte, una figura
en PNG y SVG, una ficha HTML y un resumen con huellas de entrada y salida.
La verificación debe reproducir las dos configuraciones de referencia,
comprobar que cambiar los sitios conserva las edades, y usar un caso
sintético donde la retirada pierda estimabilidad y otro donde solo se
pierda soporte observado. Las entregas contienen agregados.

## Resultados y verificación

El [README](../README.md#ejecutar-el-mvp-de-robustez) describe el comando.
La ficha local está en `data/derived/design_robustness/report.html`.
El SHA-256 del derivado coincide con la [entrada del primer MVP](08_SEMINAR_MVP.md#evidencia-de-implementación--2026-11-29).

| Configuración | n | a0–a1 (años) | Mínimo personas / sitios por celda | Mayor concentración inicial | Retiradas que dejan celdas vacías |
|---|---:|---|---:|---:|---:|
| Completa | 1.027 | 11,6–20,0 | 2 / 1 | 28,6 % | 1 |
| P10–P90 | 821 | 12,2–18,0 | 3 / 1 | 37,7 % | 1 |
| P15–P85 | 583 | 13,7–18,2 | 3 / 1 | 29,1 % | 1 |
| P20–P80 | 534 | 13,5–17,3 | 5 / 4 | 26,3 % | 0 |
| P25–P75 | 481 | 13,3–16,7 | 5 / 4 | 32,4 % | 0 |

Las 99 retiradas conservan la estimabilidad en las tres tolerancias.
En la cohorte completa, retirar CALTECH deja sin observaciones al grupo
femenino ASD en el bin [20, 22). Retirar NYU multiplica por 1,43 el factor
de varianza teórico en esa misma configuración. Son dos propiedades
distintas del diseño, documentadas en `endpoint_support.csv` y
`site_deletions.csv`.

Ninguna ventana reúne los seis criterios para destacarla en la ficha.
P20–P80 cumple cinco, con separación de 3,8 años frente al mínimo fijado
de 4. El resultado deja abierta una pregunta para el equipo: si vale la
pena estudiar un contraste de edades más próximas. La cohorte completa
queda como escenario descriptivo de escasez para la discusión.

Pasaron las doce pruebas automatizadas, incluidas las de ambos MVP. La
revisión independiente reprodujo las cinco configuraciones, las 99 retiradas
y las 832 celdas agrupadas con una parametrización alternativa. La ficha y
los CSV distinguen los vacíos iniciales de aquellos causados por una retirada.
Un clon limpio reconstruyó el derivado y reprodujo byte a byte las 15
salidas del primer MVP y las siete del segundo. La revisión visual en
Chromium a 390 y 1.280 px comprobó las tablas y el mapa tras la corrección.
Queda pendiente la reproducción por otro integrante del equipo.

Reglas y alcance en `7a973f8`. Implementación y pruebas en `cb295f5`,
`7f0c339`, `6794ab1`, `ebed364`, `371383f`, `e9ac2e3` y `3736f3e`.

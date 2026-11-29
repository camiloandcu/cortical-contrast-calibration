# MVP: qué comparaciones corticales permite el diseño ABIDE I

Plan inicial: **2026-11-28**. Implementación descriptiva autorizada por Camilo
el **2026-11-29**. El alcance termina con la entrega técnica de la auditoría.
Fuente científica: [propuesta revisada](03_REFINED_PROPOSAL.md). Evidencia y
objeciones: [revisión adversarial](review/05_ADVERSARIAL_REVIEW.md).

## Objetivo y decisión que permite

Construir una auditoría reproducible de las covariables que muestre dónde una
comparación edad × sexo × diagnóstico depende de escasez o extrapolación, antes
de atribuir diferencias de grosor a la biología o a la armonización.

Pregunta para el semillero: **¿qué permite comparar realmente ABIDE I antes de
armonizar el grosor cortical?** La pregunta de calibración permanece en el
protocolo completo; este MVP prepara su evaluación, no la resuelve.

Público: semilleristas y profesores. Evaluación: rigor y aplicabilidad.
Interlocutor identificado: John Fredy Ochoa Gómez, línea de neuroimagen de GNA.
Resultado deseado: orientación científica y una reunión para evaluar continuidad;
no se presupone vinculación. La conexión documentada está en la revisión.

**Producto mínimo:** un comando local que lea el derivado existente y produzca
tablas agregadas, tres figuras y un informe HTML autocontenido.

## Capacidad y secuencia

Tope del MVP técnico: **3 bloques × 6 = 18 horas**, incluidas integración,
revisión y verificación, con cómputo local sin costo. El tiempo sobrante queda
disponible para explorar una entrega posterior cuando se acuerde su alcance.

| Bloque | Trabajo previsto | Salida y parada |
|---|---|---|
| 1 | Fijar reglas, verificar procedencia, implementar agregados y reconciliar conteos | Tablas reproducibles con vacíos y exclusiones explícitos |
| 2 | Implementar diagnósticos de matriz y contraste, y verificar álgebra y exclusiones | Diagnósticos verificados o reducción al núcleo descriptivo |
| 3 | Generar informe y figuras, revisar, reparar y reproducir | Salidas congeladas y estado de aceptación registrado |

## Entradas, salidas y límites

Entrada local: data/derived/abide1_freesurfer_thickness.csv, reconstruida según
el README. Leer identificadores, edad, sitio, sexo/diagnóstico del proveedor,
banderas de integridad y QA. No leer valores de grosor para escoger reglas ni
edades; conservar datos individuales e identificadores solo localmente.

Referencias descriptivas recontadas el 2026-11-28: 1.035 personas con ambos
archivos, 1.027 con 68 medidas positivas/finitas y 773 tras el filtro ilustrativo
de anatomía. En completas: 437/62/433/95 en el orden ASD masculino/femenino y
control masculino/femenino. Verificar, no copiar cifras sin comprobar entradas.

Salidas previstas bajo data/derived/seminar_mvp/ —locales, sujetas a exclusiones—:

- Tablas: flujo y exclusiones, grupos por sitio, edad por grupo/sitio/bin,
  configuraciones y diagnósticos del contraste.
- Figuras: flujo de participantes; mapa sitio × cuatro grupos; distribución de
  edades por grupo con vacíos locales visibles. Exportar PNG y SVG.
- Informe HTML autocontenido con fuentes, configuración, versiones, fecha y
  límites; figuras y tablas rastreables a cada población.
- Resumen legible por máquina con conteos, comprobaciones y estado de cada
  diagnóstico. Publicar solo agregados revisados; nunca filas individuales.

Implementación prevista: scripts/build_seminar_mvp.py; un comando desde la
raíz; ruta de entrada y carpeta de salida explícitas. Verificar dependencias
disponibles antes de decidir el entorno y fijar versiones de las utilizadas.
Preferir biblioteca estándar para agregados; NumPy/Matplotlib para SVD y figuras
en el incremento descriptivo, sin paquetes de armonización ni servicios.
Si esos paquetes no están disponibles, se reduce el MVP al núcleo descriptivo.

No se ajustan resultados corticales, estiman asociaciones, calculan p-valores,
ejecuta ComBat, calibra un generador ni simula cobertura. No se añade EEG ni
información interna de GNA. El estudio de calibración completo conserva 68
regiones EB y sus puertas; no se comprime en este MVP.

## Configuraciones y diagnósticos por congelar el día 1

1. Diseño principal: 1.027 completas, con codificación y banderas verificadas.
   Filtro de 773: sensibilidad descriptiva de selección, nunca QC de superficies.
2. Mostrar el diseño completo y una ventana candidata basada en percentiles
   agrupados 10/90 de edad; documentar el cálculo, bordes e inclusión. No elegir
   la ventana que produzca una conclusión más atractiva ni llamarla elegible.
3. Bins uniformes de 2 años, anclados en múltiplos pares que cubran toda la edad
   observada; intervalos cerrados a izquierda y abiertos a derecha. Incluir
   celdas cero, faltantes y cualquier exclusión en los denominadores. Las tablas
   históricas tienen bins más amplios después de 18: no reutilizarlas como si
   fueran uniformes; nuevos agregados con nombre distinto.
4. Para ilustrar Θ, usar en cada configuración las edades agrupadas P25/P75,
   redondeadas a 0,1; si coinciden, registrar que el contraste es degenerado.
   Matriz lineal jerárquica de §5 de la propuesta; misma codificación y columnas
   para formar el contraste como diferencia de predicciones. No se estima Θ.
5. Calcular por SVD rango y residuo de estimabilidad del contraste según §4;
   reportar condición, concentración por sitio/grupo y factor Σh². Una prueba
   algebraica aprobada no convierte el diseño en suficiente ni valida intervalos.
6. Registrar vacíos en los bins de a0/a1 para cada grupo y sitio, separando
   soporte agrupado de soporte dentro de cada sitio. Reportar recuentos sin
   convertir 3/5/10 observaciones en garantías. La definición operativa es bin
   de pertenencia, no densidad continua ni validación del modelo compartido.

La restricción cambia población, pesos y edades: son objetivos distintos. La
auditoría de covariables conserva sitios unitarios y los señala; no aplica
automáticamente exclusiones propias de estimar escalas ComBat. Toda regla para
el protocolo inferencial seguirá su aprobación específica antes de resultados.

### Reglas operativas fijadas antes de generar diagnósticos

- Se comparan tres configuraciones: completas con 68 regiones válidas,
  completas en la ventana P10–P90 y sensibilidad anatómica de las completas
  con ambos revisores en `OK` y sin ventana adicional. El flujo parte del
  derivado bilateral y cubre las exclusiones a partir de ese CSV.
- Los percentiles interpolan linealmente en la posición `(n − 1)p` de las
  edades válidas ordenadas. P10–P90 se calcula en las completas con edad
  válida e incluye ambos extremos sin redondear. P25 y P75 se calculan
  en las filas de la matriz de cada configuración, con redondeo a una décima
  y empates al par. El rango común de bins usa las edades válidas del derivado.
- Las tablas conservan categorías de edad, sexo, diagnóstico y sitio faltantes.
  La ventana excluye edades faltantes y la matriz exige las cuatro covariables
  observadas. Se cuantifican las exclusiones y los faltantes por configuración.
- La edad de la matriz se centra por su media y se escala por su desviación
  estándar poblacional. Si P25 y P75 coinciden, el contraste es degenerado.
  Se usa el primer sitio léxico como referencia y los pesos totales de sitio
  en esas mismas filas. El diagnóstico usa las tres tolerancias de §4. El
  soporte en los extremos se calcula con las filas de la matriz e incluye ceros.

## Aceptación y revisión con agentes

| Criterio | Evidencia necesaria para el cierre técnico |
|---|---|
| Procedencia y denominadores | Entrada/versiones identificadas; sumas por grupo/sitio/bin reproducen población; faltantes y filtros explícitos |
| Estimabilidad correcta, si se incluye | Caso con rango completo; caso deficiente con contraste estimable; caso con contraste no estimable; invariancia ante referencia de sitio y reescalado coherente |
| Lectura científica | Informe distingue álgebra, extrapolación y precisión desconocida; no usa “calibrado”, “biología preservada” o “potencia suficiente” como resultados |
| Reproducción | Un integrante distinto ejecuta el comando siguiendo README y obtiene los mismos agregados; si no está disponible, queda pendiente y no se declara conseguido |
| Trazabilidad de entregables | Cada cifra del informe y las tres figuras se rastrean a agregados de la misma ejecución; las salidas contienen solo agregados |
| Alcance completo o reducido | Revisión independiente sin hallazgos mayores abiertos para lo mostrado; funciones retiradas y límites visibles |

El agente principal implementa e integra con Camilo. Un investigador puede
resolver una cuestión bibliográfica independiente; un revisor recibe artefacto,
criterios y evidencia en contexto separado y devuelve hallazgos de solo lectura.
No hay autores paralelos editando los mismos archivos ni aprobación científica
automática por consenso entre agentes. Máximo dos encargos independientes.
La verificación de software se concentra en los criterios anteriores, sin
confundirla con la revisión científica documental ya realizada.

Si al cierre del bloque 2 no funciona la SVD, retirar los diagnósticos matriciales
del MVP; conservar flujo, grupos y edades con una limitación expresa. Si el bloque 3
falla reproducción, corregir dentro del bloque y entregar los agregados
verificados y registrar la aceptación pendiente.

## Evidencia de implementación — 2026-11-29

El [README](../README.md#ejecutar-el-mvp-descriptivo) documenta la ejecución.
Los archivos generados quedan en `data/derived/seminar_mvp/`. El SHA-256 del
derivado bilateral de referencia es
`c869abd3204cb9945b8cdcfc867e9b932fbea326d45ca7e4d62ec293d01692ac`.

| Configuración | n | a0, a1 (años) | Rango de la matriz |
|---|---:|---:|---:|
| 68 regiones válidas | 1.027 | 11,6 y 20,0 | 27/27 |
| Ventana inclusiva [9,51212; 28,26856] | 821 | 12,2 y 18,0 | 27/27 |
| Sensibilidad anatómica | 773 | 12,4 y 20,9 | 27/27 |

El derivado bilateral contiene 1.035 registros. En las completas, el grupo
ASD femenino tiene 11 observaciones agrupadas en el bin de a0 y dos en el
de a1. Los recuentos son cero en 13 de 20 y 19 de 20 sitios respectivamente
(`endpoint_support.csv`). En las tres matrices Θ es estimable con las
tolerancias verificadas. La sensibilidad anatómica conserva un sitio con una
sola persona. La ventana y el filtro producen contrastes con edades y
poblaciones diferentes. La precisión empírica permanece sin evaluar.

| Criterio | Verificación |
|---|---|
| Procedencia | `verify_audit.py` verificó hashes de 2.077 fuentes. El perfilado desde fuentes locales en un clon limpio reconstruyó el derivado byte a byte. |
| Denominadores | Los agregados reconciliaron flujo, grupos, sitios y bins. Las 240 celdas sitio × grupo de las tres poblaciones históricas coincidieron. |
| Álgebra | Seis pruebas automatizadas cubren rango, estimabilidad, cambio de referencia y escala, faltantes, bins y la CLI. La revisión independiente recalculó Θ como vector de contraste y el factor Σh² con una parametrización alternativa. |
| Lectura y trazabilidad | La revisión técnica verificó el alcance descriptivo. El informe señala el sitio con una sola persona y las huellas de `summary.json` vinculan las salidas. La revisión visual en Chromium a 390 y 1.280 px verificó legibilidad, contraste y distinción de ceros después de las correcciones. |
| Reproducción | El clon limpio reprodujo el derivado y las 15 salidas finales byte a byte. El revisor independiente reprodujo los agregados. La ejecución por otro integrante del equipo sigue pendiente de aceptación humana. |

Commits de implementación y verificación: `8461689`, `ff058a1`, `d10e63f`,
`789a5a3`, `3eaeb45`, `6b72a65` y `afddefd`.

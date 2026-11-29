# MVP: qué comparaciones corticales permite el diseño ABIDE I

Fecha: **2026-11-28**. Alcance documental y plan aprobados por Camilo. Este
archivo especifica trabajo por desarrollar; no afirma que el MVP esté construido.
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
tablas agregadas, tres figuras y un informe breve. Después de verificarlo se
preparan seis diapositivas en la plantilla Canva del equipo y un apéndice para
preguntas. Las figuras no requieren una aplicación web ni una interfaz nueva.

## Capacidad y calendario

Una persona dispone de **4 × 6 = 24 horas**, incluida supervisión de agentes,
integración, controles y ensayo. Las otras dos preparan la exposición; no se
supone que aporten desarrollo adicional para cumplir el presupuesto. Su tiempo
individual de preparación no está cuantificado dentro de esas 24 horas.

Asunción de calendario, pendiente de confirmar: jueves **2026-12-03** para la
presentación; jornadas domingo 2026-11-29 a miércoles 2026-12-02. Si cambia la
fecha, se conservan el orden y las 24 horas. El trabajo del día 4 requiere el MVP
verificado al cierre del día 3; no se completan diapositivas con resultados
pendientes ni se añade análisis científico durante el ensayo.

| Jornada | Trabajo de la persona responsable: 6 horas exactas | Salida y parada |
|---|---|---|
| Día 1 | 1 h congelar alcance/definiciones; 1 h revisar datos y procedencia; 3 h implementar agregados y contrato de salidas; 1 h reconciliar conteos | Tablas reproducibles, vacíos e integridad explícitos; si falla procedencia, reparar antes de avanzar |
| Día 2 | 2 h representar edades y grupos; 2 h diagnósticos de matriz/contraste; 1 h comparar configuraciones descriptivas; 1 h verificar álgebra y exclusiones | Informe de soporte y estimabilidad, sin modelos corticales; si falla el diagnóstico, aislarlo y reducir al núcleo descriptivo |
| Día 3 | 2 h generar informe y figuras finales; 1 h revisión independiente; 2 h reparar hallazgos; 1 h reproducción limpia y congelación | MVP aceptado o reducción explícita a tablas/figuras de soporte; ningún diagnóstico sin verificar entra en la exposición |
| Día 4 | 2 h llevar hallazgos a Canva; 1 h elaborar guion y apéndice; 2 h ensayo con tres integrantes; 1 h correcciones, exportación y respaldo | Presentación basada en salidas congeladas; ensayo ≤10 min y 2 min de preguntas |

Cada bloque incluye coordinar sus agentes. El trabajo paralelo de revisión no
reduce automáticamente las horas humanas. No hay gasto de cómputo autorizado
para este MVP; se usan equipo y datos locales. Si una tarea rebasa el bloque,
se aplica la reducción declarada; no se consume el día 4 con nuevas funciones.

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
  edades por grupo con vacíos locales visibles. Exportar PNG y SVG para Canva.
- Informe HTML autocontenido con fuentes, configuración, versiones, fecha y
  límites; figuras y tablas rastreables a cada población.
- Resumen legible por máquina con conteos, comprobaciones y estado de cada
  diagnóstico. Publicar solo agregados revisados; nunca filas individuales.

Implementación prevista: scripts/build_seminar_mvp.py; un comando desde la
raíz; ruta de entrada y carpeta de salida explícitas. Verificar dependencias
disponibles antes de decidir el entorno y fijar versiones de las utilizadas.
Preferir biblioteca estándar para agregados; NumPy/Matplotlib para SVD y figuras
en el incremento descriptivo, sin paquetes de armonización ni servicios.
La falta de esos paquetes reduce el MVP al núcleo descriptivo antes de retrasar
el ensayo. Este plan documental no instala dependencias.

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

| Criterio | Evidencia necesaria al día 3 |
|---|---|
| Procedencia y denominadores | Entrada/versiones identificadas; sumas por grupo/sitio/bin reproducen población; faltantes y filtros explícitos |
| Estimabilidad correcta, si se incluye | Caso con rango completo; caso deficiente con contraste estimable; caso con contraste no estimable; invariancia ante referencia de sitio y reescalado coherente |
| Lectura científica | Informe distingue álgebra, extrapolación y precisión desconocida; no usa “calibrado”, “biología preservada” o “potencia suficiente” como resultados |
| Reproducción | Un integrante distinto ejecuta el comando siguiendo README y obtiene los mismos agregados; si no está disponible, queda pendiente y no se declara conseguido |
| Evidencia de presentación | Las tres figuras y cada cifra del guion se rastrean a una salida congelada; ninguna fila individual aparece en Canva |
| Alcance completo o reducido | Revisión independiente sin hallazgos mayores abiertos para lo mostrado; funciones retiradas y límites visibles |

El agente principal implementa e integra con Camilo. Un investigador puede
resolver una cuestión bibliográfica independiente; un revisor recibe artefacto,
criterios y evidencia en contexto separado y devuelve hallazgos de solo lectura.
No hay autores paralelos editando los mismos archivos ni aprobación científica
automática por consenso entre agentes. Máximo dos encargos independientes.
La verificación de software se concentra en los criterios anteriores, sin
confundirla con la revisión científica documental ya realizada.

Si al cierre del día 2 no funciona la SVD, retirar los diagnósticos matriciales
del MVP; conservar flujo, grupos y edades con una limitación expresa. Si el día 3
falla reproducción, corregir dentro del bloque y mostrar solo agregados
verificados; no declarar que la automatización quedó aceptada. Un resultado
descriptivo negativo o soporte insuficiente sigue siendo presentable.

## Presentación, después del MVP

Guion provisional; los hallazgos concretos se escriben tras congelar las salidas.
Sin límite formal de diapositivas: seis son una decisión de claridad para diez
minutos, no un requisito del semillero. Plantilla Canva pendiente de recibir.

| Diapositiva | Tiempo | Mensaje y evidencia |
|---|---|---|
| 1. Pregunta neurocientífica | 0:45 | Comparar autismo/control según sexo y edad requiere saber quién aporta información; edad transversal no es desarrollo |
| 2. Problema multicéntrico y antecedente GNA | 1:15 | Sitio y composición se entremezclan; citar trabajo de armonización de Ochoa-Gomez sin atribuirle aval |
| 3. Qué comparamos | 1:30 | Explicar diferencia de diferencias entre dos edades con grupos y supuestos; fórmula en apéndice |
| 4. Qué mostró el MVP | 2:30 | Flujo, mapa de grupos y edades; conclusiones exactas según salidas verificadas |
| 5. Qué falta para confiar en intervalos | 2:00 | Estimabilidad y soporte no acreditan calibración; presentar comparador conjunto y simulación futura como plan |
| 6. Continuación concreta | 2:00 | Límites, próximo experimento acotado y solicitud de orientación/reunión con GNA |

Apéndice de preguntas: por qué ABIDE; por qué solo 62 mujeres autistas completas;
por qué no basta con más participantes totales; por qué no inferimos desarrollo;
qué significan QA y QC cortical; qué ya hizo la literatura; cómo comprobaríamos
calibración y cuándo recomendaríamos detener el análisis.

Cierre propuesto: “Tenemos una auditoría reproducible de este diseño y una
pregunta delimitada. Nos gustaría su crítica sobre la siguiente evaluación y,
si la ve pertinente, una reunión para explorar continuidad con la línea de
neuroimagen”. Usar la primera frase solo cuando se cumpla la aceptación del MVP.

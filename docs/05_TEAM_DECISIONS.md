# Acuerdos del equipo y decisiones pendientes

Registro inicial: 2026-10-17; actualización vigente: **2026-11-29**.
Las decisiones comunicadas por Camilo se distinguen de
la aprobación conjunta del protocolo por las tres personas. Consumidores:
investigadores y sus agentes; permite saber qué ejecutar y dónde detenerse.

Nombre de trabajo: **Calibración de contrastes corticales**. Se usa este nombre
o «esta propuesta» en los documentos, evitando las etiquetas internas anteriores.
Repositorio público en GitHub: [cortical-contrast-calibration](https://github.com/camiloandcu/cortical-contrast-calibration).
El [índice](00_INDEX.md#modo-de-entrega) registra el modo Showcase y el alcance
de la autorización de publicación. La carpeta local conserva su ruta actual.

## Acuerdo para el semillero — 2026-11-28

Camilo aprobó explícitamente: “Apruebo ese alcance documental y el plan de MVP”.
El alcance presentado comprende revisión científica adversarial, actualización
de bibliografía/registros y [MVP descriptivo de 24 horas](08_SEMINAR_MVP.md),
con protocolo completo como continuación, sin crear un cambio de OpenSpec.
La [revisión actual](review/05_ADVERSARIAL_REVIEW.md) identifica las correcciones
y sus límites; el dictamen de octubre se conserva como antecedente histórico.

| Tema | Decisión comunicada | Alcance y pendiente |
|---|---|---|
| Presentación | Semilleristas y profesores; 10 minutos + 2 de preguntas; rigor y aplicabilidad | Sin límite formal de diapositivas; usar seis más apéndice como propuesta de claridad |
| Capacidad | Una persona, 4 días × 6 horas, con agentes; los tres preparan exposición | 24 horas del ejecutor incluyen revisión y ensayo, sin suponer programación adicional de los demás |
| Interlocutor | John Fredy Ochoa Gómez; GNA, línea de neuroimagen | Se busca orientación y reunión de continuidad; ningún contacto, aval ni acceso interno acordado |
| Secuencia | Primero desarrollar y verificar MVP; después presentar | Cierre técnico día 3; día 4 Canva y ensayo, sin resultados inventados |
| Entrega actual | Revisión documental y plan de MVP aprobados | No equivale a implementación terminada, reproducción o nueva aprobación estadística de parámetros |
| Calendario | Presentación el jueves | Fecha exacta supuesta 2026-12-03; jornadas 2026-11-29 a 2026-12-02, pendiente de confirmar |
| Plantilla | Existe formato en Canva que el equipo puede compartir | No recibido; no se accedió a Canva ni se creó una presentación externa |

Camilo también comunicó que “sí existe aprobación para lo que necesites” al
preguntar por autorización del equipo. Se registra esa declaración sin inventar
revisiones o votos de otras personas. La autorización concreta utilizada en esta
entrega es documental y de planificación descriptiva. La configuración final de
G1, sus parámetros y la autorización específica del piloto inferencial deben
quedar vinculadas a una revisión identificable antes de ejecutar ese protocolo;
no se presume que los valores revisados aquí ya fueron aceptados conjuntamente.

El plan del semillero es una entrega previa; no sustituye el objetivo Θ ni
comprime el plan completo de tres meses. Su implementación descriptiva es la
siguiente acción dentro del alcance acordado; cualquier ampliación inferencial
conserva sus puertas. Estado y evidencia de implementación se registrarán en
el plan del MVP, sin crear un cambio OpenSpec para esta entrega documental.

## Alcance vigente del MVP — 2026-11-29

Camilo autorizó implementar la auditoría técnica según el plan, con commits
pequeños, y dio permiso explícito para commit y push en `main`. Retiró de
esta entrega las diapositivas, Canva y el ensayo. El tope técnico es de 18
horas. Un eventual segundo MVP requiere definir su alcance. La
[especificación técnica](08_SEMINAR_MVP.md) contiene la evidencia de aceptación.

## Segundo MVP descriptivo — 2026-11-29

Camilo autorizó iniciar el [MVP de robustez por edad y sitio](09_DESIGN_ROBUSTNESS_MVP.md)
en la continuación de la auditoría de ABIDE I. La retirada de sitios mantiene
fijas las edades dentro de cada configuración. Las ventanas y los criterios
operativos se fijaron antes de generar resultados. El equipo conserva la
decisión sobre una futura comparación y el alcance inferencial sigue sujeto a G1.

## Decisión técnica de G1 tras el MVP 3

Camilo aprobó cerrar el MVP 3 y encargar la decisión técnica de G1. La
decisión es **avanzar a revisión conjunta del protocolo y mantener cerrada
la autorización de ejecución**. Se apoya en la
[auditoría de bases y retiradas](10_AGE_BASIS_MVP.md#resultados-para-la-decisión-técnica-de-g1).
Se conserva el requisito de revisión explícita por los tres integrantes.

| Componente | Decisión técnica para revisión |
|---|---|
| Núcleo simulado | Mantener Θ con 11,6 y 20,0 años en la cohorte completa como diseño observado de escasez. Usar pesos totales de sitio en cada diseño. Conservar el control balanceado artificial del protocolo. |
| Forma de la edad | Usar base lineal en el núcleo y la base cuadrática jerárquica como sensibilidad ante mala especificación. El MVP verifica propiedades de la matriz; la cobertura de ambas bases queda para la evaluación. |
| Contraste corto | Conservar 13,5 y 17,3 años como sensibilidad metodológica para el bloque D, sujeta al presupuesto de escenarios. Priorizar la cohorte completa y usar P20–P80 como sensibilidad de población, con las mismas edades en ambos diseños. Con la misma cohorte y la base lineal, el contraste solo reescala el amplio. Fijar objetivo, pesos y verdad de cada diseño antes de ejecutar. [Evaluación adversarial](review/05_ADVERSARIAL_REVIEW.md#utilidad-científica-del-contraste-de-135-a-173-años). |
| Rama empírica | Mantenerla descriptiva con la evidencia actual. El contraste corto carece de justificación como objetivo neurobiológico primario y queda por debajo del mínimo operativo del MVP 2. Para el amplio, una retirada vacía una celda agrupada. Considerar una ilustración transversal secundaria solo si se verifican elegibilidad, calidad de superficies e idoneidad de los intervalos. |
| Comparadores y regiones | Mantener E1, H0 y H1 con 68 regiones en armonización EB. Evaluar primero los tres contrastes regionales preespecificados en §8. Acordar especificación y criterios de verificación en G1. Inspeccionar las matrices protegidas y verificar la implementación en SD3, antes del piloto. |
| Piloto y evaluación | Conservar R=30 por cada una de las cuatro primeras celdas observadas de A para verificar estabilidad y coste local. Mantener el presupuesto actual de USD 0. Confirmar B técnico, tope de cómputo, grilla reservada y tolerancias antes de autorizar ejecución y congelar R/B de evaluación después del piloto. |

Para cerrar G1, registrar la revisión de los tres integrantes contra una misma
revisión del plan. Queda por acordar la regla de elegibilidad, la inclusión
del contraste corto en la matriz de escenarios del bloque D, sus pesos y
verdades de referencia, las condiciones reservadas, los criterios de
verificación e inferencia y el presupuesto
efectivo. G3 verifica la elegibilidad con la regla acordada en G1. La
autorización del MVP 3 permite la auditoría de
covariables. Ajustes sobre grosor, instalación de implementaciones de
investigación, calibración del generador y simulaciones siguen sujetos a G1
y al plan de ejecución aprobado.

## Preparación de G1 tras el MVP 3

Camilo autorizó continuar el trabajo descriptivo y preparar el protocolo
para revisión, con publicación de cambios verificados en `main`. El estado
de partida local y remoto se verificó en `0d2d85a`. La
[ficha de G1](06_SCIENTIFIC_DEVELOPMENT_PLAN.md#ficha-de-g1-para-revisión-conjunta)
ordena los MVP restantes, identifica las condiciones del piloto y la reserva,
y documenta los parámetros propuestos y las decisiones que faltan.
El borrador para revisión está en `2bf5b6c`.

**Evidencia local.** Se reprodujeron los 28 archivos de los tres MVP byte a byte
con los comandos del [README](../README.md#ejecutar-el-mvp-descriptivo) y una
carpeta de salida nueva. Pasaron 15 pruebas y el verificador de datos confirmó
las 2.077 huellas del manifiesto. En `summary.json` del MVP 3, las entradas
de `comparisons` sin `removed_site` permiten recalcular los mínimos de
`linear.support`, `linear.diagnostics[0].condition` y `linear.peak_share`.
Las 60 entradas con retirada reproducen los vacíos y la estabilidad de ambas
bases. También se comprobó que la razón de los factores de varianza lineales
corto/amplio en la cohorte completa coincide con `(3,8/8,4)²`. La
reproducción por otro integrante sigue pendiente.

La revisión crítica independiente verificó los diagnósticos agregados y la
verdad del contraste corto. El borrador incorpora sus observaciones sobre
mantener las perturbaciones técnicas en la comparación pareada de D, explicar
el alcance de los cambios propuestos y precisar el criterio de cobertura y el
coste de escenarios fuera del piloto.

**Pendiente al preparar el borrador.** Las tres personas debían aprobar explícitamente G1
y el mismo plan, con el alcance del piloto. Queda por acordar la elegibilidad,
los contrastes/verdades de cada diseño, las celdas reservadas y sus semillas,
la especificación de comparadores e inferencia, las tolerancias y el presupuesto
efectivo. La [ficha](06_SCIENTIFIC_DEVELOPMENT_PLAN.md#decisiones-que-deben-constar-en-la-aprobación)
indica qué evidencia o parámetro debe revisar el equipo para cada decisión.
El [registro conjunto](#registro-de-revisión-conjunta) recoge la aprobación
comunicada después de preparar el borrador y el estado de la configuración.

## Registro histórico de acuerdos y preparación

## Acuerdos comunicados por Camilo

| Tema | Acuerdo | Consecuencia observable |
|---|---|---|
| Repositorio | Público; operar GitHub mediante `gh` | Acceso de lectura sin cuenta; escritura requiere colaboradores o fork/PR |
| Datos | Código, documentos, manifiesto y agregados; reconstrucción local de datos individuales | Un clon limpio no contiene fenotipos, medidas individuales ni copias de artículos |
| Objetivo | Mantener Θ y estandarización de la propuesta revisada en simulación | No simplificar la pregunta según significancia |
| Alcance | ABIDE I; sin ABIDE II ni reprocesamiento en el núcleo | No añadir dependencias de datos externos |
| Elegibilidad | Auditar configuraciones propuestas mediante covariables antes de fijar regla | No elegir umbrales mirando grosores, efectos o rendimiento simulado |
| Comparadores | Mantener E1 GLS, H0/H1 ComBat e incertidumbre de todo el procedimiento | Misma población, modelo final y 68 regiones EB |
| Regiones y tolerancias | Conservar las tres regiones y criterios propuestos como base de aprobación estadística conjunta | No sustituir la revisión estadística por este registro |
| Empírico | Sensibilidad secundaria condicionada a soporte; sin afirmaciones anatómicas confirmatorias | Θ, C̄ o solo auditoría según elegibilidad |
| Organización | Las tres personas revisan las decisiones científicas conjuntamente | No hay responsables exclusivos por disciplina; asignar solo ejecutor temporal por tarea |
| Plazo y recursos | Tres meses; Colab gratuito disponible para cada integrante, sin presupuesto de compra autorizado | Medir capacidad efectiva; no asumir cuotas diarias garantizadas |
| Autorización actual | Preparar/publicar el paquete y planificar; auditoría descriptiva ya autorizada | No instalar ni ejecutar modelos/simulaciones de investigación todavía |

## Asuntos por resolver conjuntamente

| Decisión | Propuesta y beneficio | Criterio para cerrarla |
|---|---|---|
| G1: plan y configuración | El equipo aprobó el plan y el alcance. Falta fijar en una revisión los parámetros que el borrador dejó abiertos. | [Registro conjunto](#registro-de-revisión-conjunta) y [configuración candidata](06_SCIENTIFIC_DEVELOPMENT_PLAN.md#configuración-candidata-para-cerrar-g1) |
| Regla de elegibilidad | Comparar grilla de §4 sin resultados; elegir después una principal | Tabla de soporte, población, edades, pesos y límites congelados |
| Software y versiones | Prueba acotada de una implementación inspeccionable para ambos ComBat | Matrices protegidas verificadas, versión/commit y entorno registrados |
| Generación y evaluación reservada | Congelar las 16 celdas, parámetros adversarios y separación desarrollo/evaluación | Configuración revisada antes de generar resultados |
| Inferencia y precisión | Revisar tres regiones, cobertura 93–97 %, sesgo/σ 0,05, B/R y criterio de fallos | Aprobación estadística conjunta; B/R finales sujetos a estabilidad y coste |
| Presupuesto efectivo | Medir sesiones útiles y coste por lote antes de comprometer evaluación completa | Proyección de coste con margen y decisión de continuar/reducir/parar |
| Calendario | Usar 12 semanas operativas dentro de tres meses | Fijar fecha inicial/final al aprobar ejecución; no reiniciar plazo por interrupciones |
| Licencia del trabajo propio | Decidir código/documentos entre autores; una licencia permite reutilización explícita | Acuerdo de titulares; no aplicar esa licencia a datos o fuentes de terceros |
| Acceso de escritura | Invitar a los otros dos investigadores cuando indiquen sus usuarios GitHub | Usuarios confirmados y permisos acordados; mientras tanto pueden leer/clonar/forkear |

## Registro de revisión conjunta

**2026-11-29.** Camilo comunicó que Eilen, Camilo y Natalia aprueban G1,
el plan de ejecución de `2bf5b6c`, todo el piloto y las etapas posteriores
previstas en ese plan. El acuerdo se registra como comunicación conjunta de
Camilo. Se mantienen las condiciones de avance del plan: controles de SD3
antes del piloto y congelación de R/B con evidencia de coste y precisión en
SD5 antes de abrir la evaluación. Los valores que `2bf5b6c` dejó abiertos
requieren constancia en la configuración ejecutable.

La configuración candidata está en `5a349d4`. Incorpora la revisión
independiente de la regla de soporte, los estados de fallo de E1, la
generación bootstrap, las semillas y el presupuesto acumulado del piloto.
Pasaron los verificadores del repositorio y los datos y las 15 pruebas
descriptivas. El 2026-11-29 Camilo confirmó que el equipo adopta `5a349d4`
y autorizó iniciar SD3. **G1 cerrado** con `2bf5b6c` y `5a349d4`. Se mantienen
los controles G3–G5 previos al piloto y la decisión de evaluación en SD5.

| Integrante | Revisión del plan científico | Aprobación del piloto |
|---|---|---|
| Eilen | Aprobado según la comunicación conjunta | Aprobado con las condiciones del plan |
| Camilo | Aprobado en la comunicación conjunta | Aprobado con las condiciones del plan |
| Natalia | Aprobado según la comunicación conjunta | Aprobado con las condiciones del plan |

### Controles de SD3

Los [controles G3–G5](06_SCIENTIFIC_DEVELOPMENT_PLAN.md#evidencia-de-los-controles-de-sd3)
pasaron con el derivado local. G3 aplica la regla aprobada de lotes unitarios
en D y registra 533 filas, 19 sitios y pesos `n_j/533`. D conserva las
realizaciones de las filas comunes con A. Los tres comparadores usan las
mismas filas dentro de cada diseño. G4 y G5 cuentan con revisión técnica
independiente. El piloto usó el código de `34aa517` con los controles de la misma entrada,
implementación y versiones.

### Resultado de SD4 y acuerdo pendiente en SD5

El piloto autorizado se completó el 2026-11-29 sin fallos de ajuste ni
interrupciones. La [evidencia técnica](06_SCIENTIFIC_DEVELOPMENT_PLAN.md#evidencia-del-piloto-y-decisión-de-sd5)
deja los recuentos por prefijo, la estabilidad de límites y anchuras y la
proyección condicional de coste. El equipo debe acordar cómo resolver la
inestabilidad observada de B, cuántas horas CPU están disponibles, el R/B
final y el alcance que cabe con precisión suficiente. La evaluación y los
escenarios reservados quedan sujetos a ese acuerdo, conforme al plan.

## Preparación del repositorio

Plan de preparación aprobado por Camilo el 2026-10-17. Implementado en la rama
`setup/public-repository`: exclusiones, instrucciones portables, guía de
colaboración y plan científico propuesto. Los scripts de presentación ya no
estaban presentes al iniciar esta implementación; se eliminaron sus referencias
documentales restantes. No hay resultados de investigación nuevos.

Verificación local: perfil y conteos descriptivos regenerados sin cambios en
los agregados; 2.077 fuentes con tamaños/hashes coincidentes; 86 enlaces locales
válidos; 30 archivos públicos revisados, sin datos individuales, copias de
fuentes ni credenciales detectadas por las comprobaciones. La comprobación
automática de patrones no sustituye revisión del contenido publicado.

Commit inicial local: `453596c` en `setup/public-repository`. Clon limpio
verificado sin datos locales ni dependencias externas; controles negativos
rechazan enlace roto y derivado excluido añadido al índice.

Publicación **autorizada explícitamente por Camilo** mediante «Apruebo la
publicación». El guard personal `publishing` volvió a bloquear antes de ejecutar
`gh repo create ... --public ... --push`, solicitando confirmación pese a la
autorización recibida. No se creó el remoto ni se subió contenido. Acción preparada: crear
`camiloandcu/cortical-contrast-calibration` público y subir únicamente `setup/public-repository`.
Reversión posible: hacerlo privado o eliminarlo, sin retirar copias ajenas.
No reintentar bajo otra forma para eludir el guard. El remoto se publicó posteriormente. La autorización vigente para trabajar
en `main` está en el índice.

## Flujo de propuestas OpenSpec

2026-10-23: Camilo aprobó preparar el repositorio para Codex y Antigravity.
Después precisó usar OpenSpec global y documentar instalación inicial en Windows
y Linux; reutilizar una instalación existente. Esto autoriza el setup de agentes,
no G1 ni ejecución científica. Rama: `setup/openspec-agents`.

Implementado: contexto y reglas por artefacto, habilidades/workflows versionados,
regla de Antigravity, guía portable y allowlist estricta de archivos de agentes
en la verificación. Una petición de iniciar SD1–SD8 genera una propuesta para
revisión; no ejecuta el item. No hay dependencia npm local ni work item científico
iniciado. Las integraciones fueron generadas con 1.14.3 y el flujo CLI comprobado
con OpenSpec global 1.6.0, sin reinstalarlo.

Evidencia: prueba temporal de los cuatro artefactos, carga de reglas del proyecto
y validación estricta correctas. La verificación del repositorio y del clon limpio
se registra en la PR. No se probó la interfaz de los editores ni una instalación
Windows; la detección de habilidades requiere abrir/reiniciar el workspace.
El setup quedó integrado en `main`. Las aprobaciones científicas pendientes
constan arriba.

Entrega del setup: commit `faf2b18`, rama subida y
[PR #1 integrada](https://github.com/camiloandcu/cortical-contrast-calibration/pull/1).
Repositorio y clon limpio: 48 archivos, 90 enlaces locales, cero errores;
CLI global reconoce contexto y cambios sin dependencias npm locales. Allowlist
verificada con rutas permitidas y casos negativos.

# Calibración de contrastes corticales

Investigación metodológica sobre **cuándo puede estimarse una interacción
edad × sexo × diagnóstico y cuándo sus intervalos están calibrados después
de armonizar grosor cortical multicéntrico**. Usa simulaciones de verdad
conocida calibradas al diseño observado de ABIDE I y una sensibilidad empírica
limitada; no propone un biomarcador ni identifica biología verdadera.

**Estado:** datos auditados y protocolo documentado. Desarrollo científico,
modelos y simulaciones pendientes de aprobación conjunta. Plazo previsto:
tres meses; recursos disponibles: Colab gratuito de los tres integrantes,
sin horas garantizadas ni presupuesto de cómputo de pago.

## Empezar a colaborar

1. Leer el [índice de evidencia](docs/00_INDEX.md) y la
   [propuesta científica](docs/03_REFINED_PROPOSAL.md).
2. Revisar [acuerdos y decisiones pendientes](docs/05_TEAM_DECISIONS.md) y el
   [plan operativo científico](docs/06_SCIENTIFIC_DEVELOPMENT_PLAN.md).
3. Seguir la [guía de colaboración](docs/07_COLLABORATION_GUIDE.md).
   Los agentes deben leer primero [AGENTS.md](AGENTS.md); no necesitan
   las habilidades privadas ni la configuración personal de otro integrante.

Quienes tienen acceso de escritura pueden trabajar en `main` con cambios
pequeños y verificados. Desde un fork se puede contribuir mediante PR.
Las tres personas siguen revisando las decisiones científicas en conjunto.

## Paso 0 opcional: preparar OpenSpec para Codex o Antigravity

Si ya tienes OpenSpec, comprueba `openspec --version` y continúa con el clon.
No hace falta reinstalarlo. Las auditorías Python no requieren OpenSpec ni Node.js.
Si vas a usar OpenSpec por primera vez, prepara Node.js >=20.19.0 y el CLI global:

### Windows (PowerShell)

Instalar Node.js LTS con el [instalador oficial](https://nodejs.org/en/download)
o con Windows Package Manager:

```powershell
winget install OpenJS.NodeJS.LTS
```

Cerrar y abrir PowerShell para actualizar PATH. Luego:

```powershell
node --version
npm.cmd --version
npm.cmd install -g @fission-ai/openspec@1.6.0
openspec.cmd --version
```

Usar `.cmd` evita restricciones de scripts PowerShell. Reiniciar también el
editor para que el agente herede el PATH.

### Linux (Bash)

Instalar Node.js LTS con el [método oficial para su distribución](https://nodejs.org/en/download).
Preferir un gestor de versiones en el espacio del usuario para instalar paquetes
globales sin permisos de administrador. Abrir una terminal nueva:

```bash
node --version
npm --version
npm install -g @fission-ai/openspec@1.6.0
openspec --version
```

Si npm devuelve `EACCES`, seguir la [guía oficial de npm](https://docs.npmjs.com/resolving-eacces-permissions-errors-when-installing-packages-globally).

### Abrir el clon

Abrir la raíz del repositorio en Codex o Antigravity y reiniciar el agente/editor.
Las integraciones ya están versionadas: no ejecutar `npm install` ni
`openspec init` dentro del clon. Comprobar `openspec list --json`; en PowerShell
se puede usar `openspec.cmd`. Pedir al agente:

> Usa OpenSpec para preparar una propuesta del work item SD1.

El agente genera alcance, diseño, requisitos y tareas y se detiene antes de
implementar. Consultar la [guía de OpenSpec](openspec/README.md) para comandos,
validación y aprobación conjunta de decisiones científicas.

## Qué contiene

- `docs/`: protocolo, revisión científica, datos, decisiones y plan de trabajo.
- `literature/`: referencias primarias y conteos agregados de diseño.
- `scripts/`: descarga pública y auditoría descriptiva con biblioteca estándar.
- `data/download_manifest.csv`: procedencia, fecha, tamaño y SHA-256 de referencia.

Los fenotipos, medidas individuales, inventarios con ejemplos individuales,
logs y copias de artículos **se reconstruyen localmente y no se versionan**.
Consultar la [política de datos](data/README.md). Las cifras documentadas
proceden de la auditoría local de octubre de 2026; clonar no descarga datos.

## Verificar el repositorio sin descargar datos

Requiere Git y Python 3.10 o posterior; no hay dependencias externas para las
herramientas descriptivas. Desde la raíz:

```bash
python3 scripts/verify_repository.py
```

Comprueba archivos versionados, enlaces locales, sintaxis Python y separación
de datos locales. No valida integridad de fuentes ausentes ni resultados científicos.

## Reconstruir la auditoría de datos

Revisar primero los términos de los proveedores en la
[guía de descarga](docs/02_DOWNLOAD_GUIDE.md). Ejecutar un modo a la vez porque
comparten manifiesto. Para reproducir las 2.077 entradas históricas completas,
incluir también las copias de evidencia:

```bash
python3 scripts/download_datasets.py --mode metadata
python3 scripts/download_datasets.py --mode abide-freesurfer --workers 8
python3 scripts/download_datasets.py --mode literature-evidence
python3 scripts/profile_datasets.py
python3 literature/audit_design_coverage.py
python3 scripts/verify_audit.py
```

Se reutilizan archivos existentes. `literature-evidence` es opcional para explorar el
dataset, pero necesario para verificar el manifiesto completo de referencia.
Las fuentes originales ocupaban unos 58,62 MB; reservar espacio para derivados.
Los hashes locales no equivalen a firmas del proveedor y las fuentes remotas
pueden cambiar. Revisar errores y diferencias de manifiesto antes de continuar.

La auditoría de referencia encuentra 1.112 registros fenotípicos, 1.035 personas
con archivos bilaterales y 1.027 con 68 medidas completas positivas/finitas.
El filtro anatómico ilustrativo deja 773; no certifica superficies FreeSurfer.
Los conteos y el soporte son descriptivos, no resultados inferenciales.

## Ejecutar el MVP descriptivo

La [especificación del MVP](docs/08_SEMINAR_MVP.md) describe las poblaciones,
reglas de soporte y criterios de aceptación. Reconstruir primero el derivado
bilateral con los pasos anteriores. Para el MVP usar Python 3.12 o posterior
dentro de un entorno virtual. La ejecución de referencia se verificó con
Python 3.13.14. Desde la raíz del repositorio, con el entorno activado:

```bash
python -m pip install -r requirements-seminar-mvp.txt
python -m unittest discover -s tests -q
python scripts/build_seminar_mvp.py \
  --input data/derived/abide1_freesurfer_thickness.csv \
  --output data/derived/seminar_mvp
```

Abrir `data/derived/seminar_mvp/report.html` en el navegador. El directorio
también contiene siete CSV de datos agregados, tres figuras en PNG y SVG y
`summary.json` con la configuración, el SHA-256 de la entrada y las huellas
de las salidas. En `site_groups.csv` y `age_bins.csv`, los campos vacíos de
sitio, sexo, diagnóstico o bin de edad representan categorías faltantes. En
las tablas de soporte y concentración, un campo vacío también puede indicar
que la dimensión no aplica al alcance de la fila. Una fila con `n=0` representa
un recuento cero. Los estados y las exclusiones de la matriz se registran en
`summary.json`. El directorio `data/derived/` se conserva localmente.

Para una segunda ejecución, elegir otra ruta que todavía no exista, como
`data/derived/seminar_mvp_reproduction`. Comparar la huella de entrada, los
CSV, las configuraciones y los diagnósticos de ambos `summary.json`. El HTML
incluye la fecha UTC y las versiones. Las figuras pueden cambiar de bytes
según la plataforma de renderizado. La auditoría describe covariables y
estimabilidad bajo el modelo compartido. Los intervalos y la calibración
pertenecen al protocolo inferencial.

## Ejecutar el MVP de robustez

Con el mismo derivado y entorno del [MVP descriptivo](#ejecutar-el-mvp-descriptivo),
ejecutar desde la raíz del repositorio:

```bash
python scripts/build_design_robustness.py \
  --input data/derived/abide1_freesurfer_thickness.csv \
  --output data/derived/design_robustness
```

Abrir `data/derived/design_robustness/report.html`. Las tablas separan las
configuraciones de edad, la retirada de sitios con edades fijas y el soporte
agrupado por extremo y grupo. En `endpoint_support.csv`, `removed_site` vacío
identifica la configuración sin retiradas. `summary.json` conserva las
decisiones por criterio, los resultados por tolerancia y las huellas de los
archivos. Usar otra ruta de salida para repetir, como en el primer MVP.
Las reglas de decisión y la evidencia viven en el
[plan de robustez](docs/09_DESIGN_ROBUSTNESS_MVP.md).

## Ejecutar el MVP de forma de la edad

Con el mismo derivado y entorno del [MVP descriptivo](#ejecutar-el-mvp-descriptivo),
ejecutar desde la raíz del repositorio:

```bash
python scripts/build_age_basis_mvp.py \
  --input data/derived/abide1_freesurfer_thickness.csv \
  --output data/derived/age_basis_mvp
```

Abrir `data/derived/age_basis_mvp/report.html`. Las cuatro tablas conservan
pares de bases, diagnósticos, soporte y concentración agregados. El resumen
JSON registra resultados por tolerancia y huellas de salida. Usar una
carpeta nueva para repetir la ejecución. Las [reglas y resultados](docs/10_AGE_BASIS_MVP.md)
se vinculan con la decisión técnica de G1.

## Reutilización y atribución

Las referencias y condiciones de terceros se conservan en el índice y la guía
de descarga. No se concede aquí una licencia sobre ABIDE ni artículos ajenos.
La licencia del código y los documentos propios está pendiente de acuerdo
entre autores; publicar el repositorio no sustituye ese acuerdo.

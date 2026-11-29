# Colaboración entre investigadores y agentes

## Primera sesión

Instalar Git y Python 3.10 o posterior. Clonar el repositorio público con su URL
de GitHub y entrar en la carpeta. No hace falta cuenta para lectura; una cuenta
con permiso de escritura o un fork permite proponer cambios.

Desde la raíz ejecutar:

```bash
python3 scripts/verify_repository.py
```

Leer [AGENTS.md](../AGENTS.md), [acuerdos](05_TEAM_DECISIONS.md) y el
[plan científico](06_SCIENTIFIC_DEVELOPMENT_PLAN.md). Cada agente debe identificar
la tarea, su autorización y su criterio de aceptación antes de editar. No se
requieren archivos personales ni habilidades de la máquina de Camilo.

## Flujo por tarea

1. Ubicar el entregable en el [índice](00_INDEX.md) o el plan correspondiente.
   Para un alcance sustancial nuevo, acordar objetivo, límite y criterios de
   aceptación una vez. Asignar un ejecutor temporal cuando coincidan sesiones.
2. Actualizar `main` con `git pull --ff-only` en un árbol limpio. Trabajar con
   cambios pequeños y commits como `docs: clarify support policy`. Usar una
   rama si conviene aislar trabajo en paralelo, y una PR si facilita revisión.
3. Revisar el diff y qué archivos se publican. Ejecutar
   `python3 scripts/verify_repository.py`. Si cambian datos o scripts
   descriptivos, reconstruir y ejecutar `python3 scripts/verify_audit.py`.
4. Publicar el cambio verificado con `git push origin main` o integrar su PR.
   Si la rama remota avanzó, integrar los cambios sin forzar el push y repetir
   las comprobaciones afectadas.
5. Registrar el resultado, las comprobaciones y la próxima acción en el
   documento que ya lleva el entregable. OpenSpec se usa cuando se pide
   explícitamente o se acuerda para un cambio que lo amerite.

Las decisiones científicas se revisan entre los tres investigadores mediante
un diff, reunión o PR. Registrar el acuerdo y la revisión en
[decisiones](05_TEAM_DECISIONS.md). Antes de compartir la demostración, una
persona distinta de quien la ejecutó revisa los agregados, su interpretación
y la reproducción prevista en el plan. G1 y el plan de ejecución requieren
aprobación conjunta antes de implementar la investigación inferencial.

## Datos y Colab

Seguir la [guía de descarga](02_DOWNLOAD_GUIDE.md) para generar archivos locales.
Los enlaces a tablas excluidas se presentan como rutas de código, no enlaces
rotos. Los agregados existentes son referencia descriptiva, no umbrales validados.

Para usar Colab, cada persona abre su notebook en su cuenta y reconstruye el
entorno. Una sesión o carpeta de Drive no se comparte por clonar el repositorio.
No se ha creado un notebook ejecutor de investigación: será parte del desarrollo
aprobado. La estrategia de lotes y persistencia propuesta está en el plan.

Antes de añadir notebooks: limpiar salidas, comprobar credenciales/rutas y no
incluir tablas de participantes. Guardar resultados individuales/checkpoints
fuera de Git y revisar cualquier agregado antes de publicarlo.

## Revisión de aceptación de este paquete

- Clon limpio verificable sin datos ni dependencias científicas.
- Ningún archivo individual o fuente descargada versionado.
- Sin referencias a la presentación retirada ni enlaces locales rotos.
- Fuentes reconstruibles con manifiesto y comprobación de integridad local.
- Aprobaciones parciales, revisión conjunta y trabajo futuro diferenciados.

Licencia del trabajo propio, usuarios de los colaboradores, regla de
elegibilidad, software y autorización del piloto siguen en el registro de
decisiones. No bloquear la lectura pública por esas decisiones; tampoco
interpretar la lectura pública como permiso de ejecución científica.

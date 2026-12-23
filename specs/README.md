# Desarrollo guiado por especificaciones (SDD)

SDD significa definir qué debe lograr un cambio y cómo se aceptará antes de implementarlo. En este proyecto el flujo se mantiene en documentos Markdown, sin herramientas adicionales.

## Documentos de referencia

- [Principios del proyecto](principios.md): restricciones que debe respetar cualquier cambio.
- [Especificación de la base actual](000-base-actual/spec.md): contrato funcional del sitio observado.
- [Plan de la base](000-base-actual/plan.md): arquitectura y decisiones técnicas.
- [Tareas de adopción](000-base-actual/tasks.md): trabajo de incorporación de SDD.
- [Verificación y trazabilidad](000-base-actual/verificacion.md): requisitos, pruebas y evidencia disponible.
- [README del sitio](../README.md): uso y mantenimiento.

La base `000` es una documentación retrospectiva del sitio existente, no una afirmación de que se desarrolló originalmente con SDD. Las especificaciones posteriores se redactan antes de cambiar el código.

## Cambios registrados

| Cambio | Especificación | Estado | Evidencia |
|---|---|---|---|
| 001 · Temas claro y oscuro | [spec.md](001-tema-oscuro/spec.md) | Cerrada | [Verificación](001-tema-oscuro/verificacion.md) |

## Flujo para cada cambio

1. **Especificar:** crear `specs/NNN-nombre-del-cambio/`, con el siguiente número libre de tres dígitos. Copiar las cuatro [plantillas](plantillas/spec.md). En `spec.md`, describir problema, alcance, historias, requisitos y criterios observables. Resolver las preguntas que afecten al comportamiento antes de implementar.
2. **Acordar el alcance:** revisar la especificación con la persona responsable del proyecto y registrar nombre y fecha de conformidad. Una propuesta pendiente no representa un requisito aprobado.
3. **Planificar:** completar `plan.md` con archivos afectados, decisiones, alternativas relevantes, compatibilidad y comprobaciones. Revisar los principios.
4. **Desglosar:** completar `tasks.md` con tareas pequeñas vinculadas a requisitos y criterios. Incluir verificación y documentación.
5. **Implementar:** ejecutar las tareas respetando la especificación. Si aparece una necesidad que cambia el alcance, actualizar primero la especificación y registrar el acuerdo antes de continuar con ese cambio.
6. **Verificar:** registrar en `verificacion.md` las comprobaciones realizadas, fecha, entorno, resultados y rutas de evidencia. Distinguir pruebas automatizadas, revisión manual y pendientes.
7. **Cerrar:** completar los criterios de cierre y actualizar los documentos afectados. Si un nuevo cambio sustituye un requisito anterior, indicar en ambas especificaciones qué identificador lo sustituye; conservar el historial documental.

## Identificadores y estados

- Base: `RF-001` para requisitos funcionales y `RNF-001` para no funcionales; `CA-RF-001-01` para sus criterios.
- Cambios: incluir el número de carpeta, por ejemplo `RF-001-001`, `RNF-001-001` y `CA-RF-001-001-01` en el cambio `001`.
- Tareas: `T-001-01`, `T-001-02`, etc. La base usa `T-000-01`.
- Estados de especificación: **Borrador → Acordada → En implementación → Verificada → Cerrada**. La base retrospectiva tiene su propio estado: **Documentada, pendiente de validación del responsable**.
- Evidencia: **Guardada**, **Verificada en esta ejecución**, **Pendiente** o **No aplica (con motivo)**. No marcar un criterio como verificado solo porque existe código para él.

## Verificación del sitio

Desde la raíz del proyecto, con Python y Chrome instalados:

```text
python verificacion/verificar.py
python verificacion/pruebas_completas.py
```

Ejecutar primero la prueba general. Estos scripts actualizan resultados y capturas: revisar sus salidas y registrar qué ejecución corresponde a cada evidencia. Para un cambio únicamente documental, revisar enlaces, identificadores y coherencia; no es necesario regenerar las capturas del sitio.

## Definición de terminado

- Alcance acordado y preguntas que afectan a la implementación resueltas.
- Requisitos y criterios enlazados con tareas y comprobaciones.
- Implementación consistente con los principios.
- Criterios de aceptación cumplidos con evidencia identificable.
- Comprobaciones relevantes ejecutadas y fallos resueltos.
- Documentación, trazabilidad y estado actualizados.
- Limitaciones registradas; un criterio pendiente impide declarar el cambio completamente verificado.

## Ejemplo de uso

Para una mejora acordada del quiz, crear `001-mejora-quiz`, copiar las plantillas y escribir primero la experiencia esperada del estudiante. Después decidir qué cambiar en `js/app.js`, qué casos deben comprobarse y cuáles de las pruebas existentes sirven como regresión. El nombre es ilustrativo: no hay una mejora del quiz aprobada por este documento.

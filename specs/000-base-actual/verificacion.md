# 000 · Verificación y trazabilidad

## Procedencia de la evidencia

Fecha de revisión documental: **2026-10-01**. Se inspeccionaron código y resultados existentes. **No se ejecutaron las suites del navegador durante esta incorporación documental.** Los JSON no acreditan aquí fecha ni entorno de su ejecución original; el README describe Chrome local y emulación móvil.

- **G:** [prueba general](../../verificacion/verificar.py) y [resultados guardados](../../verificacion/resultados.json).
- **A:** [prueba ampliada](../../verificacion/pruebas_completas.py) y [resultados guardados](../../documentacion/pruebas-completas.json).
- **I:** inspección de `index.html`, `js/app.js`, CSS y README. Indica presencia de implementación, no aceptación mediante una ejecución nueva.
- **M:** revisión manual pendiente.

## Matriz

| Requisito y criterios | Comprobación disponible | Estado y brechas |
|---|---|---|
| RF-001 · CA-RF-001-01 a 03 | G: destinos internos, menú móvil y Escape. A: volver arriba. I: ocho destinos e indicador activo | Evidencia guardada parcial; comprobar manualmente indicador activo y umbral exacto. |
| RF-002 · CA-RF-002-01 | I: sección `ciberacoso` | Presencia inspeccionada; M: validar contenido educativo. |
| RF-003 · CA-RF-003-01 a 02 | I: seis tarjetas y prevención. G: desplegables | Evidencia guardada de interacción; M: revisar integridad y precisión del contenido. |
| RF-004 · CA-RF-004-01 a 02 | I: ruta de ayuda y recursos | Presencia inspeccionada; M: validar pasos y recomendaciones. |
| RF-005 · CA-RF-005-01 a 04 | G: puntuaciones 0, 4, 5, 7, 8 y 10, bloqueo y reinicio. A: opciones, pistas, repaso y resultados posibles | Evidencia guardada; M: confirmar contador/progreso y que no se avanza sin responder en el recorrido de aceptación. |
| RF-006 · CA-RF-006-01 a 03 | G: aciertos, errores y reinicio de `tf` y `risk`. A: opciones y resultados | Evidencia guardada; I: guarda que impide avanzar sin responder; M: verificar esa condición y conservación de estado al repasar ambas prácticas. |
| RF-007 · CA-RF-007-01 a 02 | G: contar y reiniciar ambas listas | Evidencia guardada parcial; M: marcar parcialmente ambas, reiniciar solo una y confirmar independencia y orientación al completar. |
| RF-008 · CA-RF-008-01 a 02 | G: CSS de impresión, detalles abiertos y restauración desde cerrado | Evidencia guardada parcial; M: abrir diálogo mediante botón y confirmar restauración tanto desde abierto como cerrado. No se probó impresora física. |
| RF-009 · CA-RF-009-01 a 02 | I: sección `proyecto` | M: validar autoría, datos y procedencia con el responsable. |
| RNF-001 · CA-RNF-001-01 | G: `file://`, imagen local y ausencia de HTTP/HTTPS. A: ausencia de peticiones externas | Evidencia guardada; revisar recursos nuevos en futuros cambios. |
| RNF-002 · CA-RNF-002-01 | I: estado en memoria y ausencia de APIs de persistencia. A: comprobación de cookies y campos | Cobertura parcial: la comprobación de A no demuestra por sí sola ausencia de almacenamiento. M: responder/marcar, recargar y comprobar reinicio; revisar cookies, almacenamiento y ausencia de analítica. |
| RNF-003 · CA-RNF-003-01 | I: estructura tecnológica. G: IDs únicos y enlaces válidos | Evidencia guardada e inspección; no hay proceso de compilación requerido. |
| RNF-004 · CA-RNF-004-01 a 02 | G: foco del menú, Escape y movimiento reducido. A: salto con teclado y `role=status`. I: semántica y texto alternativo | Cobertura parcial; M: recorrer todos los controles por teclado, revisar foco y explicación sin color. Lectores de pantalla pendientes; no se certifica accesibilidad integral. |
| RNF-005 · CA-RNF-005-01 | G: 320, 390, 768, 1024 y 1440 px. A: panel de ayuda móvil | Evidencia guardada en emulación; no equivale a pruebas en dispositivos físicos. |
| RNF-006 · CA-RNF-006-01 a 02 | I: contenido estático y `noscript`. G y A: errores de consola | Evidencia guardada de estabilidad; M: desactivar JavaScript, recargar y verificar lectura y aviso. |

## Procedimiento manual pendiente

1. Responsable: contrastar RF-002, RF-003, RF-004 y RF-009 con contenido y fuentes del proyecto.
2. Navegar por las ocho secciones y verificar indicador activo, foco y enlace superior.
3. Completar un intento de cada actividad; comprobar estado inicial, bloqueo, progreso, límites, repaso y reinicio. Intentar avanzar antes de responder.
4. Probar independencia de listas y restauración de impresión desde detalles abiertos y cerrados.
5. Recargar después de responder y marcar casillas; comprobar reinicio y revisar privacidad.
6. Recorrer controles solo con teclado y comprobar legibilidad del feedback sin depender del color.
7. Desactivar JavaScript y comprobar lectura, navegación disponible y aviso de actividades.
8. Para cada revisión, registrar fecha, navegador, resultado, evidencia y criterios afectados. No cerrar un criterio que falle o siga pendiente.

## Revalidación automatizada

Desde la raíz: `python verificacion/verificar.py`, seguido de `python verificacion/pruebas_completas.py`. Revisar todos los campos `correcto`, además de la salida del proceso. Registrar fecha y entorno y distinguir resultados nuevos de los guardados; los scripts pueden reemplazar JSON y capturas existentes.

## Registro de esta incorporación

| Fecha | Revisión | Resultado |
|---|---|---|
| 2026-10-01 | Inspección del código y evidencia guardada | Base y matriz documentadas; brechas manuales identificadas. |
| 2026-10-01 | Comprobación documental puntual con Python desde la raíz | 11 documentos revisados (README y 10 archivos SDD), 25 enlaces locales válidos, 15 requisitos con criterios y trazabilidad, 29 criterios con identificadores únicos; cero errores documentales. |

La comprobación documental validó UTF-8, destinos de enlaces locales, unicidad de criterios, presencia de criterios para cada requisito y referencia de los 15 requisitos en la matriz. También confirmó que los resultados guardados contienen 23 comprobaciones generales aprobadas y un resumen ampliado de 191 aprobadas y cero fallidas. Esta lectura de resultados no constituye una nueva ejecución del sitio. La revisión de coherencia distinguió las comprobaciones parciales y las validaciones manuales pendientes.

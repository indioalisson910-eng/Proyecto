# 001 · Verificación de temas

**Estado: verificada y cerrada el 2026-10-01.** Entorno: Windows, Python estándar y Chrome/154.0.8037.92, `file://` y red desactivada. Archivos probados: implementación de `001-tema-oscuro` en HTML, JS y CSS, con ajuste final del encabezado a 320 px. La fecha exacta de ejecución figura en el JSON de temas.

| Criterio | Tarea | Comprobación prevista | Resultado |
|---|---|---|---|
| CA-RF-001-001-01 | T-001-03 | Inicial, activar/desactivar y recarga | Aprobado en esta ejecución |
| CA-RF-001-001-02 | T-001-03 | Ratón, Enter, Espacio, foco y nombre | Aprobado en esta ejecución |
| CA-RF-001-002-01 | T-001-03 | Estado de actividades, listas, detalles y navegación | Aprobado en esta ejecución |
| CA-RNF-001-001-01 | T-001-04 | Contraste calculado y revisión visual de portada, móvil y quiz | Aprobado en esta ejecución |
| CA-RNF-001-001-02 | T-001-04 | Ambos temas en cinco anchos, geometría de controles | Aprobado en esta ejecución |
| CA-RNF-001-002-01 | T-001-05 | Carga local sin red, almacenamiento y recarga | Aprobado en esta ejecución |
| CA-RNF-001-002-02 | T-001-04 | Impresión clara y retorno al tema elegido | Aprobado en esta ejecución |
| CA-RNF-001-002-03 | T-001-05 | Sin JS, movimiento reducido y consola | Aprobado en esta ejecución |

## Evidencia generada

- [Resultados generales](../../verificacion/resultados.json): regresión general en claro, 23/23 aprobadas.
- [Resultados de temas](../../verificacion/temas-resultados.json): 30/30 comprobaciones aprobadas, sin errores de consola ni solicitudes HTTP/HTTPS.
- [Portada de escritorio](../../verificacion/tema-oscuro-1440.png) y [portada móvil](../../verificacion/tema-oscuro-390.png).
- [Quiz oscuro con feedback](../../verificacion/tema-oscuro-actividades.png).

## Ejecución y resultados

```text
python verificacion/verificar.py
python verificacion/temas.py
```

La prueba de temas reutilizó los 156 casos de opciones, reinicios y resultados de `SUITE` de `pruebas_completas.py` en cada tema: **312 casos de actividades aprobados**. Estos se agrupan en dos comprobaciones del resumen de 30; no deben sumarse como si fueran comprobaciones independientes del mismo nivel.

Contraste mínimo calculado entre los pares de texto seleccionados: **4,52:1 en claro y 6,39:1 en oscuro**. Foco del selector respecto a su fondo: **6,16:1 y 12,26:1**, respectivamente. Se revisaron visualmente las capturas de portada, vista móvil y quiz con respuesta incorrecta, pista y opción correcta.

Se verificaron anchos 320, 390, 768, 1024 y 1440 px en ambos temas, incluidos tamaño mínimo de 44 px del selector y ausencia de solapamiento con la marca. Inspección del manejador del tema: no usa cookies, almacenamiento o llamadas de red y solo modifica apariencia y estado del selector.

## Fallos resueltos

- Encabezado a 320 px: inicialmente los controles pasaban a otra línea. Se ajustaron marca, espacios y menú; la geometría final pasa en ambos temas.
- Simulación de Enter: se completó el texto del evento nativo CDP; Enter y Espacio funcionan con el botón nativo.
- Capturas: se desactivó temporalmente el desplazamiento suave en la prueba para obtener el encuadre correcto. Se retiró ese ajuste antes de comprobar movimiento reducido.

## Límites y cierre

Ocho criterios aprobados y todas las tareas completadas; documentación actualizada. Las pruebas de impresión verifican estilos y conservación del tema al volver a pantalla, sin impresora física. Las vistas móviles son emuladas; no se comprobó en teléfonos físicos ni todos los navegadores o lectores de pantalla. El contraste se calcula para los selectores incluidos en la prueba, no constituye una auditoría completa de accesibilidad. Las validaciones pendientes de la base `000` siguen registradas en su matriz.

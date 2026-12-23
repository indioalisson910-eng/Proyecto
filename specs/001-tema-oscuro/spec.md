# 001 · Temas claro y oscuro

- **Fecha:** 2026-10-01.
- **Estado:** Cerrada.
- **Conformidad del alcance:** solicitud del usuario en esta conversación para incorporar tema oscuro y mantener el claro.
- **Decisión de implementación:** tema claro inicial; elección solo durante la sesión, de acuerdo con RNF-002 y los principios de privacidad. No se añade persistencia ni selección automática según el sistema.

## Objetivo y alcance

Como estudiante, quiero elegir un tema claro u oscuro para leer y practicar con una apariencia cómoda, sin perder mis respuestas. Se incorpora un botón en el encabezado y una paleta oscura para todo el sitio, incluidos estados de actividades, desplegables, listas y diagnóstico. La impresión conserva su presentación clara.

Se mantienen los requisitos de la [base](../000-base-actual/spec.md); este cambio los complementa, sin sustituirlos.

## Requisitos

### RF-001-001 · Selector de tema

- **CA-RF-001-001-01:** al abrir o recargar la página, se muestra el tema claro y el botón «Tema oscuro» indica `aria-pressed="false"`; activar el botón aplica el oscuro y cambia el estado a `true`; volver a activarlo restaura el claro.
- **CA-RF-001-001-02:** el botón funciona con ratón, Enter y Espacio, conserva el foco y un nombre accesible estable; el estado se comunica con `aria-pressed`.

### RF-001-002 · Conservación del estado educativo

- **CA-RF-001-002-01:** cambiar de tema después de responder cada actividad, marcar listas y abrir detalles conserva puntuación, respuesta bloqueada, feedback, casillas y detalles; navegar por anclas conserva el tema elegido.

### RNF-001-001 · Apariencia y contraste

- **CA-RNF-001-001-01:** en oscuro, encabezado, portada, tarjetas, prácticas, recursos y tabla usan superficies oscuras, textos legibles y estados diferenciados de acierto/error. Los pares de texto principales, secundarios, enlaces, botones y feedback tienen contraste mínimo 4,5:1; el foco visible contrasta al menos 3:1 con su superficie.
- **CA-RNF-001-001-02:** en ambos temas, a 320, 390, 768, 1024 y 1440 px no hay desbordamiento horizontal del documento; selector y menú permanecen visibles, sin solaparse y utilizables.

### RNF-001-002 · Compatibilidad y privacidad

- **CA-RNF-001-002-01:** funciona por `file://` sin red ni recursos externos; no se incorpora almacenamiento persistente y recargar restablece el claro.
- **CA-RNF-001-002-02:** desde cualquiera de los temas, imprimir mantiene fondo blanco y texto oscuro en ayuda y recursos; volver a pantalla conserva el tema elegido.
- **CA-RNF-001-002-03:** sin JavaScript, permanece el tema claro, la lectura sigue disponible y el selector inoperante no se muestra; se respetan estilos de movimiento reducido y no hay errores de consola durante el recorrido probado.

## Preguntas e historial

Sin preguntas que bloqueen la implementación. La persistencia entre sesiones requeriría acordar una modificación del principio actual de no almacenamiento.

| Fecha | Decisión |
|---|---|
| 2026-10-01 | Incorporar tema oscuro seleccionable, conservar claro inicial y estado educativo; impresión siempre clara. |
| 2026-10-01 | Implementación y aceptación terminadas; evidencia en [verificacion.md](verificacion.md). |

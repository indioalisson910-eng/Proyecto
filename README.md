# Seguridad Digital · Dolores Sucre

Sitio educativo local para estudiantes de 8.º año. Proyecto de grado, 3ro Bachillerato Técnico Informática “B”, 2026–2027.

## Iniciar

Abre `index.html` con doble clic y selecciona Chrome, Edge, Firefox u otro navegador moderno. La dirección comenzará con `file:///`. No necesitas instalar programas, iniciar servidores ni conectarte a Internet. Mantén juntos el HTML y sus carpetas; para copiarlo a otra PC, copia toda la carpeta.

## Estructura

- index.html — contenido educativo, ocho secciones, recursos y datos del proyecto.
- css/styles.css — variables, diseño, componentes, pantallas pequeñas, movimiento reducido e impresión.
- js/app.js — menú, navegación, quiz, verdadero/falso, identificación de riesgos y checklists.
- specs/ — guía SDD, especificación de referencia y cambios documentados.
- verificacion/temas.py — aceptación del selector y regresión de actividades en ambos temas.
- assets/img/brujula-digital.svg — brújula original utilizada en portada y favicon, almacenada localmente.
- assets/img/escudo.svg — ilustración anterior conservada como respaldo; no se muestra en el sitio.
- README.md — instrucciones de uso y mantenimiento.
- verificacion/verificar.py — prueba de desarrollo opcional; no se usa para abrir el sitio.
- verificacion/resultados.json — resultado de las comprobaciones automáticas.
- verificacion/vista-1440.png — captura de escritorio.
- verificacion/vista-390.png — captura de teléfono simulado.
- verificacion/actuar.png — captura de la ruta de ayuda.
- verificacion/actividades.png — captura de las actividades.

## Contenido y funciones

Inicio; Ciberacoso; Delitos informáticos; Seguridad digital; ¿Qué hacer?; Actividades; Recursos; Acerca del proyecto.

La ruta de ayuda explica seis pasos, conservación privada de evidencias, bloqueo, reporte y apoyo de adultos. Seis tarjetas de amenazas incorporan definición, ejemplo ficticio, señales, prevención y respuesta. Incluye el diagnóstico proporcionado: 84 estudiantes de una población de 106.

El quiz contiene 10 preguntas con retroalimentación inmediata, progreso, puntuación y tres mensajes de resultado. Las dos actividades adicionales contienen cinco situaciones cada una, explicaciones, resultado y reinicio. La selección queda bloqueada después de responder para evitar sumar varias veces.

Las dos listas de revisión tienen casillas, contador y reinicio. “Imprimir guía de ayuda” abre el diálogo del navegador con los pasos y recursos; puedes imprimir o usar la opción de guardar como PDF si tu navegador la ofrece.

### Temas claro y oscuro

El sitio inicia en tema claro. Usa el botón **«Tema oscuro»** del encabezado para activar o desactivar la apariencia oscura; en pantallas pequeñas se muestra como una luna. También funciona con Enter y Espacio. Cambiar de tema conserva respuestas, puntuación, listas y desplegables. La elección dura mientras la página siga abierta; al recargar vuelve al claro y no se guarda en el navegador. La guía se imprime en presentación clara desde ambos temas. Sin JavaScript permanece el tema claro y el selector no se muestra.

## Privacidad y funcionamiento sin conexión

Solo HTML5, CSS3, JavaScript Vanilla y un SVG local. Sin frameworks, librerías, fuentes web, CDN, APIs, backend, npm ni Node.js. No se realizan peticiones HTTP/HTTPS. No hay cookies, analítica ni almacenamiento persistente; no se piden datos personales. Las respuestas se mantienen únicamente en la memoria de la página y se reinician al recargar.

Los ejemplos de mensajes y direcciones son ficticios y no tienen enlaces externos. Este sitio enseña a reportar; no envía denuncias ni mensajes y no se conecta a plataformas.

## Accesibilidad

Idioma español, estructura semántica, enlace para saltar al contenido, texto alternativo del SVG, foco visible, botones nativos, explicaciones con regiones de estado, controles de menú accesibles y adaptación a movimiento reducido. Las tarjetas se expanden mediante controles HTML nativos. Las respuestas correctas se explican con texto, además del color.

## Editar

Edita los textos y porcentajes en `index.html`. Cambia la paleta y medidas en `:root` de `css/styles.css`. Las preguntas y explicaciones están en `quizQuestions` y en las dos llamadas a `createPractice` de `js/app.js`. Mantén los identificadores de las secciones y controles, porque se utilizan para la navegación y la interacción. Guarda como UTF-8.

## Desarrollo guiado por especificaciones (SDD)

La [guía SDD](specs/README.md) establece el flujo para futuros cambios: **especificación → plan técnico → tareas → implementación → verificación → documentación**.

- [Principios](specs/principios.md): restricciones técnicas, educativas y de privacidad.
- [Base actual](specs/000-base-actual/spec.md): requisitos e historias de usuario del sitio existente, documentados retrospectivamente.
- [Trazabilidad](specs/000-base-actual/verificacion.md): relación entre requisitos, pruebas, evidencia guardada y revisiones pendientes.
- [Plantillas](specs/plantillas/spec.md): punto de partida para crear una carpeta numerada por mejora.
- [001 · Temas claro y oscuro](specs/001-tema-oscuro/spec.md): primera mejora implementada siguiendo SDD y [resultados de aceptación](specs/001-tema-oscuro/verificacion.md).

Antes de modificar el comportamiento, especifica el cambio y sus criterios de aceptación, acuerda el alcance y completa su plan y tareas. Al terminar, registra las comprobaciones y actualiza los documentos afectados. Los archivos SDD no añaden dependencias para utilizar el sitio.

## Verificación y límites

Se probó en Chrome local mediante `file://` con la red desactivada. Se comprobaron enlaces, imagen, IDs, quiz (resultados 0, 4, 5, 7, 8 y 10), ambas actividades, reinicios, checklists, desplegables, menú móvil, movimiento reducido y estilos de impresión. También se comprobó ausencia de errores de consola y de solicitudes HTTP/HTTPS. Se revisó desbordamiento a 320, 390, 768, 1024 y 1440 píxeles.

Las medidas móviles fueron emuladas en escritorio; no constituyen una prueba en teléfonos físicos. No se verificó con todos los navegadores ni con lectores de pantalla. La revisión de impresión comprueba los estilos y la apertura de detalles; no una impresora física. JavaScript debe estar habilitado para usar las actividades. Sin JavaScript permanece disponible la lectura del contenido.

La verificación opcional puede repetirse con Python estándar y Chrome instalados: `python verificacion/verificar.py`. No requiere paquetes de Python ni forma parte de las dependencias del sitio. Crea un perfil temporal de Chrome independiente para las pruebas y lo cierra al finalizar.

No se ha publicado en Internet, de acuerdo con el requisito de uso local.

Para repetir la aceptación de los temas: `python verificacion/temas.py`. Guarda `verificacion/temas-resultados.json` y tres capturas `tema-oscuro-*.png`. Se comprobaron ratón y teclado, conservación del estado, ambos temas en cinco anchos, contraste de los pares de texto seleccionados, impresión clara, recarga, lectura sin JavaScript y ausencia de errores o peticiones externas. La regresión incluida recorre 156 casos de actividades por tema. Esta revisión se realizó en Chrome con tamaños móviles emulados.

## Informe y acompañamiento ante errores

Las respuestas incorrectas del quiz, verdadero/falso e identificación de riesgos muestran un panel con una pista relacionada con la pregunta, una explicación y un enlace de repaso. El progreso se conserva al navegar dentro del sitio.

El informe Word está en `documentacion/Informe_pruebas_y_anexos_Seguridad_Digital.docx`. Incluye 10 anexos con capturas y notas, claves de las 20 preguntas y resultados de 191 comprobaciones aprobadas. Los casos detallados se guardan en `documentacion/pruebas-completas.json`. Se cubrieron las 65 combinaciones de pregunta y opción y todos los resultados finales posibles. Para repetir la revisión ampliada: `python verificacion/pruebas_completas.py`, después de la prueba general.

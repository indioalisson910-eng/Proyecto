# 000 · Especificación de referencia

- **Proyecto:** Seguridad Digital · Dolores Sucre.
- **Fecha de documentación:** 2026-10-01.
- **Estado:** Documentada, pendiente de validación del responsable.
- **Origen:** inspección del README, HTML, JavaScript y verificaciones existentes.
- **Naturaleza:** base retrospectiva; no acredita una ejecución nueva de las pruebas.

## Objetivo y usuarios

Fortalecer los conocimientos de estudiantes de 8.º año sobre ciberacoso, delitos informáticos, protección de datos y formas de actuar ante riesgos digitales. Docentes y representantes pueden utilizar los contenidos y la guía como apoyo.

## Alcance

Sitio de una página con ocho destinos de navegación: `inicio`, `ciberacoso`, `delitos`, `seguridad`, `actuar`, `actividades`, `recursos` y `proyecto`. Incluye información educativa, seis amenazas, ruta de ayuda, tres actividades, dos listas de revisión, impresión y diagnóstico proporcionado.

Quedan fuera del alcance actual cuentas de usuario, envío de denuncias, formularios de datos personales, medición del aprendizaje entre sesiones, publicación en Internet y conexión con plataformas.

## Historias de usuario

- **HU-01:** como estudiante, quiero reconocer amenazas y medidas preventivas para tomar decisiones informadas. Requisitos RF-001, RF-002 y RF-003.
- **HU-02:** como estudiante que necesita apoyo, quiero consultar pasos claros y recursos de ayuda. Requisitos RF-004 y RF-008.
- **HU-03:** como estudiante, quiero practicar, entender mis errores y volver a intentarlo. Requisitos RF-005 y RF-006.
- **HU-04:** como estudiante, quiero revisar mis hábitos antes de publicar y proteger mi cuenta. Requisito RF-007.
- **HU-05:** como docente o representante, quiero conocer el contexto del proyecto. Requisito RF-009.
- **HU-06:** como usuario, quiero leer el sitio localmente y manejarlo en una pantalla pequeña o con teclado. Requisitos RNF-001 a RNF-006.

## Requisitos funcionales y aceptación

### RF-001 · Navegación

- **CA-RF-001-01:** los ocho enlaces principales llevan a destinos existentes; la ubicación activa se indica en el menú al desplazarse.
- **CA-RF-001-02:** en vista móvil, el botón abre y cierra el menú y actualiza `aria-expanded`; seleccionar un enlace lo cierra y enfoca la sección.
- **CA-RF-001-03:** Escape cierra el menú abierto y devuelve el foco al botón; el enlace «Volver arriba» aparece tras superar 600 píxeles de desplazamiento y lleva al inicio.

### RF-002 · Ciberacoso

- **CA-RF-002-01:** se presentan definición, contextos, señales y orientación para víctima, agresor y observador, incluyendo apoyo de un adulto y no difusión del daño.

### RF-003 · Amenazas y prevención

- **CA-RF-003-01:** se muestran seis amenazas: phishing, suplantación, robo de información, acceso no autorizado, malware y estafas; cada tarjeta contiene definición, ejemplo ficticio, señales, prevención y respuesta.
- **CA-RF-003-02:** los detalles abren y cierran con controles nativos; se incluyen recomendaciones sobre contraseñas, privacidad, datos y enlaces sospechosos.

### RF-004 · Ruta de ayuda

- **CA-RF-004-01:** se muestran seis pasos: no responder agresivamente, guardar evidencias si es seguro, bloquear, reportar, acudir a un adulto y buscar más apoyo si continúa.
- **CA-RF-004-02:** las evidencias se conservan en privado; se diferencia bloquear de reportar y se mencionan padres, representantes, docentes y DECE como apoyo.

### RF-005 · Quiz

- **CA-RF-005-01:** se presentan diez preguntas, tres opciones por pregunta, contador, puntuación y progreso de 0 a 10.
- **CA-RF-005-02:** seleccionar una opción bloquea todas, identifica la correcta, explica la respuesta y suma como máximo un acierto por pregunta; no permite avanzar sin responder.
- **CA-RF-005-03:** una respuesta incorrecta presenta pista y enlace de repaso; navegar para repasar conserva el estado del intento.
- **CA-RF-005-04:** al finalizar aparece el resultado sobre diez y un mensaje según los intervalos 0–4, 5–7 y 8–10. Reiniciar vuelve a la primera pregunta, cero puntos y progreso cero.

### RF-006 · Prácticas breves

- **CA-RF-006-01:** verdadero/falso presenta cinco afirmaciones y dos opciones; identificación de riesgos presenta cinco situaciones y cinco opciones.
- **CA-RF-006-02:** ambas actividades bloquean las opciones tras responder, explican la respuesta, dan pista y repaso ante un error y suman como máximo un acierto por situación.
- **CA-RF-006-03:** se avanza después de responder; al finalizar aparece el resultado sobre cinco. Se distingue puntuación perfecta de los demás resultados; reiniciar restablece situación y puntuación.

### RF-007 · Listas de revisión

- **CA-RF-007-01:** hay dos listas independientes, de cuatro y cinco casillas; cada cambio actualiza su contador y completar la lista muestra orientación adicional.
- **CA-RF-007-02:** reiniciar una lista desmarca sus casillas y deja su contador en cero sin alterar la otra.

### RF-008 · Impresión

- **CA-RF-008-01:** el botón «Imprimir guía de ayuda» invoca el diálogo del navegador; la vista de impresión prioriza ayuda y recursos, y oculta las actividades.
- **CA-RF-008-02:** antes de imprimir se abren los detalles de evidencias de la ruta de ayuda; después se restaura su estado anterior.

### RF-009 · Contexto del proyecto

- **CA-RF-009-01:** se incluyen institución, objetivo, autoras, curso, año lectivo 2026–2027 y ubicación.
- **CA-RF-009-02:** el diagnóstico identifica 84 estudiantes de una población de 106, indica que los datos fueron proporcionados y conserva la tabla y porcentajes del contenido actual. Modificar esos datos requiere una fuente validada por el responsable.

## Requisitos no funcionales y aceptación

| ID | Requisito | Criterio de aceptación |
|---|---|---|
| RNF-001 | Uso local sin conexión | **CA-RNF-001-01:** abrir `index.html` por `file://` con red desactivada permite lectura y actividades; imágenes, CSS y JavaScript son locales y no hay solicitudes HTTP/HTTPS del sitio. |
| RNF-002 | Privacidad | **CA-RNF-002-01:** no se solicitan datos personales ni se usan cookies, analítica o almacenamiento persistente; al recargar, respuestas y casillas vuelven a su estado inicial. |
| RNF-003 | Tecnología y mantenimiento | **CA-RNF-003-01:** HTML, CSS y JavaScript Vanilla sin módulos, frameworks, backend ni compilación obligatoria; referencias internas válidas e identificadores únicos. |
| RNF-004 | Accesibilidad | **CA-RNF-004-01:** idioma español, estructura semántica, alternativa de imagen, salto al contenido, controles por teclado y foco visible; feedback con estado y explicación textual. **CA-RNF-004-02:** movimiento reducido desactiva desplazamiento animado. |
| RNF-005 | Diseño adaptable | **CA-RNF-005-01:** no hay desbordamiento horizontal del documento en anchos de 320, 390, 768, 1024 y 1440 píxeles; menú y panel de ayuda son utilizables en vista móvil. |
| RNF-006 | Degradación y estabilidad | **CA-RNF-006-01:** sin JavaScript permanecen contenidos de lectura y aviso para las actividades. **CA-RNF-006-02:** el recorrido probado no produce errores JavaScript ni de consola. |

## Reglas de estado

Cada actividad y checklist mantiene su estado de forma independiente. Navegar mediante anclas no recarga la página ni reinicia intentos. Recargar inicia una sesión nueva sin respuestas anteriores. No hay cronómetro. La puntuación es apoyo educativo, no una medición persistente del rendimiento.

## Validación pendiente

- Confirmar con el responsable esta base, contenido, autoría y datos del diagnóstico.
- Completar revisiones manuales indicadas en [verificacion.md](verificacion.md).
- No hay evidencia aquí de teléfonos físicos, lectores de pantalla, todos los navegadores ni impresión física. No se declara conformidad completa con un estándar de accesibilidad.

## Historial

| Fecha | Cambio |
|---|---|
| 2026-10-01 | Documentación inicial de la base existente y sus criterios de aceptación. |

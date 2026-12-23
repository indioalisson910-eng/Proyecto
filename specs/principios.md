# Principios del proyecto

Estos principios se derivan del README y de la estructura actual de Seguridad Digital · Dolores Sucre. Para modificarlos, documentar el motivo y acordar el cambio de alcance con la persona responsable antes de implementarlo.

1. **Uso local:** el sitio se abre desde `index.html` mediante `file://`. Copiar la carpeta completa debe bastar para utilizarlo en otra computadora.
2. **Sin conexión:** todos los recursos del sitio son locales. No incorporar CDN, fuentes web, APIs ni solicitudes HTTP/HTTPS.
3. **Tecnología simple:** HTML5, CSS3 y JavaScript Vanilla con scripts clásicos; sin backend, frameworks ni pasos de compilación para usar el sitio.
4. **Privacidad:** no solicitar datos personales ni incorporar cookies, analítica o almacenamiento persistente. Las respuestas permanecen en memoria y se reinician al recargar.
5. **Propósito educativo:** contenidos en español, orientados a estudiantes de 8.º año de la Unidad Educativa Fiscal Dolores Sucre. Las situaciones ficticias y las recomendaciones deben distinguirse de datos del diagnóstico.
6. **Acompañamiento:** explicar las respuestas, orientar el repaso y fomentar apoyo de adultos. El sitio enseña cómo actuar; no envía denuncias ni mensajes a plataformas.
7. **Accesibilidad:** conservar estructura semántica, navegación por teclado, foco visible, controles nativos, mensajes de estado y explicaciones independientes del color. Respetar movimiento reducido.
8. **Lectura sin JavaScript:** el contenido educativo sigue disponible; las actividades pueden requerir JavaScript y deben informar esa necesidad.
9. **Adaptación e impresión:** conservar el uso en pantallas pequeñas y la guía de ayuda imprimible. No confundir emulación móvil con validación en un teléfono físico.
10. **Evidencia honesta:** distinguir inspección de código, resultados anteriores y pruebas recién ejecutadas. No afirmar compatibilidad universal o conformidad integral de accesibilidad a partir de comprobaciones parciales.
11. **Mantenimiento:** preservar identificadores utilizados por navegación y actividades, o actualizar conjuntamente referencias y pruebas. Guardar textos como UTF-8.
12. **Herramientas de desarrollo:** Python y Chrome se utilizan para verificación opcional; no son dependencias para abrir el sitio. Los documentos SDD no añaden dependencias de ejecución.

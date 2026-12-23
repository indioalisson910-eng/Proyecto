# 001 · Plan técnico

## Diseño

- `index.html`: agrupar controles del encabezado y añadir botón nativo oculto inicialmente, con nombre «Tema oscuro», icono decorativo y `aria-pressed`.
- `js/app.js`: mostrar el selector cuando el script está activo; alternar `data-theme` en `<html>` y `aria-pressed`. No recrear actividades ni modificar sus variables.
- `css/styles.css`: establecer `color-scheme:light` inicial, diseñar controles y ajustar encabezado móvil. Dentro de `@media screen`, definir variables oscuras y adaptar superficies con colores fijos, aciertos, errores y foco. Al imprimir, las variables originales claras vuelven a aplicarse sin cambiar el atributo de tema.
- `verificacion/temas.py`: comprobaciones con Chrome y el cliente CDP existente, reutilizando la suite de actividades para regresión en oscuro; resultado y capturas dedicados.

## Correspondencia

| Requisito | Archivos | Verificación |
|---|---|---|
| RF-001-001 | HTML, JS, CSS | Clic real, Enter, Espacio, estado accesible y retorno al claro |
| RF-001-002 | JS | Capturar estado educativo antes/después, navegación |
| RNF-001-001 | CSS | Contraste calculado, geometría y capturas en ambos temas |
| RNF-001-002 | HTML, JS, CSS | Red desactivada, recarga, impresión, JS desactivado y consola |

## Principios y regresión

Recursos locales, Vanilla JS y estado solo en memoria. No hay migración de datos. El tema afecta presentación, sin alterar contenidos ni claves de actividades. La verificación general cubre navegación, actividades e impresión en claro; la suite de opciones se reutiliza en oscuro. Las capturas y JSON de tema tienen rutas independientes; los resultados generales se regeneran al ejecutar su script.

## Riesgos concretos

El CSS existente contiene colores claros fijos, por lo que se revisan también fondos secundarios y estados. El nuevo control puede comprimir el encabezado: ajustar orden de navegación y ocultar solo la etiqueta visual del selector en pantallas pequeñas, manteniendo el nombre accesible y un área mínima de 44 píxeles. La impresión debe quedar fuera de las reglas oscuras.

# 000 · Plan técnico de referencia

## Propósito

Describir la implementación observada de la [especificación](spec.md) y establecer el punto de partida para futuros cambios. Este plan no representa tareas de construcción ya ejecutadas bajo SDD.

## Arquitectura y trazabilidad

| Elemento | Responsabilidad | Requisitos |
|---|---|---|
| `index.html` | Secciones, contenidos, controles nativos, estructura del quiz y prácticas, checklists y diagnóstico | RF-001 a RF-009, RNF-004, RNF-006 |
| `css/styles.css` | Variables, diseño, estados visuales, foco, adaptación, movimiento reducido e impresión | RF-008, RNF-004, RNF-005 |
| `js/app.js` | Menú y navegación, quiz, motor `createPractice`, feedback, listas e impresión | RF-001, RF-005 a RF-008, RNF-002 |
| `assets/img/brujula-digital.svg` | Imagen de portada y favicon local | RNF-001, RNF-004 |
| `verificacion/verificar.py` | Pruebas generales con Chrome mediante protocolo de depuración | Verificación general y regresión |
| `verificacion/pruebas_completas.py` | Opciones de actividades, resultados, repaso, teclado y evidencias ampliadas | RF-005, RF-006 y cobertura complementaria |
| `specs/` | Contrato, planificación, tareas y evidencia documental | Proceso de mantenimiento |

## Decisiones existentes

- Script clásico con ejecución diferida y función encapsulada, compatible con apertura local.
- Datos de preguntas y guías de repaso en `js/app.js`; el HTML conserva el contenido de lectura.
- Estado en variables de memoria. Cada práctica tiene su propio índice, puntuación y bloqueo.
- `showFeedback` genera explicaciones y ayudas con nodos DOM y texto.
- Eventos de impresión abren los detalles de ayuda y restauran su estado.
- Herramientas Python de desarrollo separadas del sitio distribuido.

## Estrategia de adopción

1. Extraer requisitos de los documentos y comportamiento actual.
2. Mapear cada requisito con criterios y cobertura realmente disponible.
3. Crear plantillas para especificar futuros cambios antes de implementarlos.
4. Enlazar el proceso desde el README.
5. Revisar enlaces y consistencia de la documentación.

No se requiere migración de datos porque el sitio no persiste respuestas. Para futuros cambios, revisar conjuntamente selectores, IDs, datos de preguntas, criterios y pruebas afectados.

## Verificación

En esta adopción documental se revisan rutas, enlaces Markdown, unicidad y referencias de requisitos y existencia de evidencias. Las suites del navegador se utilizan cuando cambie el sitio o se solicite revalidar la base, según [la guía SDD](../README.md). La cobertura y sus límites figuran en [verificacion.md](verificacion.md).

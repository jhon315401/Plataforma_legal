# Guía de Diseño e Interfaz — Página Principal (Tienda) — Legalis (PMV)

Este documento define el diseño visual, estructural y de interacción de la **Página Principal (`index.html`, ruta `/`)** de la plataforma **Legalis**, derivado estrictamente de:

- `1_Matriz_Requisitos_Pagina_Principal_Final.docx` (RN01–RN28 / RF01–RF28 / RNF01–RNF28)
- `paleta_colores_y_estilos.md` (paleta oficial, tipografía y geometría)
- `base.html`, `base.css`, `catalogo.css` y `gestionar_catalogo.html` (estructura base y componentes reutilizados del proyecto)

No se incluyen controles, secciones ni funcionalidades fuera de lo definido en la Matriz de Requisitos.

---

## 1. Principios de Estructura y Layout

- **Herencia de plantilla:** `index.html` extiende `base.html` (`{% extends 'base.html' %}`), reutilizando encabezado, menú de usuario y pie de página sin duplicar código (`RN02`, `RN04`).
- **Disposición principal:** diseño a **una sola columna centrada** dentro de `<main class="seccion-principal">` (ancho máximo `1100px`, fondo `#FAFAFA`), con los bloques de contenido (avisos, filtros y listado vertical de tarjetas) apilados verticalmente en una sola columna (`RN06`, `RNF06`).
- **Punto de quiebre responsivo único:** `@media (max-width: 768px)`, consistente con `base.css` y `catalogo.css` (`RN02`, `RNF02`, `RNF06`).
- **Sin paginación ni límite de cantidad:** se muestran todas las plantillas en estado `ACTIVO` (hasta 100 en máximo 2 segundos), ordenadas de la más recientemente registrada a la más antigua (`RN05`, `RN08`, `RNF05`).

---

## 2. Paleta de Colores y Tipografía (Sistema Oficial)

### 2.1 Colores Aplicados en la Página Principal

| Rol visual | Hexadecimal | Aplicación exacta en Página Principal |
| :--- | :--- | :--- |
| **Azul Principal** | `#1F4E79` | Botón `"Comprar plantilla"`, icono de usuario autenticado, precio destacado en tarjeta, foco de controles (`:focus-visible`) y título de ventana modal. |
| **Azul Oscuro (Hover)** | `#163A5C` | Estado `:hover` del botón `"Comprar plantilla"` e icono de usuario. |
| **Azul Acento Secundario** | `#0066CC` | Borde en foco (`:focus`) de la barra de búsqueda y filtro de categoría. |
| **Azul Pastel Suave** | `#E8EEF4` | Fondo `:hover` de botones secundarios (`"Cancelar"`). |
| **Blanco Puro** | `#FFFFFF` | Fondo del encabezado, pie de página, panel de filtros, tarjetas de plantilla, menú desplegable y ventana modal `<dialog>`. |
| **Gris Fondo Global** | `#F5F5F7` | Fondo general del `body` y `:hover` del cierre `"X"`. |
| **Gris Fondo Principal** | `#FAFAFA` | Fondo de `<main class="seccion-principal">`. |
| **Gris Borde Estándar** | `#E5E5E5` | Bordes de encabezado, pie de página, panel de filtros, tarjetas, inputs, portada y ventana modal. |
| **Gris Divisor / Deshabilitado** | `#F0F0F0` | Línea divisoria interna de tarjetas, fondo del botón `"Eliminar"` deshabilitado y fondo del recuadro `"Sin portada"`. |
| **Negro Puro** | `#000000` | Logo `Legalis` y enlace activo / `:hover` del menú de navegación. |
| **Negro Corporativo** | `#1D1D1F` | Título principal (hero) y nombre de cada plantilla. |
| **Gris Oscuro (Texto Base)** | `#333333` | Texto general del `body`, etiquetas (`Categoría`) y saludo de usuario. |
| **Gris Lectura** | `#555555` | Descripción de cada plantilla y texto del modal de confirmación. |
| **Gris Secundario** | `#666666` | Enlaces de navegación, pie de página, fecha, versión, texto de `"Eliminar"` deshabilitado y recuadro `"Sin portada"`. |
| **Gris Subtítulo Hero** | `#86868B` | Subtítulo descriptivo bajo el título principal. |
| **Éxito (`.mensaje-exito`)** | Fondo `#E8F5E9` / Texto y borde izq. `#2E7D32` | Mensaje de eliminación exitosa (`RN28`, `RNF28`). |
| **Alerta / Excepción (`.mensaje-exception`)** | Fondo `#FFF3E0` / Texto y borde izq. `#E65100` | Avisos de disponibilidad, venta concurrente o fallo al borrar archivos (`RN16`, `RN17`, `RN23`, `RN24`, `RN25`, `RN26`, `RN27`). |
| **Acción destructiva (Eliminar habilitado)** | Texto/borde `#D32F2F` / Hover `#FDECEA` | Botón `"Eliminar"` habilitado en plantillas sin ventas y botón `"Sí, eliminar"` en la ventana modal. |

### 2.2 Tipografía y Geometría

- **Familia tipográfica (`body`):** `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple color Emoji", "Segoe UI Emoji"`.
- **Escala tipográfica:**
  - Título hero (`h1`): `2.5rem` en escritorio (`2rem` en `≤ 768px`), color `#1D1D1F`.
  - Subtítulo hero: `1rem`, color `#86868B`.
  - Nombre de plantilla en tarjeta: `1.15rem`, `font-weight: 700`, color `#1D1D1F`.
  - Precio en tarjeta: `1.15rem`, `font-weight: 700`, color `#1F4E79`, `white-space: nowrap`.
  - Etiquetas y controles: `0.9rem` (`1rem` en móvil `≤ 768px` para evitar zoom automático).
  - Metadatos (versión, fecha, ayuda de plantilla vendida): `0.8rem`–`0.85rem`, color `#666666`.
- **Bordes redondeados:** `8px` en panel de filtros, tarjetas, inputs, botones, avisos y modal; `4px` en portadas; `999px` en etiqueta de categoría; `50%` (`36px × 36px`) en botón circular de usuario.

---

## 3. Anatomía Visual de la Página Principal (De Arriba hacia Abajo)

```text
+-------------------------------------------------------------------------+
| [ENCABEZADO — base.html]                                                |
| [Logo Legalis]   Tienda* | Preguntas Frecuentes | Quiénes Somos   [Acc] |
|   (En <= 768px: [Logo Legalis]                       [☰] [Acc])         |
+-------------------------------------------------------------------------+
| [ZONA DE AVISOS FLASH — visible sin desplazarse]                        |
| (Solo aparece cuando hay mensaje de éxito o alerta del servidor)        |
+-------------------------------------------------------------------------+
|                  Documentos legales con validez jurídica.               |
|                  Plantillas redactadas por abogados expertos.           |
+-------------------------------------------------------------------------+
| [PANEL DE FILTROS COMPACTO — una sola columna]                          |
| +---------------------------------------------------------------------+ |
| | [ Busque la plantilla por nombre...                            🔍 ] | |
| | Categoría  [ Todas                                              v ] | |
| +---------------------------------------------------------------------+ |
+-------------------------------------------------------------------------+
| [LISTADO VERTICAL DE PLANTILLAS ACTIVAS — una sola columna]             |
| (Ordenado por fecha de registro: más reciente -> más antigua)           |
|                                                                         |
| +---------------------------------------------------------------------+ |
| | [Portada  ]  [Categoría]  Versión X.X                               | |
| | [  3:4    ]  Nombre de la plantilla                                 | |
| | [o "Sin   ]  Descripción de la plantilla...                         | |
| | [ portada"]                                                         | |
| |              ------------------------------------------------------ | |
| |              $ 25.000   DD/MM/AAAA    [Comprar plantilla] [Eliminar]| |
| |                                       (Ayuda fija si fue vendida)   | |
| +---------------------------------------------------------------------+ |
|                                                                         |
| (Si no hay plantillas activas o sin coincidencias:                      |
|  caja punteada con el texto exacto "No se encontraron plantillas")      |
+-------------------------------------------------------------------------+
| [PIE DE PÁGINA — base.html]                                             |
| © 2026 Legalis... | Política de Privacidad · Términos... | soporte@...  |
+-------------------------------------------------------------------------+
```

---

## 4. Especificación por Sección y Trazabilidad a la Matriz

### 4.1 Encabezado y Menú Responsivo (`RN02`, `RN03`, `RNF02`, `RNF03`)

- **Identidad:** logo SVG + texto `Legalis` enlazados a `"/"`.
- **Navegación común:** enlaces `Tienda` (con clase `.activo` cuando `request.endpoint == 'inicio'`), `Preguntas Frecuentes` y `Quiénes Somos`.
- **Adaptación en pantallas `≤ 768px` (`3.1`):** el bloque `<nav class="menu-visitante">` se colapsa y se controla mediante un botón desplegable (hamburguesa `☰`) que lo abre y cierra al presionarlo.
- **Zona de acceso (`.zona-acceso`) según actor leído en el servidor (`RN02`, `RN09`):**

| Actor | Elementos renderizados en `.zona-acceso` |
| :--- | :--- |
| **Cliente Visitante** | Enlaces `Registrarse` e `Ingresar`. No existe el menú de usuario en el HTML. |
| **Cliente Autenticado** | Botón circular `#boton-menu-usuario` + menú desplegable con `¡Hola, [Nombre]!` y `Cerrar sesión`. No existe `Gestionar catálogo` en el HTML. |
| **Administrador** | Botón circular `#boton-menu-usuario` + menú desplegable con `¡Hola, [Nombre]!`, `Gestionar catálogo` y `Cerrar sesión`. |

### 4.2 Zona de Avisos del Servidor (`RN16`, `RN17`, `RN23`–`RN28`, `RNF28`)

- Ubicada al inicio de `<main class="seccion-principal">`, **visible sin desplazarse** (`RNF28`).
- Reutiliza `.mensaje-exito` (verde `#E8F5E9` / `#2E7D32`) y `.mensaje-exception` (naranja `#FFF3E0` / `#E65100`).
- **Mensajes literales exactos que puede mostrar:**
  - Éxito: `"La plantilla [Nombre] versión [Versión] fue eliminada correctamente"`
  - Compra no disponible: `"La plantilla ya no está disponible"`
  - Plantilla vendida concurrentemente: `"No es posible eliminar la plantilla porque ya fue vendida"`
  - Plantilla inexistente: `"La plantilla solicitada no existe"`
  - Error al eliminar registro: `"No fue posible eliminar la plantilla. Intente nuevamente o comuníquese con soporte"`
  - Error al borrar archivos tras reintento: `"La plantilla fue eliminada, pero no fue posible borrar sus archivos del servidor. Comuníquese con soporte"`

### 4.3 Sección de Filtros Compacta (`RN12`, `RN13`, `RN14`, `RNF12`, `RNF13`, `RNF14`)

- Caja blanca (`#FFFFFF`), borde `1px solid #E5E5E5`, `border-radius: 8px`, padding compacto (`10px 14px`), ubicada encima del listado vertical.
- Contiene **exactamente dos controles** (sin selector de ordenamiento):
  1. **Barra de búsqueda de texto:**
     - Vacía por defecto, con `placeholder` visible e icono de lupa.
     - Filtra en tiempo real con cada carácter escrito, sin recargar la página (`RN13`).
     - Busca coincidencia parcial en cualquier posición del `Nombre`, ignora espacios al inicio y al final, no distingue mayúsculas/minúsculas en letras sin tilde y **sí distingue en letras con tilde** (`"Educación"` ≠ `"EDUCACIÓN"`).
     - Si queda vacía o solo con espacios, muestra todas las plantillas activas de la categoría vigente (`20.1`).
  2. **Lista desplegable de Categoría:**
     - Etiqueta visible `"Categoría"`.
     - Opción por defecto: `"Todas"`.
     - Lista cerrada con las **6 categorías oficiales** definidas por el servidor: `Salud`, `Educación`, `Laboral`, `Pensión`, `Derecho de petición` y `Habeas data` (`RN12`, `RN14`, `RNF14`).
     - Si el servidor recibe un valor fuera de esa lista, lo trata como `"Todas"` (`24.1`).
- **Combinación:** ambos controles se combinan en una sola consulta manteniendo los valores visibles en los controles y conservando el orden de la más reciente a la más antigua (`RN08`, `RN13`, `RN14`, `RNF14`).

### 4.4 Listado Vertical y Tarjeta de Plantilla (`RN05`–`RN11`, `RNF05`–`RNF11`)

- **Contenedor:** listado vertical en una sola columna (`display: flex; flex-direction: column; gap: 16px`).
- **Estado vacío o sin coincidencias (`9.2`, `22.1`, `25.1`):** caja blanca con borde discontinuo `1px dashed #E5E5E5`, texto centrado en `#666666` con el mensaje exacto: `"No se encontraron plantillas"`. Los controles de filtro permanecen intactos para que el actor pueda modificarlos (`22.2`, `RNF13`).
- **Fallo de carga (`9.1`):** no se renderizan tarjetas incompletas ni plantillas en la página.
- **Estructura interna de cada tarjeta (`RN06`, `RN07`):**
  - **Columna izquierda (Portada):** imagen vertical en proporción `3:4` (`object-fit: cover`, borde `#E5E5E5`, `border-radius: 4px`). Si el archivo no existe en la carpeta pública, se muestra un recuadro gris (`#F0F0F0`, texto `#666666`) con el texto `"Sin portada"` (`10.1`).
  - **Columna derecha (Información y acciones):**
    1. **Fila superior:** etiqueta tipo píldora con la `Categoría` + texto `"Versión [Versión]"` (ej. `Versión 1.0`).
    2. **Título:** `Nombre` de la plantilla (`#1D1D1F`).
    3. **Cuerpo:** `Descripción` de la plantilla (`#555555`).
    4. **Pie de tarjeta (separado por línea `#F0F0F0`):**
       - Izquierda: `Precio` formateado con `$` y separador de miles (ej. `$ 25.000`) + `Fecha de registro` en formato `DD/MM/AAAA`.
       - Derecha: zona de botones de acción según rol y ventas.
  - **Adaptación móvil (`≤ 768px`, `RNF06`):** la tarjeta apila la portada arriba y la información/botones abajo sin desbordamiento horizontal; los botones alcanzan altura mínima táctil de `44px`.

### 4.5 Reglas Visuales de Botones por Actor y Ventas (`RN09`–`RN11`, `RNF09`–`RNF11`)

| Actor | Plantilla sin ventas (`ventas == 0`) | Plantilla con ventas (`ventas >= 1`) |
| :--- | :--- | :--- |
| **Cliente Visitante** | Solo `"Comprar plantilla"` (habilitado, azul `#1F4E79`). El botón `"Eliminar"` **no existe en el HTML**. | Solo `"Comprar plantilla"` (habilitado, azul `#1F4E79`). El botón `"Eliminar"` **no existe en el HTML**. |
| **Cliente Autenticado** | Solo `"Comprar plantilla"` (habilitado, azul `#1F4E79`). El botón `"Eliminar"` **no existe en el HTML**. | Solo `"Comprar plantilla"` (habilitado, azul `#1F4E79`). El botón `"Eliminar"` **no existe en el HTML**. |
| **Administrador** | `"Comprar plantilla"` (habilitado) + `"Eliminar"` (habilitado, abre ventana modal de confirmación). | `"Comprar plantilla"` (habilitado) + `"Eliminar"` **deshabilitado** (fondo `#F0F0F0`, texto `#666666`, borde `#E5E5E5`, `cursor: not-allowed`, sin acción) + ayuda fija visible debajo (sin depender del cursor): `"Plantilla vendida: no puede eliminarse, solo inactivarse en Gestionar catálogo"`. |

### 4.6 Ventana Modal de Confirmación de Eliminación (`RN19`, `RN20`, `RNF19`, `RNF20`)

- Implementada con `<dialog>` nativo (mismo patrón visual de `.ventana-plantilla` en `catalogo.css`: fondo `#FFFFFF`, borde `#E5E5E5`, `border-radius: 8px`, sombra `0 4px 16px rgba(0, 0, 0, 0.15)`, fondo atenuado `rgba(0, 0, 0, 0.5)`).
- Solo se renderiza en el HTML para el actor **Administrador**.
- **Contenido:**
  - Mensaje literal obligatorio: `"¿Desea eliminar la plantilla [Nombre] versión [Versión]? Se borrarán el registro y sus dos archivos, y esta acción no se puede deshacer"`
  - Botón `"Cancelar"` (`.boton-secundario`): cierra la ventana y no cambia nada (`32.1`).
  - Botón `"Sí, eliminar"` (`type="submit"` dentro de `<form method="post">`): envía la solicitud legítima desde el formulario del botón (`RN20`, `RNF20`).
- **En móvil (`≤ 768px`):** ancho `94vw` y botones apilados a `100%` de ancho con altura mínima `44px`.

### 4.7 Pie de Página (`RN04`, `RNF04`)

- Heredado intacto de `base.html`:
  - `© 2026 Legalis. Todos los derechos reservados.`
  - Enlaces: `Política de Privacidad` y `Términos y Condiciones`.
  - Contacto: `Atención al usuario (PQR): soporte@legalis.com`.

---

## 5. Flujo de Interacción de la Interfaz por Actor

1. **Cliente Visitante:** ingresa a `"/"` → ve encabezado (`Registrarse` / `Ingresar`), filtros y listado vertical de plantillas activas → busca por nombre y/o filtra por categoría en tiempo real → presiona `"Comprar plantilla"` → el servidor detecta ausencia de sesión y redirige a Iniciar Sesión (`CU-02`).
2. **Cliente Autenticado:** ingresa a `"/"` → ve encabezado con menú desplegable (`¡Hola, [Nombre]!` y `Cerrar sesión`), filtros y listado vertical (solo `"Comprar plantilla"`) → presiona `"Comprar plantilla"` → el servidor valida sesión, existencia y estado `ACTIVO` y abre el módulo de compra (o actualiza la página con `"La plantilla ya no está disponible"`).
3. **Administrador:** ingresa a `"/"` → ve encabezado con menú desplegable (`¡Hola, [Nombre]!`, `Gestionar catálogo` y `Cerrar sesión`), filtros y listado vertical con `"Comprar plantilla"` y `"Eliminar"` (habilitado solo sin ventas; deshabilitado con ayuda fija si fue vendida) → al pulsar `"Eliminar"` habilitado, confirma en el modal `<dialog>` → el servidor valida origen del formulario, sesión, rol `ADMINISTRADOR`, verifica existencia y ausencia de ventas en una operación atómica, borra el registro y luego los dos archivos (Word privado y portada pública) y actualiza la Página Principal con el mensaje verde de confirmación.

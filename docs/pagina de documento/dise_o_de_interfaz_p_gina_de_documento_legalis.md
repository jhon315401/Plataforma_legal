# Documento de Diseño UI/UX — Página de Documento (`detalle.html`)

**Proyecto:** PMV — Plataforma Legalis (SENA — ADSO)  
**Incremento:** Página de Documento (Detalle de Plantilla y Verificación de Compra Previa)  
**Artefactos de referencia:** `Matriz_Requisitos_Pagina_Documento.docx`, `Caso_Uso_Pagina_Documento.docx`, `paleta_colores_y_estilos.md` y `mockup_pagina_documento.html`.

---

## 1. Propósito y Alcance de la Vista

La vista `detalle.html` despliega la información completa de una plantilla en estado `ACTIVO` seleccionada desde el catálogo de la Página Principal (`/`), hereda la estructura global de `base.html` y permite al actor interactuar con el botón **Comprar plantilla** para validar la sesión activa y verificar en la tabla `compras` si el usuario ya adquirió el documento, sin registrar transacciones ni modificar la base de datos (`RN01–RN13`).

---

## 2. Estructura Global Heredada (`base.html`)

La vista hereda directamente el encabezado y el pie de página definidos en `base.html` y `base.css` (`RN06`, `RNF06`):

* **Encabezado (`.encabezado-principal`):**
  * **Izquierda:** Logo **Legalis** con enlace a la Página Principal (`/`).
  * **Centro:** Barra de navegación con exactamente tres enlaces: **Tienda**, **Preguntas Frecuentes** y **Quiénes Somos**.
  * **Derecha (zona de acceso según sesión y rol leídos en servidor):**
    * **Cliente Visitante (sin sesión):** enlaces **Registrarse** (`CU-01`) e **Ingresar** (`CU-02`).
    * **Cliente Autenticado (`CLIENTE`):** botón circular de usuario (`36px × 36px`, fondo `#1F4E79`) con menú desplegable que muestra el saludo personalizado y la opción **Cerrar sesión** (sin **Gestionar catálogo**).
    * **Administrador (`ADMINISTRADOR`):** botón circular de usuario con menú desplegable que muestra el saludo personalizado, la opción exclusiva **Gestionar catálogo** (`CU-04`) y **Cerrar sesión**.
* **Pie de página (`.pie-pagina`):**
  * Derechos de autor de Legalis (`© 2026 Legalis. Todos los derechos reservados.`).
  * Enlaces legales: **Política de Privacidad** y **Términos y Condiciones**.
  * Correo de atención al usuario: `soporte@legalis.com`.

---

## 3. Sistema de Diseño y Paleta Aplicada

Basado estrictamente en `paleta_colores_y_estilos.md` y validado en `mockup_pagina_documento.html`:

| Elemento / Rol Visual | Código Hex / Valor | Uso en `detalle.html` |
| :--- | :--- | :--- |
| **Azul Principal** | `#1F4E79` | Botón **Comprar plantilla**, precio destacado, texto del badge de categoría, enlace de retorno a `/` e icono de usuario. |
| **Azul Oscuro (Hover)** | `#163A5C` | Estado `:hover` del botón **Comprar plantilla**, enlace de retorno e icono de usuario. |
| **Azul Suave** | `#E8EEF4` | Fondo del badge de categoría y fondo del banner informativo de verificación. |
| **Blanco Puro** | `#FFFFFF` | Fondo de la tarjeta principal (`.tarjeta-detalle`), encabezado, pie de página y menú desplegable. |
| **Fondo Global (`body`)** | `#F5F5F7` | Fondo general de la página. |
| **Fondo Sección Principal** | `#FAFAFA` | Fondo del contenedor `<main class="seccion-principal">`. |
| **Borde Estándar** | `#E5E5E5` | Bordes de la tarjeta principal, marco de portada, encabezado y pie de página. |
| **Divisor Suave** | `#F0F0F0` | Línea separadora sobre el precio y fondo del recuadro alternativo **Sin portada**. |
| **Tipografía** | Sistema (`sans-serif`) | `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif`. |
| **Geometría y Sombra** | `8px` / `4px` | `border-radius: 8px` en tarjeta, botón y banners; `4px` en portada; sombra `0 2px 8px rgba(0,0,0,0.05)`. |

---

## 4. Anatomía de la Vista `detalle.html` (Mockup de Alta Fidelidad)

El contenido se aloja dentro de `.contenedor-detalle` (`max-width: 1100px`) en una tarjeta blanca `.tarjeta-detalle` (`padding: 36px`) organizada en escritorio (`~1280 px`) mediante una cuadrícula de dos columnas (`grid-template-columns: 320px 1fr`, `gap: 40px`):

### 4.1 Columna Izquierda — Portada del Documento (`320 px`)
* Contenedor `.marco-portada` con relación de aspecto `3:4` (`aspect-ratio: 3 / 4`), borde `1px solid #E5E5E5` y radio `4px`.
* **Estado normal:** muestra la imagen de portada asignada almacenada en la carpeta pública (`static/plantillas/`).
* **Estado alternativo (`Paso 6.1` / `MSJ-FA-05`):** si el archivo de portada no está disponible, se muestra el recuadro `.marco-portada.sin-portada` (fondo `#F0F0F0`, texto centrado `#666666`) con el texto literal **Sin portada**.

### 4.2 Columna Derecha — Metadatos, Acciones y Zona de Verificación (`1fr`)
Presenta únicamente los 6 datos restantes autorizados por `RN07` (7 en total incluyendo la portada), respetando los formatos oficiales de `CU-04` y Página Principal:

1. **Fila superior de metadatos:**
   * **Categoría oficial (`.badge-categoria`):** etiqueta redondeada con uno de los 6 valores oficiales (`Salud`, `Educación`, `Laboral`, `Pensión`, `Derecho de petición` o `Habeas data`).
   * **Versión (`.etiqueta-version`):** formato exacto `Versión X.Y` (ejemplo: `Versión 1.0`).
2. **Nombre de la plantilla (`<h1>` `.titulo-plantilla`):** `1.9rem`, negrita, color `#1D1D1F`.
3. **Fecha de registro (`.fecha-registro`):** `0.85rem`, color `#666666`, formato exacto `DD/MM/AAAA` (ejemplo: `Fecha de registro: 15/11/2026`).
4. **Descripción completa (`.descripcion-plantilla`):** `1rem`, interlineado `1.7`, color `#555555`, sin recortes.
5. **Divisor horizontal (`<hr>` `#F0F0F0`) y Precio (`.precio-plantilla`):** `1.8rem`, negrita, color `#1F4E79`, formato exacto `$ XX.XXX` (ejemplo: `$ 25.000`).
6. **Bloque de acciones (`.bloque-acciones`):**
   * **Botón principal (`.boton-comprar`):** texto literal **Comprar plantilla** (`#1F4E79`, `:hover` `#163A5C`, `min-height: 44px`).
   * **Zona de verificación (`.zona-verificacion`, `aria-live="polite"`):** espacio reservado debajo del botón (`min-height: 48px`) para mostrar en la misma página el resultado de consulta en la tabla `compras`.
   * **Enlace de retorno (`.enlace-retorno`):** texto visible **← Volver a la Página Principal** apuntando a `/` (`RN08`, `RN13`).

---

## 5. Estados de Interfaz y Mensajes Literales

### 5.1 Banners de Verificación en `compras` (`RN12` / `Paso 12`)
Todos los banners utilizan `border-radius: 8px`, `padding: 12px 15px` y `border-left: 4px solid`:

| Estado | Código | Mensaje Literal | Fondo | Texto y Borde |
| :--- | :---: | :--- | :---: | :---: |
| **Éxito / ya comprada** (`Paso 12.2`) | `MSJ-FP-01` | «Ya adquirió esta plantilla» | `#E8F5E9` | `#2E7D32` |
| **Informativo / no comprada** (`Paso 12.3`) | `MSJ-FP-02` | «Aún no ha adquirido esta plantilla» | `#E8EEF4` | `#1F4E79` |
| **Error técnico** (`Paso 12.1` / `EXC03`) | `MSJ-FA-06` | «No fue posible completar la verificación. Intente nuevamente» | `#FDECEA` | `#D32F2F` |

### 5.2 Interacción sin Sesión Activa (`RN10` / `Pasos 10.1–10.5`)
* Si un **Cliente Visitante** o un usuario con sesión expirada/cerrada presiona **Comprar plantilla**, el Sistema guarda el identificador de la plantilla en sesión y redirige a `/ingreso` (`CU-02`, mediante adendo marcado).
* Si el inicio de sesión es exitoso, retorna automáticamente a la misma página de detalle para ejecutar la verificación en `compras`; si falla permanece en `/ingreso`; si cancela redirige a `/`.

---

## 6. Comportamiento Responsivo (`@media (max-width: 768px)`)

Conforme al `Paso 6.2` y `RNF06`, validado en el mockup para **Móvil (`390 px`)** y **Tablet (`768 px`)**:

* La barra de navegación superior se colapsa en un botón desplegable (`☰`, `44px × 44px`) que abre y cierra los enlaces **Tienda**, **Preguntas Frecuentes** y **Quiénes Somos** en vertical.
* `.tarjeta-detalle` pasa a una sola columna (`grid-template-columns: 1fr`, `gap: 24px`): portada centrada arriba (`max-width: 240px` en móvil, `260px` en tablet) y metadatos, precio, botón **Comprar plantilla** al `100%` de ancho (`min-height: 48px`), zona de verificación y enlace de retorno debajo.
* El pie de página se apila verticalmente y centrado, garantizando cero desbordamiento horizontal.

---

## 7. Restricciones Estrictas de Alcance

* **Sin botón «Eliminar»:** No existe en la vista ni en el HTML para ningún rol, incluido `ADMINISTRADOR` (`RN08`, `RNF08`).
* **Archivo Word protegido:** El archivo `.docx` (`almacen_privado/plantillas_word/`) nunca se muestra, previsualiza, enlaza ni descarga desde `detalle.html` (`RN07`, `RNF07`).
* **Sin módulo de pagos:** No se incluyen carritos, pasarelas de pago, cupones, reseñas ni escrituras sobre la tabla `compras` (`RN12`).
* **Libertad de navegación:** El actor puede leer toda la plantilla y salir libremente hacia `/` o cualquier enlace habilitado para su sesión sin presionar **Comprar plantilla** (`RN09`, `RN13`).

---

## 8. Correspondencia con la Arquitectura MVC del Proyecto

* **Vista (`templates/` y `static/css/`):** `templates/detalle.html` (heredando `base.html`) y `static/css/detalle.css` (complementando `base.css`). Adendo mínimo en `templates/index.html` para enlazar portada y nombre de cada tarjeta activa hacia la página de detalle.
* **Controlador (`app.py`):** Ruta de detalle de plantilla (validación de entero positivo, verificación de sesión/rol, renderizado y verificación de compra previa) y adendo marcado en `CU-02` (`/ingreso`) para conservar y recuperar el identificador de la plantilla en sesión.
* **Modelo (`logic/`):** Consulta SQL parametrizada de plantilla por identificador (`plantillas`) y consulta SQL parametrizada de verificación de compra previa (`compras`).
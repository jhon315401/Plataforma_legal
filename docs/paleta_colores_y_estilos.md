# Guía de Paleta de Colores y Sistema de Estilos — Legalis (PMV)

Este documento recopila la paleta de colores oficial, tipografía, estructura de contenedores y componentes reutilizables extraídos directamente de las hojas de estilo del proyecto (`base.css`, `registro.css`, `ingreso.css`, `tienda.css`, `preguntas.css`, `nosotros.css` y `legal.css`), con el objetivo de mantener **consistencia visual y arquitectónica** en el nuevo incremento de **Recuperar Contraseña**.

---

## 1. Paleta de Colores

### 1.1 Colores Principales e Interactivos (Marca y Formularios)
| Nombre / Rol | Código Hex | Uso en el Sistema | Archivos donde se usa |
| :--- | :--- | :--- | :--- |
| **Azul Principal (Primario)** | `#1F4E79` | Botones primarios (`.boton-registro`, `.boton-ingreso`), icono de usuario autenticado (`.icono-usuario`), foco de inputs (`.input-campo:focus`), enlaces de términos y `:hover` de `.enlace-secundario`. | `base.css`, `registro.css`, `ingreso.css` |
| **Azul Oscuro (Hover Activo)** | `#163A5C` | Estado `:hover` de botones primarios (`.boton-registro:hover`, `.boton-ingreso:hover`), `:hover` del icono de usuario y `:hover` de enlaces en `.casilla-terminos`. | `base.css`, `registro.css`, `ingreso.css` |
| **Azul Acento Secundario** | `#0066CC` | Borde en foco del buscador de tienda (`.input-busqueda:focus`) y borde de pregunta abierta (`details[open]`). | `tienda.css`, `preguntas.css` |

### 1.2 Colores Neutros (Fondos, Superficies y Bordes)
| Nombre / Rol | Código Hex | Uso en el Sistema | Archivos donde se usa |
| :--- | :--- | :--- | :--- |
| **Blanco Puro (Superficies)** | `#FFFFFF` | Fondo de tarjetas de formulario (`.contenedor-formulario`), inputs (`.input-campo`), header (`.encabezado-principal`), footer (`.pie-pagina`), menú desplegable y bloques legales. | Todos los CSS |
| **Gris Fondo Global (`body`)** | `#F5F5F7` | Color de fondo general del `body`. | `base.css` |
| **Gris Fondo Sección Principal** | `#FAFAFA` | Color de fondo del contenedor `<main class="seccion-principal">` y de tarjetas `<details[open]>`. | `base.css`, `preguntas.css` |
| **Gris Fondo Tarjeta Suave** | `#F9F9F9` | Fondo de tarjetas internas (ej. `.item-mv` en Misión/Visión). | `nosotros.css` |
| **Gris Borde Estándar** | `#E5E5E5` | Bordes de `.contenedor-formulario`, `.input-campo`, `.encabezado-principal`, `.pie-pagina`, `.menu-desplegable`, `.input-busqueda`, `<details>` y `.bloque-legal`. | Todos los CSS |
| **Gris Divisor Suave** | `#F0F0F0` | Línea divisoria inferior en subtítulos legales (`.bloque-legal h2`). | `legal.css` |
| **Gris Borde Hover** | `#B3B3B3` | Borde en estado `:hover` de tarjetas `<details>`. | `preguntas.css` |

### 1.3 Colores Tipográficos
| Nombre / Rol | Código Hex | Uso en el Sistema | Archivos donde se usa |
| :--- | :--- | :--- | :--- |
| **Negro Puro** | `#000000` | Texto del logo (`.bloque-logo a`) y estado `:hover` / `.activo` de `.enlace-menu` y `.enlace-menu-desplegable`. | `base.css` |
| **Negro Elegante Corporativo** | `#1D1D1F` | Títulos principales (`h1`, `h2`, `h3`), textos destacados (`strong`) y borde lateral institucional. | `tienda.css`, `preguntas.css`, `nosotros.css`, `legal.css` |
| **Gris Oscuro (Texto Base)** | `#333333` | Color de texto principal del `body`, `.titulo-formulario`, `.etiqueta-campo`, `.saludo-usuario` y títulos de preguntas (`summary`). | `base.css`, `registro.css`, `preguntas.css`, `legal.css` |
| **Gris Medio Oscuro (Lectura)** | `#555555` | Párrafos y listas de lectura extensa (`details p`, `.bloque-legal p`). | `preguntas.css`, `legal.css` |
| **Gris Medio (Secundario)** | `#666666` | Enlaces de navegación (`.enlace-menu`), enlaces secundarios de formularios (`.enlace-secundario`), texto del footer y enlaces del menú desplegable. | `base.css`, `registro.css` |
| **Gris Suave (Subtítulos Hero)** | `#86868B` | Párrafo descriptivo debajo del título en la tienda. | `tienda.css` |

### 1.4 Colores Semánticos (Mensajes Flash y Validaciones JS)
| Estado / Categoría | Clase CSS | Fondo | Texto y Borde (`border-left` / `border`) | Uso en el Sistema |
| :--- | :--- | :--- | :--- | :--- |
| **Éxito (`'exito'`)** | `.mensaje-exito` | `#E8F5E9` | `#2E7D32` (`border-left: 4px solid #2E7D32`) | Confirmaciones positivas desde Flask (`flash(..., 'exito')`). |
| **Excepción / Alerta (`'excepcion'`)** | `.mensaje-exception` | `#FFF3E0` | `#E65100` (`border-left: 4px solid #E65100`) | Alertas y bloqueos de negocio desde el backend (`flash(..., 'excepcion')`). |
| **Error de Campo (`'error'` / JS)** | `.error-campo` | `#FDECEA` | `#D32F2F` (`border-left: 4px solid #D32F2F`) | Errores debajo de cada input controlados por JS (`display: none` por defecto) o categoría `'error'`. |
| **Input con Error (JS)** | `.input-error` | `#FFFFFF` | `#D32F2F` (`border: 2px solid #D32F2F !important`) | Borde rojo aplicado dinámicamente al `<input>` cuando falla la validación cliente. |

---

## 2. Tipografía y Escala Tipográfica

* **Familia Tipográfica Global (`body`):**
  ```css
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple color Emoji", "Segoe UI Emoji";
  ```
* **Jerarquía de Tamaños y Pesos:**
  * **Título Hero (`h1` tienda/nosotros):** `2.5rem` (`2rem` en móvil `<= 768px`), color `#1D1D1F`.
  * **Título de Formulario (`.titulo-formulario`):** `2.2rem` (`1.8rem` en móvil `<= 768px`), `font-weight: bold`, `color: #333333`, `text-align: center`, `margin-bottom: 20px`.
  * **Texto de Marca (`.texto-marca`):** `1.1rem`, `font-weight: bold`.
  * **Botones Primarios (`.boton-registro`, `.boton-ingreso`):** `1rem` (~16px), `font-weight: 600`.
  * **Etiquetas de Campo (`.etiqueta-campo`):** `0.9rem` (~14.4px), `font-weight: 600`, `color: #333333`, `margin-bottom: 8px`.
  * **Inputs (`.input-campo`), Mensajes y Enlaces (`.enlace-menu`, `.enlace-secundario`):** `0.9rem` (~14.4px), `font-weight: 400` o `500`.
  * **Footer (`.contenedor-footer`):** `0.8rem` (~12.8px), `color: #666666`.

---

## 3. Geometría, Sombras, Bordes y Transiciones

* **Bordes Redondeados (`border-radius`):**
  * **Estándar del Sistema:** `8px` en tarjetas de formulario (`.contenedor-formulario`), campos de texto (`.input-campo`), botones (`.boton-registro`, `.boton-ingreso`), alertas (`.mensaje-exito`, `.mensaje-exception`, `.error-campo`), menú desplegable y bloques legales.
  * **Botón de Usuario:** `50%` (círculo de `36px x 36px`).
* **Sombras (`box-shadow`):**
  * **Tarjeta de Formulario (`.contenedor-formulario`):** `0 2px 8px rgba(0,0,0,0.05)` (en móvil se elimina con `box-shadow: none`).
  * **Menú Desplegable (`.menu-desplegable`):** `0 2px 8px rgba(0,0,0,0.08)`.
* **Transiciones (`transition`):**
  * **Estándar en Inputs, Botones y Enlaces:** `all 0.2s ease` (o `background-color 0.2s ease`).
* **Diseño Responsivo (Breakpoint Estándar):**
  * `@media (max-width: 768px)` es el único punto de quiebre usado en todo el proyecto.
  * En móvil (`<= 768px`), `.contenedor-formulario` pasa a `max-width: 100%`, `padding: 25px 20px`, `box-shadow: none`, `border-radius: 0`, `border-left: none`, `border-right: none`; `.input-campo` sube su padding a `14px` y el botón primario a `16px`.

---

## 4. Patrón Arquitectónico para Vistas de Formulario (Guía para Recuperar Contraseña)

Siguiendo exactamente el patrón implementado en **CU-01 (`registro.html` + `registro.css`)** y **CU-02 (`ingreso.html` + `ingreso.css`)**:

1. **Herencia de Estilos sin Duplicar Código:**
   * En las vistas de formulario adicionales (como `ingreso.html` o la futura vista de recuperación), se enlaza primero `css/registro.css` dentro de `{% block estilos_adicionales %}` para reutilizar todas las clases genéricas ya probadas:
     * `.contenedor-formulario` (`max-width: 500px`, `padding: 40px`, fondo `#FFFFFF`, borde `#E5E5E5`, radio `8px`)
     * `.titulo-formulario`
     * `.grupo-campo` (`margin-bottom: 20px`)
     * `.etiqueta-campo`
     * `.input-campo`, `.input-campo:focus` y `.input-error`
     * `.mensaje-exito`, `.mensaje-exception` y `.error-campo`
     * `.enlace-secundario` y `.enlace-secundario + .enlace-secundario`
   * Luego se enlaza una hoja de estilos específica del incremento (por ejemplo, `css/recuperar.css`) **únicamente** para las clases nuevas propias de esa vista (como el botón `.boton-recuperar` con fondo `#1F4E79` y `:hover` `#163A5C`, siguiendo el mismo principio de `ingreso.css` con `.boton-ingreso`).

2. **Estructura HTML Estándar de un Campo y Mensajes:**
   ```html
   <div class="grupo-campo">
       <label for="nombre_campo" class="etiqueta-campo">Texto Etiqueta *</label>
       <input type="text" id="nombre_campo" name="nombre_campo" class="input-campo" placeholder="...">
       <span class="error-campo" id="error-nombre_campo"></span>
   </div>
   ```
   * **Nota sobre la clase de excepción:** En `registro.css` la clase está definida como `.mensaje-exception` (con `t`), y así es invocada en `registro.html` e `ingreso.html` cuando `categoria == 'excepcion'`.

# AGENTS.md — Plataforma Legalis (PMV)

> Guía para agentes de IA (Antigravity, Gemini, Claude, Perplexity). Léala completa antes de tocar código.
> **Regla de oro:** si este archivo y el código se contradicen, **manda el código**; informe la diferencia al instructor.
> Mantenimiento: se actualiza **solo al cerrar una capa o un incremento** (sección 12). Sin credenciales ni claves.

## 1. Propósito y contexto

- **Qué es:** tienda web de plantillas de tutelas en formato Word (.docx). Producto mínimo viable (PMV) llamado **Legalis**.
- **Para qué existe:** vehículo de formación del programa ADSO (SENA). Cada archivo se escribe para que un aprendiz principiante lo entienda.
- **Quién trabaja:** el instructor líder (Boris) decide; Claude diseña y audita; Antigravity/Gemini generan código; Perplexity investiga versiones.
- **Aprendices:** nivel inicial, ritmo lento. Nada se da por conocido.

## 2. Stack autorizado (no agregar nada más)

VS Code · Python 3 + Flask 3.1.2 · SQLite · HTML5/CSS · JavaScript vanilla · Word (.docx) · CMD · Git · UML.
Dependencias (`requirements.txt`): Flask 3.1.2, Werkzeug 3.1.5, Jinja2 3.1.6, click, blinker, itsdangerous, MarkupSafe, colorama.
**Prohibido:** Bootstrap, Tailwind, Django, React, ORMs, librerías de pago o nuevas sin aprobación escrita del instructor.

## 3. Reglas inviolables

1. **No modificar capas ni incrementos cerrados.** Todo cambio a código ya cerrado se hace como **adendo** entre marcas:
   `# >>> INICIO ADENDO INCREMENTO N — descripción` … `# <<< FIN ADENDO INCREMENTO N`.
2. **Una capa por entrega**, con aprobación del instructor antes de pasar a la siguiente (MVC, de adentro hacia afuera: Modelo → Controlador → Vista).
3. **Sin tuteo** en comentarios, mensajes y documentos: «el aprendiz», «los aprendices», «usted».
4. **Cero complejidad innecesaria:** si hay dos soluciones, la más simple para un principiante.
5. **No ser complaciente:** los errores se señalan y se corrigen.
6. **Cada tarea cierra con prueba:** nada se declara terminado sin ejecutarlo y mostrar el resultado.

## 4. Arquitectura (MVC por capas)

```
Vista (templates/*.html + static/css|js)  ─►  Controlador (app.py, controllers/*.py)  ─►  Modelo (logic/*.py)  ─►  SQLite
```

| Capa | Hace | NUNCA hace |
|---|---|---|
| **Modelo** (`logic/`) | Validaciones, reglas de negocio, SQL (consultas parametrizadas `?`), devuelve `(bool, código)` | Flask, `session`, `flash`, HTML |
| **Controlador** (`controllers/`, `app.py`) | Recibe petición, exige sesión/rol, llama al Modelo, decide `flash` y redirección/render | Validar datos, escribir SQL |
| **Vista** (`templates/`, `static/`) | Mostrar, formularios, validación de comodidad en JS | Lógica de negocio |

Dependencias: la Vista no importa nada; el Controlador importa Modelo; el Modelo no importa Controlador.
La validación **definitiva** siempre es del Modelo (Python); el JS solo ayuda al usuario.

### Flujo de una petición (ejemplos)
1. **Petición entrante:** el usuario envía datos desde un `<form>` mediante método `POST` (ej. `/registro` o `/gestionar-catalogo/registrar`).
2. **Recepción en Controlador:** Flask enruta al controlador correspondiente (`app.py:registro` o `catalogo.py:registrar`). Si la ruta lo requiere, se valida sesión/rol con `requiere_rol()`.
3. **Lectura y delegación:** el controlador lee `request.form` y `request.files`, instancia el Modelo (`Usuario` o `Plantilla`) y le entrega los datos. El catálogo los pasa sin alterar; en registro e ingreso `app.py` recorta y pasa a mayúsculas el correo (en registro también el nombre).
4. **Validación en Modelo:** el Modelo ejecuta sus validaciones (`validar_*` / `validar_todo()`); si alguna regla falla, retorna `(False, errores)` sin tocar la base ni emitir HTML.
5. **Archivos y persistencia:** en el catálogo, si las reglas pasan, el controlador guarda primero los archivos con nombre único y luego el Modelo ejecuta la consulta SQL parametrizada (`INSERT INTO ... VALUES (?, ?)`) en `plataforma_legal.db`; devuelve `(True, None)`, y en `Usuario.registrar_usuario()` solo un booleano.
6. **Respuesta al navegador:** si la base falla, el controlador borra los archivos nuevos (compensación); al editar, los antiguos se borran solo tras confirmar el cambio. Luego invoca `flash(mensaje, categoria)` y responde con `redirect()` o `render_template()`.

## 5. Estructura de carpetas (verificada en proyecto local)

```
Plataforma_Legal_Ag_IA/
├── .gitignore                  # *.db, env_legal/, __pycache__/, docs/, almacen_privado/, static/plantillas/
├── AGENTS.md                   # Guía de arquitectura, diseño y reglas para agentes de IA
├── README.md                   # Resumen del proyecto e instrucciones para personas y agentes
├── almacen_privado/
│   └── plantillas_word/        # Archivos Word (.docx) protegidos, no públicos
├── app.py                      # Punto de entrada Flask: rutas públicas, auth y registro de Blueprints
├── auxiliares_controlador.py   # Helpers de autorización: requiere_sesion(), requiere_rol()
├── controllers/
│   ├── __init__.py
│   └── catalogo.py             # Blueprint catalogo_bp (CU-04 Gestionar catálogo)
├── database/
│   ├── __init__.py
│   ├── conexion.py             # Conexión SQLite e inicialización (inicializar_bd)
│   ├── config.py               # Rutas absolutas centralizadas del sistema
│   ├── plataforma_legal.db     # Base de datos SQLite local (ignorada por Git)
│   └── schema.sql              # Definición de tablas usuarios y plantillas
├── logic/
│   ├── __init__.py
│   ├── plantilla.py            # Clase Plantilla (CU-04)
│   └── usuario.py              # Clase Usuario (CU-01, CU-02)
├── pruebas/
│   ├── __init__.py
│   └── probar_controlador_catalogo.py # Suite de 67 casos de prueba (CO-01 a CO-67)
├── requirements.txt            # Dependencias del proyecto
├── static/
│   ├── css/                    # base.css, tienda.css, registro.css, ingreso.css, legal.css, preguntas.css, nosotros.css, catalogo.css (+ base_backup.css)
│   ├── img/                    # logo/logo.svg, nosotros/nosotros.png, preguntas/preguntas.svg, privacidad/privacidad.svg, terminos/terminos.svg, tienda/lupa.svg
│   ├── js/                     # ingreso_validaciones.js, menu_usuario.js, registro_validaciones.js, catalogo_validaciones.js, catalogo_ventana.js
│   └── plantillas/             # Imágenes de portadas subidas (ignorada por Git)
└── templates/                  # base.html, index.html, registro.html, ingreso.html, preguntas.html, nosotros.html, privacidad.html, terminos.html, gestionar_catalogo.html (+ base_Backup.html)
```
Nota: `docs/`, `env_legal/` y `__pycache__/` no se versionan. De `.vscode/` solo está en Git `extensions.json`. Los respaldos `static/css/base_backup.css` y `templates/base_Backup.html` sí están en Git, pero no se enlazan ni se modifican.

## 6. Rutas vigentes

| Ruta | Métodos | Archivo | Función | Descripción |
|---|---|---|---|---|
| `/` | GET | `app.py` | `inicio` | Página principal de la tienda (buscador visible; aún no lista las plantillas) |
| `/registro` | GET, POST | `app.py` | `registro` | Formulario y procesamiento de registro de cliente |
| `/ingreso` | GET, POST | `app.py` | `ingreso` | Formulario y validación de inicio de sesión (CU-02) |
| `/cerrar-sesion` | GET | `app.py` | `cerrar_sesion` | Limpia la sesión actual (`session.clear()`) |
| `/recuperar` | GET | `app.py` | `recuperar` | Ruta reservada: el incremento de recuperación de acceso aún no se desarrolla. Hoy responde con `base.html` (estructura sin contenido), sin formulario |
| `/preguntas` | GET | `app.py` | `preguntas` | Sección de preguntas frecuentes |
| `/nosotros` | GET | `app.py` | `nosotros` | Sección institucional "Quiénes somos" |
| `/privacidad` | GET | `app.py` | `privacidad` | Política de privacidad y tratamiento de datos |
| `/terminos` | GET | `app.py` | `terminos` | Términos y condiciones del servicio |
| `/gestionar-catalogo/` | GET | `controllers/catalogo.py` | `listado` | Listado administrativo de plantillas con filtros |
| `/gestionar-catalogo/registrar` | POST | `controllers/catalogo.py` | `registrar` | Registro y subida de nueva plantilla con archivos |
| `/gestionar-catalogo/editar/<id_texto>` | GET | `controllers/catalogo.py` | `abrir_edicion` | Carga formulario de edición de una plantilla |
| `/gestionar-catalogo/editar/<id_texto>/guardar` | POST | `controllers/catalogo.py` | `guardar_edicion` | Guarda cambios y actualización de archivos |
| `/gestionar-catalogo/estado/<id_texto>` | POST | `controllers/catalogo.py` | `cambiar_estado` | Alterna el estado entre ACTIVO e INACTIVO |

**Administración de sesión (`session`):**
- **Escritura (`session[...] =`):** `session['cliente_id']`, `session['cliente_nombre']`, `session['rol']` (al autenticar en `app.py:ingreso`). Eliminación total con `session.clear()` en `app.py:cerrar_sesion`.
- **Lectura (`session.get(...)`):**
  - `session.get('cliente_id')`: evaluado en `app.py:ingreso`, `app.py:registro`, `auxiliares_controlador.py:requiere_sesion`, `controllers/catalogo.py:registrar` (asigna `plantilla.registrado_por`) y `templates/base.html`.
  - `session.get('rol')`: evaluado en `auxiliares_controlador.py:requiere_rol(rol_requerido)` y en `templates/base.html` (adenda CU-04: muestra «Gestionar catálogo» solo al ADMINISTRADOR).
  - `session.get('cliente_nombre')`: renderizado en el saludo de `templates/base.html`.

## 7. Base de datos (SQLite, `database/schema.sql` y base real)

Estructura idéntica en `schema.sql` y verificada con `PRAGMA table_info`:

**Tabla `usuarios`:**
- `id`: INTEGER PRIMARY KEY AUTOINCREMENT
- `nombre_completo`: TEXT NOT NULL
- `correo_electronico`: TEXT NOT NULL UNIQUE
- `contrasena_hash`: TEXT NOT NULL
- `rol`: TEXT NOT NULL DEFAULT `'CLIENTE'` (valores: `'CLIENTE'`, `'ADMINISTRADOR'`)
- `estado`: TEXT NOT NULL DEFAULT `'ACTIVO'` (valores: `'ACTIVO'`, `'INACTIVO'`)
- `aceptacion_terminos`: INTEGER NOT NULL (0 o 1)

**Tabla `plantillas`:**
- `id`: INTEGER PRIMARY KEY AUTOINCREMENT
- `nombre`: TEXT NOT NULL
- `version`: TEXT NOT NULL
- `descripcion`: TEXT NOT NULL
- `categoria`: TEXT NOT NULL (Salud, Educación, Laboral, Pensión, Derecho de petición, Habeas data)
- `precio`: INTEGER NOT NULL (pesos enteros, sin decimales)
- `estado`: TEXT NOT NULL (sin valor por defecto: `'ACTIVO'` o `'INACTIVO'`)
- `archivo_word`: TEXT NOT NULL (nombre de archivo único en almacén privado)
- `portada`: TEXT NOT NULL (nombre de archivo único en `static/plantillas`)
- `fecha_registro`: TEXT NOT NULL DEFAULT `(datetime('now','localtime'))`
- `registrado_por`: INTEGER NOT NULL (clave foránea)
- **Restricciones de tabla:** `UNIQUE(nombre COLLATE NOCASE, version COLLATE NOCASE)` y `FOREIGN KEY(registrado_por) REFERENCES usuarios(id)`.

Reglas: consultas SQL 100% parametrizadas (`?`), hashes de contraseña vía Werkzeug, sin borrado físico.

## 8. Contratos del Modelo (`logic/`)

### Subsección Usuario (`logic/usuario.py` — CU-01, CU-02)
- **Atributos (`__init__`):** `id`, `nombre_completo`, `correo_electronico`, `contrasena_plana`, `confirmar_correo`, `confirmar_contrasena`, `aceptacion_terminos`, `rol`.
- **Métodos:**
  - `validar_obligatoriedad()`: comprueba presencia de todos los campos obligatorios para registro.
  - `validar_formato_correo()`: solo comprueba que el correo tenga `@` (no usa expresión regular); un correo vacío pasa aquí porque lo rechaza la obligatoriedad.
  - `validar_coincidencia()`: verifica igualdad entre correos y entre contraseñas ingresadas.
  - `validar_long_contrasena()`: exige mínimo 8 caracteres en la contraseña.
  - `validar_unicidad_correo()`: devuelve `True` si el correo **ya existe** y `False` si está libre (también `False` si falla la base).
  - `registrar_usuario()`: genera hash con Werkzeug e inserta el usuario en base de datos.
  - `validar_campos_ingreso()`: verifica presencia de correo y contraseña para autenticación.
  - `validar_contrasena()`: compara contraseña ingresada contra hash usando `check_password_hash`.
  - `verificar_estado_cuenta()`: comprueba que el usuario figure con estado `'ACTIVO'`.
  - `cargar_perfil()`: recupera datos de usuario desde SQLite asignando `self.id`, `nombre_completo` y `rol`.

### Subsección Plantilla (`logic/plantilla.py` — CU-04)
- **Constantes:** `CATEGORIAS_VALIDAS`, `ESTADOS_VALIDOS`, `PRECIO_MAXIMO` (1.000.000), `LIMITE_WORD_BYTES` (5.242.880), `LIMITE_PORTADA_BYTES` (2.097.152), `EXTENSIONES_WORD` (`.docx`), `EXTENSIONES_PORTADA` (`.jpg`, `.jpeg`, `.png`), códigos `ERROR_BD`, `DUPLICADA`, `NO_EXISTE`.
- **Atributos (`__init__`):** `id`, `nombre`, `version`, `descripcion`, `categoria`, `precio`, `estado`, `archivo_word`, `portada`, `fecha_registro`, `registrado_por`.
- **Métodos:**
  - `limpiar_espacios()`: retira espacios sobrantes al inicio y final en textos recibidos.
  - `validar_obligatoriedad_textos()` / `validar_obligatoriedad_listas()`: valida presencia en campos y selects.
  - `validar_longitud_nombre()` / `validar_longitud_descripcion()`: comprueba rangos de longitud de texto.
  - `validar_formato_version()`: comprueba patrón de versión del documento.
  - `validar_precio_digitos()` / `validar_precio_rango()`: valida solo dígitos y rango de 1 a 1.000.000 (el 0 se rechaza).
  - `validar_categoria()` / `validar_estado()`: verifica pertenencia a conjuntos válidos.
  - `validar_archivo_word()` / `validar_portada()`: valida extensión y tamaño en bytes de archivos.
  - `validar_unicidad()`: consulta duplicidad de combinación (nombre, version) en SQLite.
  - `validar_todo(es_edicion, archivo_word, portada)`: orquesta la validación integral del modelo.
  - `registrar()`, `cargar_por_id(id)`, `actualizar()`, `cambiar_estado()`: operaciones SQL parametrizadas devolviendo `(bool, código)`.
  - `@staticmethod listar(nombre, categoria, estado)`: consulta con filtros devolviendo `(exito, lista | ERROR_BD)`.

## 9. Contratos del Controlador `controllers/catalogo.py` (CU-04)

- **Blueprint:** `catalogo_bp = Blueprint('catalogo', __name__, url_prefix='/gestionar-catalogo')`.
- **Funciones de ruta (5):** `listado`, `registrar`, `abrir_edicion`, `guardar_edicion`, `cambiar_estado`.
- **Funciones de apoyo (11):** `_convertir_id`, `_leer_formulario`, `_aplicar_datos`, `_leer_archivo`, `_nombre_unico`, `_guardar_archivo`, `_borrar_archivo`, `_cargar_listado`, `_sin_cache`, `_preparar_pagina`, `_error_inesperado`.
- **Constantes de mensajes:**
  - `MSJ_FA01`: 'No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte'
  - `MSJ_FA02`: 'No fue posible consultar las plantillas. Intente nuevamente o comuníquese con soporte'
  - `MSJ_FA22`: 'Vuelva a seleccionar el archivo'
  - `MSJ_FA23`: 'Ya existe una plantilla con ese nombre y esa versión. Cambie el nombre o la versión'
  - `MSJ_FA24`: 'No fue posible guardar la plantilla. Intente nuevamente o comuníquese con soporte'
  - `MSJ_FA25`: 'La plantilla solicitada no existe'
  - `MSJ_FA26`: 'No fue posible guardar los cambios. Intente nuevamente o comuníquese con soporte'
  - `MSJ_FA27`: 'La plantilla solicitada no existe'
  - `MSJ_FA28`: 'No fue posible cambiar el estado. Intente nuevamente o comuníquese con soporte'
  - `MSJ_FP01`: 'Plantilla registrada correctamente'
  - `MSJ_FP02`: 'Plantilla actualizada correctamente'
  - `MSJ_FP03`: 'La plantilla {nombre} versión {version} cambió su estado a {estado}'
- **Reglas del controlador:** orden estricto `flash(mensaje, categoria)`; cabeceras HTTP anti-caché en `_sin_cache()`; compensación borrando archivos huérfanos ante fallos.

## 10. Convenciones de código

- **Documentación de cada elemento (5 partes):** `Elemento` · `Comentario técnico` · `Función técnica` · `Rol arquitectónico` · `Diccionario` (términos explicados en lenguaje simple). Python con `#`; HTML con `<!-- -->` (en plantillas Jinja2, `{# #}`); CSS con `/* */`; JS con `//`; SQL con `--`. En `catalogo.css` cada regla usa `Propósito · Efecto · Resultado · Nota de diseño · Diccionario`.
- **Criterio de comentarios (aplicado a los archivos del CU-04 y de `database/`):** cada término del código y cada concepto de la explicación se define en el diccionario del bloque donde aparece, aunque se repita; sin explicaciones genéricas ni ambiguas. Las reglas (RN) se redactan según la Matriz de Requisitos, nunca deducidas del código.
- **Encabezado de archivo:** `ARCHIVO`, `FUNCIÓN`, `PROYECTO: PMV Plataforma Legalis — SENA ADSO`, `VERSIÓN`.
- **Nombres en español**, descriptivos: `contenedor-formulario`, `boton-ingreso`, `validar_precio_rango`. Clases CSS en kebab-case; funciones y variables Python en snake_case.
- **Plantillas Jinja2:** `{% extends "base.html" %}` con bloques `titulo_pestana`, `estilos_adicionales`, `contenido`. Enlaces a recursos con `url_for('static', filename=...)`.
- **Mensajes Flask en plantilla:** `get_flashed_messages(with_categories=true)`; clases en CSS: `.mensaje-exito`, `.mensaje-excepcion` (los errores de campos individuales en formularios usan `.error-campo`).
- **Hojas de estilo nuevas:** no modificar `base.css`; enlazar por bloque `estilos_adicionales`.
- **Codificación:** UTF-8 (tildes y ñ). `app.py` reconfigura stdout/stderr a UTF-8.

## 11. Sistema de diseño visual (fuente: Guía de Estilos Visuales + CSS del proyecto)

**Alcance de base.css vs hojas hijas:** `base.css` contiene **únicamente** el reseteo global (`*`), layout de `body`, la estructura maestra (`.encabezado-principal`, `.contenedor-navegacion`, `.seccion-principal`, `.pie-pagina`, `.contenedor-footer`), la barra de navegación y el menú desplegable del usuario autenticado. La tipografía de contenido, tarjetas, formularios, campos y botones viven en las hojas hijas (`registro.css`, `ingreso.css`, `legal.css`, `nosotros.css`, `preguntas.css`, `tienda.css`).

**Fuente tipográfica (única):** `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji"` (declarada en `body` de `base.css`). Unidades en **rem** (raíz 16 px). Prohibido `px` para tamaños de texto nuevos.

**Paleta institucional oficial:**

| Nombre | Hex | Uso |
|---|---|---|
| Fondo página | `#F5F5F7` | `body` (`base.css`) |
| Fondo tarjetas | `#FFFFFF` | encabezado, footer, bloques, acordeón, formularios (`base.css`, hijas) |
| Fondo secundario | `#FAFAFA` | `.seccion-principal` (`base.css`), acordeón abierto (`preguntas.css`) |
| Texto principal | `#333333` | títulos, texto base, etiquetas (`base.css`, hijas) |
| Texto lectura extensa | `#555555` | párrafos legales y FAQ (`legal.css`, `preguntas.css`) |
| Texto enlaces base | `#666666` | menú, footer, placeholders (`base.css`, `registro.css`) |
| Texto oscuro absoluto | `#000000` | hover de menú, enlaces activos (`base.css`) |
| Borde suave | `#E5E5E5` | separadores, bordes de tarjeta e inputs (`base.css`, hijas) |
| Borde hover intermedio | `#B3B3B3` | acordeón al pasar el cursor (`preguntas.css`) |
| Separador interno | `#F0F0F0` | línea bajo subtítulos legales (`legal.css`) |
| Acento institucional | `#1F4E79` | botones, foco de campos, enlaces (`registro.css`, `tienda.css`, `ingreso.css`) |
| Acento oscuro hover | `#163A5C` | hover de botones e ícono usuario (`base.css`, `registro.css`, `ingreso.css`, `catalogo.css`) |
| Acento suave hover | `#E8EEF4` | hover de botones secundarios y de fila (`catalogo.css`; no figuraba antes en la paleta) |
| Neutro inactivo | `#EEEEEE` | etiqueta de estado INACTIVO (`catalogo.css`; no figuraba antes en la paleta) |
| Error texto / fondo | `#D32F2F` / `#FDECEA` | validación en formularios (`registro.css`) |
| Éxito texto / fondo | `#2E7D32` / `#E8F5E9` | mensajes `flash` de éxito (`registro.css`) |
| Excepción texto / fondo | `#E65100` / `#FFF3E0` | mensajes `flash` de excepción (`registro.css`) |

**Reglas de componentes y dónde viven en CSS:**
- **Tipografía y encabezados:** `h1` 2.2rem (móvil 1.8rem) vive en `registro.css`, `legal.css`, `nosotros.css`, `preguntas.css` (en `tienda.css` 2.5rem/2rem); `h2` 1.4rem y `h3` 1.15rem viven en `legal.css` y `nosotros.css`. Texto de lectura `#555555`: párrafos y listas en `legal.css`; listas en `preguntas.css` (sus párrafos usan `#333333`).
- **Tarjetas y bloques:** fondo `#FFFFFF`, borde `1px solid #E5E5E5`, radio 8px, padding 30px (móvil 20px), sombra `0 2px 8px rgba(0,0,0,0.05)`. Viven en `legal.css` (`.bloque-legal`), `preguntas.css` (`details`), y `nosotros.css` (`.item-mv`).
- **Formularios y campos:** contenedor max-width 500px, padding 40px (móvil 25px 20px) vive en `registro.css` (`.contenedor-formulario`). Campos con fondo blanco, radio 8px, padding 12px (móvil 14px), 0.9rem, borde `1px solid #E5E5E5`; foco `2px solid #1F4E79`; error `.input-error` borde `2px solid #D32F2F !important`. Viven en `registro.css`.
- **Botones principales:** ancho 100%, fondo `#1F4E79`, hover `#163A5C`, texto `#FFFFFF`, 1rem seminegrita (600), radio 8px, padding `12px 24px` (en `.boton-registro`, móvil 16px). Viven en `registro.css` (`.boton-registro`) e `ingreso.css` (`.boton-ingreso`).

### Inventario de archivos CSS y propiedades clave
- **`base.css`:**
  - `body`: fondo `#F5F5F7`, color `#333333`, fuente del sistema, `min-height: 100vh`.
  - `.encabezado-principal`: fondo `#FFFFFF`, borde inferior `1px solid #E5E5E5`, padding `10px 0`, sticky.
  - `.contenedor-navegacion`: max-width `1100px`, padding `0 40px`, flex espacio intermedio.
  - `.bloque-logo a`, `.texto-marca`: color `#000000`, 1.1rem bold.
  - `.menu-visitante, .zona-acceso`: display flex, gap 30px.
  - `.enlace-menu`: color `#666666`, 0.9rem, 500. Hover/Activo: color `#000000`, 600, borde inferior 2px.
  - `.seccion-principal`: max-width `1100px`, min-height 400px, padding `60px 40px`, fondo `#FAFAFA`.
  - `.pie-pagina`: fondo `#FFFFFF`, borde superior `1px solid #E5E5E5`, padding `25px 0`.
  - `.contenedor-footer`: max-width `1100px`, padding `0 40px`, 0.7rem, color `#666666`.
  - `.icono-usuario`: 36x36px, radio 50%, fondo `#1F4E79`, sin borde. Hover: fondo `#163A5C`.
  - `.menu-desplegable`: fondo `#FFFFFF`, borde `1px solid #E5E5E5`, radio 8px, padding 12px, sombra `0 2px 8px rgba(0,0,0,0.08)`.
  - `.saludo-usuario`: 12.5px (excepción: la regla de rem no se cumple aquí), sin negrita (`font-weight: 600` quedó en comentario), `#333333`. `.enlace-menu-desplegable`: `#666666`, 0.9rem (hover `#000000`).
  - `@media (max-width: 768px)`: padding encabezado `30px 0 20px 0`, dirección columna en navegación/footer, padding sección `40px 20px`.
- **`tienda.css`:**
  - `.bienvenida h1`: 2.5rem, `#333333` (móvil 2rem).
  - `.bienvenida p`: 1rem, `#333333`.
  - `.contenedor-busqueda`: ancho 500px (móvil 100%), margen inferior 40px.
  - `.input-busqueda`: alto 48px, padding `0 50px 0 20px`, borde `1px solid #E5E5E5`, radio 8px, 1rem. Foco: borde `#1F4E79`, sombra `0 2px 8px rgba(0,0,0,0.5)`, transición `all 0.3s ease`.
  - `.icono-lupa`: 20x20px.
- **`registro.css`:**
  - `.contenedor-formulario`: max-width 500px, fondo `#FFFFFF`, borde `1px solid #E5E5E5`, radio 8px, sombra `0 2px 8px rgba(0,0,0,0.05)`, padding 40px (móvil 25px 20px).
  - `.titulo-formulario`: 2.2rem bold, `#333333` (móvil 1.8rem).
  - `.grupo-campo`: margen inferior 20px.
  - `.etiqueta-campo`: 0.9rem, `#333333`, display block.
  - `.input-campo`: fondo `#FFFFFF`, borde `1px solid #E5E5E5`, radio 8px, padding 12px (móvil 14px), 0.9rem. Foco: borde `2px solid #1F4E79`.
  - `.input-error`: borde `2px solid #D32F2F !important`.
  - `.casilla-terminos`: 0.9rem, flex. Enlace: `#1F4E79` (hover `#163A5C`).
  - `.boton-registro`: ancho 100%, fondo `#1F4E79`, texto `#FFFFFF`, radio 8px, padding `12px 24px` (móvil 16px), 1rem seminegrita (600). Hover: fondo `#163A5C`.
  - `.mensaje-exito`: fondo `#E8F5E9`, texto `#2E7D32`, borde izq `4px solid #2E7D32`, radio 8px, padding `12px 15px`, 0.9rem.
  - `.mensaje-excepcion`: fondo `#FFF3E0`, texto `#E65100`, borde izq `4px solid #E65100`, radio 8px, padding `12px 15px`, 0.9rem.
  - `.error-campo`: fondo `#FDECEA`, texto `#D32F2F`, borde izq `4px solid #D32F2F`, radio 8px, padding `12px 15px`, 0.9rem, display none.
  - `.enlace-secundario`: color `#666666`, 0.9rem, hover `#1F4E79`.
- **`ingreso.css`:**
  - Reutiliza `registro.css`.
  - `.boton-ingreso`: ancho 100%, fondo `#1F4E79`, texto `#FFFFFF`, radio 8px, padding `12px 24px`, 1rem seminegrita (600). Hover: fondo `#163A5C`.
- **`legal.css`:**
  - `.seccion-legal`: max-width 800px, padding `40px 20px` (móvil 20px 15px), color `#333333`.
  - `.seccion-legal h1`: 2.2rem, color `#333333` (móvil 1.8rem).
  - `.contenedor-imagen-legal img`: max-width 100%.
  - `.bloque-legal`: fondo `#FFFFFF`, borde `1px solid #E5E5E5`, radio 8px, padding 30px (móvil 20px), sombra `0 2px 8px rgba(0,0,0,0.05)`.
  - `.bloque-legal h2`: 1.4rem, `#333333`, borde inferior `2px solid #F0F0F0`, padding inferior 10px.
  - `.bloque-legal h3`: 1.15rem, `#333333`.
  - `.bloque-legal p`, `ul`, `ol`: color `#555555`, interlineado 1.7 / 1.6.
- **`preguntas.css`:**
  - `.seccion-faq`: max-width 800px, padding `2rem 0rem`.
  - `.seccion-faq h1`: 2.2rem, `#333333` (móvil 1.8rem).
  - `details`: fondo `#FFFFFF`, borde `1px solid #E5E5E5`, radio 8px, padding `15px 20px` (móvil 15px), transición `all 0.5s ease`. Hover: borde `#B3B3B3`, sombra `0 4px 12px rgba(0,0,0,0.05)`. Abierto: borde `#1F4E79`, fondo `#FAFAFA`.
  - `summary`: 1.1rem (móvil 1rem), `#333333`. Párrafos `#333333`, listas `#555555`.
- **`nosotros.css`:**
  - `.seccion-institucional`: max-width 800px, padding `40px 20px`, color `#333333`.
  - `.seccion-institucional h1`: 2.2rem, `#333333` (móvil 1.8rem).
  - `.contenedor-imagen-nosotros img`: max-width 100%, radio 12px, sombra `0 4px 12px rgba(0,0,0,0.1)`.
  - `.bloque-texto h2`: 1.4rem, `#333333`. Párrafos: 1rem.
  - `.mision-vision`: display flex, gap 30px (móvil 20px).
  - `.item-mv`: fondo `#F9F9F9` (excepción), padding 25px, radio 8px, borde izq `4px solid #333333` (móvil borde superior), sombra `0 2px 5px rgba(0,0,0,0.05)`.
- **`catalogo.css`** (CU-04; se carga después de `registro.css`, que aporta `.input-campo`, `.etiqueta-campo`, `.grupo-campo`, `.error-campo` y los mensajes `flash`):
  - `.contenedor-catalogo`, `.barra-titulo-catalogo`, `.titulo-catalogo` (2.2rem, móvil 1.8rem).
  - Botones: `.boton-primario` (`#1F4E79`, hover `#163A5C`), `.boton-secundario` (blanco, borde `#1F4E79`, hover `#E8EEF4`), `.boton-fila` (32px de alto, 0.85rem), `.boton-deshabilitado` y `[aria-disabled="true"]` (`#F0F0F0`/`#666666`). Alto táctil 44px en móvil.
  - Filtros: `.filtros-catalogo`, `.grupo-filtro`, `.acciones-filtros`.
  - Tabla: `.caja-tabla`, `.tabla-catalogo` (encabezado `#1F4E79`, cebra `#FFFFFF`/`#FAFAFA`), `.celda-centro`, `.celda-precio`, `.grupo-acciones` (112px), `.miniatura-portada` y `.sin-portada` (54x72px). En móvil la tabla pasa a tarjetas con `attr(data-label)`.
  - Estado y avisos: `.indicador-estado` con `.indicador-activo` (`#E8F5E9`/`#2E7D32`, ●) e `.indicador-inactivo` (`#EEEEEE`/`#666666`, ○), `.mensaje-vacio`, `.error-servidor`, `.aviso-archivo` (`#E65100`), `.ayuda-archivo`, `.archivo-actual`. Los bloques de error se ocultan con `:empty`; `.error-campo.error-campo-visible` anula el `display: none` de `registro.css`.
  - Ventana: `.ventana-plantilla` (560px, `margin: auto` para recuperar el centrado que quita el reseteo global), `::backdrop` `rgba(0,0,0,0.5)`, `.encabezado-ventana`, `.titulo-ventana` (1.4rem), `.cerrar-ventana`, `.acciones-ventana`.

### Colores por archivo CSS (verificado en las declaraciones el 2026-11-27)
- `base.css`: `#000000`, `#163A5C`, `#1F4E79`, `#333333`, `#666666`, `#E5E5E5`, `#F5F5F7`, `#FAFAFA`, `#FFFFFF`.
- `registro.css`: `#163A5C`, `#1F4E79`, `#2E7D32`, `#333333`, `#666666`, `#D32F2F`, `#E5E5E5`, `#E65100`, `#E8F5E9`, `#FDECEA`, `#FFF3E0`, `#FFFFFF`.
- `catalogo.css`: `#163A5C`, `#1F4E79`, `#2E7D32`, `#333333`, `#666666`, `#E5E5E5`, `#E65100`, `#E8EEF4`, `#E8F5E9`, `#EEEEEE`, `#F0F0F0`, `#F5F5F7`, `#FAFAFA`, `#FFFFFF`.
- `ingreso.css`: `#163A5C`, `#1F4E79`, `#FFFFFF`. · `tienda.css`: `#1F4E79`, `#333333`, `#E5E5E5`.
- `legal.css`: `#333333`, `#555555`, `#E5E5E5`, `#F0F0F0`, `#FFFFFF`. · `nosotros.css`: `#333333`, `#F9F9F9` (excepción, ver sección 15).
- `preguntas.css`: `#1F4E79`, `#333333`, `#555555`, `#B3B3B3`, `#E5E5E5`, `#FAFAFA`, `#FFFFFF`.

### Inventario de plantillas (`templates/`)
- **`base.html` (Layout maestro):**
  - **Bloques disponibles:** `titulo_pestana`, `estilos_adicionales`, `contenido`.
  - **CSS:** `css/base.css`. **JS:** `js/menu_usuario.js`.
  - **Estructura Encabezado:**
    - Logo (`.bloque-logo a` -> `url_for('inicio')`, imagen `img/logo/logo.svg`, texto `Legalis`).
    - Menú Visitante (`<nav class="menu-visitante">`): enlaces dinámicos Tienda, Preguntas Frecuentes, Quiénes Somos con clase condicional `activo`.
    - Zona de Acceso (`<div class="zona-acceso">`):
      - Si autenticado (`session.get('cliente_id')`): botón `<button id="boton-menu-usuario" class="icono-usuario">` y menú flotante `<div id="menu-desplegable-usuario" class="menu-desplegable">` con saludo `<span class="saludo-usuario">` y enlace `<a id="enlace-cerrar-sesion" class="enlace-menu-desplegable">`.
      - Si visitante (`{% else %}`): enlaces Registrarse e Ingresar.
    - **Adenda Incremento 4 (CU-04):** dentro del menú desplegable, el enlace «Gestionar catálogo» (`url_for('catalogo.listado')`) solo se dibuja si `session.get('rol') == 'ADMINISTRADOR'`.
  - **Contenedor Principal:** `<main class="seccion-principal">` que envuelve el bloque `contenido`.
  - **Pie de Página:** `<footer class="pie-pagina">` con `.contenedor-footer`, `.copyright`, `.enlaces-legales` (Políticas y Términos) y `.contacto-soporte`.
- **`index.html`:** extiende `base.html`, bloque `contenido`, CSS `css/tienda.css`. Contenedor: `.bienvenida`, `.contenedor-busqueda`.
- **`registro.html`:** extiende `base.html`, bloques `titulo_pestana`, `estilos_adicionales`, `contenido`. CSS `css/registro.css`, JS `js/registro_validaciones.js`. Contenedor: `<div class="contenedor-formulario">`.
- **`ingreso.html`:** extiende `base.html`, bloques `titulo_pestana`, `estilos_adicionales`, `contenido`. CSS `css/registro.css` y `css/ingreso.css`, JS `js/ingreso_validaciones.js`. Contenedor: `<div class="contenedor-formulario">`.
- **`preguntas.html`:** extiende `base.html`, bloques `titulo_pestana`, `estilos_adicionales`, `contenido`. CSS `css/preguntas.css`. Contenedor: `<section class="seccion-faq">`.
- **`nosotros.html`:** extiende `base.html`, bloques `titulo_pestana`, `estilos_adicionales`, `contenido`. CSS `css/nosotros.css`. Contenedor: `<section class="seccion-institucional">`.
- **`privacidad.html`:** extiende `base.html`, bloques `titulo_pestana`, `estilos_adicionales`, `contenido`. CSS `css/legal.css`. Contenedor: `<section class="seccion-legal">`.
- **`terminos.html`:** extiende `base.html`, bloques `titulo_pestana`, `estilos_adicionales`, `contenido`. CSS `css/legal.css`. Contenedor: `<section class="seccion-legal">`.
- **`gestionar_catalogo.html`** (CU-04, solo Administrador): extiende `base.html`, bloques `titulo_pestana`, `estilos_adicionales`, `contenido`. CSS `css/registro.css` y `css/catalogo.css`; JS `js/catalogo_ventana.js` y `js/catalogo_validaciones.js`. Contenedor: `<section class="contenedor-catalogo">`.
  - **Datos que recibe del Controlador** (`_preparar_pagina`): `plantillas`, `error_listado`, `filtros`, `hay_filtros`, `categorias`, `estados`, `popup` (`'nueva'`, `'editar'` o `None`), `datos`, `errores`, `aviso_archivo`, `edicion`.
  - **Partes:** barra de título con botón `#boton-nueva-plantilla`; zona de avisos (`flash` y `error_listado`); formulario de filtros por GET; tabla de ocho columnas o mensaje vacío (prioridad: error, vacío sin filtros, vacío con filtros, tabla); `<dialog id="ventana-plantilla">` con `<form id="formulario-plantilla">` (POST, `multipart/form-data`, `novalidate`; la acción es `catalogo.registrar` o `catalogo.guardar_edicion` según `popup`).
  - **Campos del formulario** (`name`): `nombre`, `version`, `categoria`, `estado`, `precio`, `descripcion`, `archivo_word`, `portada`; cada uno con su `#campo-*` y su párrafo `#error-*`. Además `#error-servidor`, `#aviso-archivo-word` y `#aviso-portada`. La ventana se abre sola si `popup` tiene valor (`data-abrir-al-cargar="si"`).

### Inventario de scripts (`static/js/`)
- **`menu_usuario.js`:**
  - Controla: botón `id="boton-menu-usuario"` y contenedor `id="menu-desplegable-usuario"`.
  - Funciones: controlador anónimo en `DOMContentLoaded` con listeners para `click` en botón (`toggle('abierto')`) y `click` global en `document` (`remove('abierto')`).
  - Clases manipuladas: alterna clase CSS `abierto` sobre `.menu-desplegable`.
- **`registro_validaciones.js`:**
  - Controla: formulario `id="formulario-registro"` e inputs `correo_electronico`, `confirmar_correo`, `contrasena`, `confirmar_contrasena`, `aceptacion_terminos`.
  - Funciones: `validarObligatorios()`, `validarFormatoCorreo()`, `validarCoincidencias()`, `validarSeguridadClave()`, `validarTerminos()`, `mostrarError(id, mensaje)`, `limpiarErrores()`.
  - Visualización de errores: aplica clase `input-error` al campo y muestra elemento contiguo `.error-campo` con mensaje (`display = 'block'`).
- **`ingreso_validaciones.js`:**
  - Controla: formulario `id="formulario-ingreso"` e input `correo_electronico`.
  - Funciones: `validarObligatorios()`, `validarFormatoCorreo()`, `mostrarError(id, mensaje)`, `limpiarErrores()`.
  - Visualización de errores: aplica clase `input-error` y muestra contenedor `.error-campo` correspondiente.
- **`catalogo_ventana.js`** (CU-04):
  - Controla: `<dialog id="ventana-plantilla">`, botón `#boton-nueva-plantilla`, formulario `#formulario-plantilla`, enlace `#enlace-cancelar` y campo `#campo-nombre`.
  - Funciones: `limpiarVentana()` (reset del formulario y vaciado de errores y avisos). Eventos: `DOMContentLoaded`, `click` del botón (limpia y abre con `showModal()`) y `cancel` del diálogo (tecla Escape: navega al `href` de «Cancelar»).
  - Abre sola la ventana si `dataset.abrirAlCargar === 'si'`.
- **`catalogo_validaciones.js`** (CU-04):
  - Controla: `#formulario-plantilla` y los ocho campos de la lista `CAMPOS` (`idControl`, `idError`, `validador`).
  - Funciones: `contarCaracteres`, `estaVacio`, `extensionDe`, ocho validadores (`validarNombre`, `validarVersion`, `validarCategoria`, `validarEstado`, `validarPrecio`, `validarDescripcion`, `validarArchivoWord`, `validarPortada`), `mostrarError`, `limpiarError`, `validarFormulario`. Mensajes `FA06` a `FA21`; límites iguales a los del Modelo.
  - Eventos: `submit` (cancela el envío si hay errores), `blur` y `change` (revalidan solo si el campo ya mostraba error) y `change` de los archivos (borra el aviso FA-22).
  - La validación definitiva sigue siendo la del Modelo; este script solo ayuda al usuario. Al editar, no elegir archivo no es error.

### Inventario de imágenes (`static/img/`)
`logo/logo.svg` (isotipo de Legalis), `nosotros/nosotros.png` (presentación institucional), `preguntas/preguntas.svg` (soporte y FAQ), `privacidad/privacidad.svg` (seguridad y privacidad), `terminos/terminos.svg` (acuerdos y términos), `tienda/lupa.svg` (búsqueda en la tienda). El catálogo no usa imágenes propias: muestra las portadas subidas (`static/plantillas/`).

### Checklist para crear una vista nueva
1. **Identificar propósito y permisos:** definir si la vista es pública o restringida por rol (añadir `requiere_sesion` o `requiere_rol` si aplica).
2. **Crear plantilla Jinja2:** ubicar el archivo en `templates/<nombre_vista>.html` y extender la base con `{% extends "base.html" %}`.
3. **Definir bloques Jinja estándar:** implementar `{% block titulo_pestana %}`, opcionalmente `{% block estilos_adicionales %}` y el contenedor principal en `{% block contenido %}`.
4. **Crear o enlazar hoja de estilo CSS:** si requiere estilos propios, crear `static/css/<nombre_vista>.css` e importarlo vía `url_for('static', filename='css/...')`; nunca alterar `base.css`.
5. **Reutilizar clases y tokens de diseño:** usar tarjeta blanca (`border: 1px solid #E5E5E5`, radio 8px, sombra leve), botones institucionales `.boton-*` (`#1F4E79`, hover `#163A5C`), tipografía en `rem` y espaciados flex estándar.
6. **Integrar mensajes del sistema:** incluir bloques de visualización para `get_flashed_messages(with_categories=true)` usando las clases `.mensaje-exito` o `.mensaje-excepcion` (la clase `.mensaje-error` no existe en las hojas CSS).
7. **Diseñar formulario y validación:** estructurar campos con `.grupo-campo`, `.etiqueta-campo`, `.input-campo` y contenedores para errores `.error-campo`.
8. **Crear script de validación JS (opcional):** crear `static/js/<nombre_vista>_validaciones.js` para validación de comodidad en cliente; aplicar clase `.input-error` y mostrar `.error-campo`.
9. **Implementar ruta en Controlador:** definir la función en `app.py` o Blueprint, invocando al Modelo para la validación de negocio y renderizando la plantilla.
10. **Probar visualización y responsivo:** validar en navegador en escritorio (1100px) y en móvil (<= 768px), ejecutando pruebas automáticas o manuales de la capa.

## 12. Estado del proyecto (actualizar solo al cerrar capa o incremento)

| Incremento | Estado | Notas |
|---|---|---|
| Inc. 1: base.css y base.html | Cerrado | Layout maestro responsivo, navegación visitante y menú desplegable de usuario |
| Inc. 2: Registrar usuario | Cerrado | CU-01: Modelo `Usuario` v1, `registro.html`, `registro.css`, `registro_validaciones.js` |
| Inc. 3: Iniciar sesión | Cerrado | CU-02: Adendas a `Usuario`, `ingreso.html`, `ingreso.css`, `ingreso_validaciones.js`, `menu_usuario.js` |
| Inc. 4: Gestionar catálogo (CU-04) | **Cerrado** | Modelo, Controlador y Vista elaborados; pruebas 67/67 OK y cierre el 2026-11-26; commit `91cea9e` en `master`, publicado en `origin/master` |
| ├─ Modelo (`plantilla.py`) | Cerrado | Encabezado en v1.2 (cambios de versión por comentarios) |
| ├─ Controlador (`catalogo.py`) | **Cerrado** 2026-10-31 | 67/67 pruebas OK; commit `24b8137` (publicado) |
| └─ Vista | **Cerrada** | `gestionar_catalogo.html`, `catalogo.css`, `catalogo_ventana.js`, `catalogo_validaciones.js` y adenda en `base.html` (menú, 03/11/2026). La Vista no tiene pruebas automáticas; se verifica en navegador |

**Comentarios en lenguaje sencillo (solo comentarios; el código no cambió):**
- **Revisados con el criterio de la sección 10 (2026-11-27):** `controllers/catalogo.py`, `logic/plantilla.py`, `database/` (`conexion.py`, `config.py`, `schema.sql`), `gestionar_catalogo.html`, `catalogo.css`, `catalogo_ventana.js`, `catalogo_validaciones.js`.
- **Comentados en 5 partes, sin revisar con ese criterio:** `app.py`, `auxiliares_controlador.py`.
- **Pendiente:** `logic/usuario.py`, `base.html`, `base.css`, `registro.css` y demás vistas y hojas de los incrementos 1 a 3, sus JS y `pruebas/probar_controlador_catalogo.py` (ya tiene las 5 partes, pero en lenguaje técnico).
- **Verificado el 2026-11-27:** los 9 archivos revisados tienen el mismo código que el commit `91cea9e` (comparación sin comentarios); `probar_controlador_catalogo`, 67/67 OK.
- **Por confirmar:** las definiciones de las decisiones de diseño (DD) se redactaron a partir del código; la claridad para un aprendiz requiere lectura humana.

**Historial:** `91cea9e` (Vista de gestionar catálogo, comentarios y documentación) publicado en `origin/master` el 2026-11-26; los comentarios y documentos del 2026-11-27 están en el commit `4eeeca8`, unido a `master` y publicado el 2026-11-27. Ver `git log`.

## 13. Cómo probar

```
python -m pruebas.probar_controlador_catalogo     # Desde la raíz; 67/67 OK el 2026-11-27
python -c "import app"                            # Importación y sintaxis (inicializa la base real)
python app.py                                     # Servidor de desarrollo Flask (puerto 5000 por defecto)
```
Usar el Python del ambiente virtual (`env_legal\Scripts\activate`, o `env_legal\Scripts\python.exe`); es posible que `python` no esté en la ruta general del equipo.
El script de pruebas usa una **copia temporal** de la base de datos y carpetas temporales aisladas; nunca toca los datos ni almacenes reales (caso CO-67 verificado).

## 14. Lecciones aprendidas (evitar repetir)

1. **No trabajar dentro de Google Drive:** la sincronización revierte archivos y deja residuos de pruebas. Ubicación de trabajo: `C:\Plataforma_Legal_Ag_IA`.
2. **Archivos desktop.ini y sincronización:** Google Drive para escritorio (modo copia de seguridad) genera archivos `desktop.ini` en las carpetas del proyecto. Nunca ejecutar `git add .`; agregar archivos por nombre. No versionar `.vscode/settings.json` ni `desktop.ini`. También aparecen **dentro de `.git`** y rompen `git fetch` (`bad object refs/.../desktop.ini`; 288 archivos el 2026-11-27, aún sin resolver): borrarlos de `.git` requiere autorización del instructor y detener la sincronización de la carpeta.
3. `flash(mensaje, categoria)`: el orden invertido se coló una vez y las pruebas lo disimularon; el script lee `(categoria, mensaje)` tal como Flask lo almacena.
4. No usar `git add .` (arrastra `.vscode/settings.json` y los `desktop.ini`); agregar archivos por nombre. Usar `git --no-pager` en CMD. `docs/` permanece ignorada.
5. Pruebas de sensibilidad (mutar a propósito y verificar que fallen) se hacen en copia o con restauración verificada (`fc /B`), nunca a mano sobre el original.
6. Una instrucción por línea en CMD; no encadenar comandos con «y».
7. Los aprendices usan VS Code y `git` por CMD; el instructor, Antigravity y GitHub Desktop.
8. Al reescribir solo comentarios, comparar el código antes y después quitando los comentarios y confirmar que sea idéntico (`.py`, `.sql` y `.js`: líneas de comentario; `.css` y `.html`: bloques `/* */` y `{# #}`). Además: `node --check` en los `.js`, las pruebas en los `.py` y, en `schema.sql`, crear las tablas en SQLite en memoria. Un control automático de términos no garantiza que la explicación sea clara.
9. `CREATE TABLE IF NOT EXISTS` no modifica una tabla que ya existe: un cambio en `schema.sql` (columna nueva) no llega a un `.db` anterior; hay que migrar o recrear la base (se pierden los datos).
10. Distinguir mayúsculas y minúsculas en letras con tilde en búsqueda y unicidad **no es un error**: lo exigen RN20 y RN46 (`COLLATE NOCASE` solo iguala letras sin tilde).
11. Antes de definir o citar una regla, consultar la Matriz de Requisitos: había comentarios que citaban una RN que no correspondía.

## 15. Mejoras conocidas fuera de alcance (no corregir sin orden)

- Clave secreta de sesión y credencial del administrador inicial están escritas en el código: mover a variables de entorno en un incremento futuro. **No copiarlas a documentos ni a este archivo.**
- Las rutas de `app.py` aún no están separadas en Blueprints (solo `catalogo`).
- `/recuperar` es una ruta reservada (el incremento de recuperación de acceso no se ha desarrollado) y hoy responde con `base.html`, no con una redirección.
- «Eliminar» plantilla está deshabilitado (botón y título «Disponible en el incremento de compras»); `index.html` aún no muestra las plantillas del catálogo a los clientes.
- `base.css`: `.saludo-usuario` usa `12.5px` (rompe la regla de rem) y su `font-weight` quedó en comentario; `.contenedor-footer` pasó a 0.7rem.
- `gestionar_catalogo.html` muestra el mismo aviso FA-22 en los campos Word y portada, aunque solo uno haya fallado.
- El ingreso distingue «correo no registrado» de «contraseña incorrecta»; eso permite saber qué correos tienen cuenta. Evaluar un mensaje único en un incremento futuro.
- `conexion.py` y `config.py` imprimen rutas en consola (útil para enseñanza; retirar en producción).
- `conexion.py`: dos mensajes de consola tienen errores de escritura («atual», «proyeto»).
- `conexion.py:_crear_administrador_interno` no revisa la respuesta de `registrar_usuario()`: puede anunciar éxito aunque el registro falle.
- No está comprobado que la tabla del catálogo en móvil (convertida en tarjetas) siga siendo reconocida como tabla por los lectores de pantalla.
- **Excepciones del tema en CSS cerrados (no copiar como estándar para vistas nuevas):**
  - `#F9F9F9` en `.item-mv` de `nosotros.css`: pendiente de unificar a `#FAFAFA`.
  - Sombras distintas de `0 2px 8px rgba(0,0,0,0.05)`: menú desplegable `0.08` (`base.css`); `.item-mv` `0 2px 5px rgba(0,0,0,0.05)` (`nosotros.css`); imagen de nosotros `0 4px 12px rgba(0,0,0,0.1)` (`nosotros.css`); `details:hover` `0 4px 12px rgba(0,0,0,0.05)` (`preguntas.css`); `.input-busqueda:focus` con alfa `0.5` (`tienda.css`).
  - Transiciones distintas del estándar `0.2s`: `0.3s` en `.input-busqueda` (`tienda.css`) y `0.5s` en `details` (`preguntas.css`).
  - Nota en comentarios de `tienda.css`: varios comentarios no coinciden con los valores reales (por ejemplo menciones a `#1d1d1f`, `#0066cc` o «10 % de opacidad»). Manda el valor de la declaración, no el comentario.

## 16. Cómo actualizar este archivo

Al cerrar una capa o incremento, el agente que lo cierre: (1) actualiza la sección 12; (2) agrega rutas (6), tablas (7), contratos (8-9) y estructura (5) nuevos; (3) agrega a la sección 11 solo componentes **nuevos** de diseño; (4) añade lecciones (14); (5) mantiene el archivo bajo ~450 líneas, condensando lo antiguo. Nunca elimine reglas de la sección 3 sin autorización del instructor.

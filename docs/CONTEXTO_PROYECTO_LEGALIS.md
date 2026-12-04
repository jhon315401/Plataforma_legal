# Contexto Maestro del Proyecto — Plataforma Legalis (PMV)

> **Propósito de este documento:** entregar a otro agente de IA (o colaborador técnico) una fotografía completa, verificada y sin ambigüedades del proyecto **Plataforma Legalis**, sus actores, su alcance real, su arquitectura, su estructura de archivos, sus rutas, su base de datos, sus contratos de código y sus reglas de trabajo.
>
> **Regla de oro:** si este documento (o `AGENTS.md`) y el código fuente llegan a contradecirse, **manda siempre el código fuente** y se debe informar la diferencia al instructor.
>
> **Nota de seguridad:** este documento **no incluye** claves secretas, contraseñas de administrador ni credenciales SMTP. Tampoco deben copiarse a ningún documento o prompt.
>
> **Estilo de redacción obligatorio del proyecto:** no tutear en comentarios, mensajes ni documentos (emplear «el aprendiz», «los aprendices», «usted»).

---

## 1. ¿En qué consiste el proyecto?

**Plataforma Legalis** es un Producto Mínimo Viable (PMV) de una **tienda web de plantillas jurídicas de acciones de tutela en formato Word (`.docx`)**, desarrollado como vehículo de formación del programa **Análisis y Desarrollo de Software (ADSO)** del **SENA**.

Cada archivo del proyecto se construye con un objetivo dual:
1. **Funcional:** ofrecer un catálogo administrable de plantillas jurídicas en Word, visible al público con búsqueda y filtros en tiempo real, detalle de cada documento, registro/autenticación de usuarios y recuperación de contraseña por correo electrónico.
2. **Pedagógico:** mantener un código limpio, en español, sin complejidad innecesaria y documentado en lenguaje sencillo para que un aprendiz principiante pueda comprenderlo.

### Alcance actual (verificado en código)

**Funcionalidades ya implementadas en código:**
- **Estructura base y navegación responsiva (Incremento 1):** plantilla maestra `base.html`, hoja `base.css`, menú de visitante, menú desplegable de usuario autenticado y páginas informativas (`/preguntas`, `/nosotros`, `/privacidad`, `/terminos`).
- **CU-01 Registrar cliente (Incremento 2):** formulario `/registro`, validaciones en cliente (JS) y definitivas en servidor (`Usuario`), cifrado de contraseña con Werkzeug y asignación obligatoria del rol `CLIENTE`.
- **CU-02 Iniciar y cerrar sesión (Incremento 3):** `/ingreso`, `/cerrar-sesion`, manejo de `session` y helpers de autorización (`requiere_sesion`, `requiere_rol`).
- **CU-04 Gestionar catálogo (Incremento 4):** módulo exclusivo para `ADMINISTRADOR` en Blueprint `/gestionar-catalogo/` para listar, filtrar, registrar, editar y activar/inactivar plantillas con subida de archivo `.docx` (en almacén privado) e imagen de portada (en `static/plantillas/`). Cuenta con 67 pruebas automáticas.
- **CU-003 Recuperar contraseña:** flujo completo en 3 etapas (`/recuperar`, `/recuperar/verificar`, `/recuperar/reenviar`, `/recuperar/nueva-contrasena`, `/recuperar/cancelar`) con códigos seguros de 6 dígitos, vigencia de 15 minutos, máximo 3 intentos fallidos y envío real mediante servidor SMTP.
- **CU-05 Página Principal (Incremento 5):** catálogo público en `/` que lista únicamente plantillas en estado `ACTIVO`, con búsqueda por nombre y filtro por categoría en tiempo real vía `/api/plantillas-activas`.
- **Página de Documento (Incremento 6):** vista de detalle `/plantilla/<id>` con ocultamiento de `archivo_word`, diferenciación por rol en servidor y verificación de compra previa de solo lectura (`/plantilla/<id>/verificar-compra`) sobre la tabla mínima `compras`, incluyendo retorno automático tras iniciar sesión.

**Funcionalidades que TODAVÍA NO existen (fuera de alcance actual):**
- Proceso real de pago / pasarela de pagos / registro de nuevas compras en la tabla `compras`.
- Descarga de los archivos Word (`.docx`) almacenados en `almacen_privado/plantillas_word/`.
- Eliminación física o lógica de plantillas (el botón «Eliminar» en el catálogo administrativo está deshabilitado a propósito con el aviso «Disponible en el incremento de compras»).
- Gestión administrativa de cuentas de usuarios (activar/inactivar clientes desde interfaz).

> **Advertencia de sincronización documental:** `AGENTS.md` y `README.md` reflejan oficialmente hasta el cierre del Incremento 4 (CU-04). Sin embargo, el código local ya integra los adendos de **CU-003 (Recuperar contraseña)**, **Incremento 5 (CU-05 Página Principal)** e **Incremento 6 (Página de Documento)**. Este documento refleja el estado **real del código**.

---

## 2. Actores que interactúan en el proyecto

Para evitar ambigüedades, se distinguen tres categorías de actores: **actores humanos del sistema (usuarios)**, **actores secundarios/externos (sistemas)** y **actores del equipo de desarrollo**.

### 2.1. Actores humanos del sistema (roles y permisos reales)

| Actor | Identificación en sesión (`session`) | Cómo obtiene el acceso | Qué puede hacer | Qué NO puede hacer |
|---|---|---|---|---|
| **Visitante** (Cliente no autenticado) | Sin `cliente_id` en sesión | Navegación libre | Ver `/` (catálogo activo), buscar/filtrar en tiempo real, ver páginas informativas (`/preguntas`, `/nosotros`, `/privacidad`, `/terminos`), ver detalle `/plantilla/<id>`, registrarse (`/registro`), iniciar sesión (`/ingreso`), recuperar contraseña (`/recuperar/*`). | No puede comprar ni verificar compra previa (al intentar `/comprar/<id>` o `/plantilla/<id>/verificar-compra` es redirigido a `/ingreso`; en este último caso se guarda `plantilla_pendiente_compra` para retornar automáticamente tras autenticarse). No puede acceder a `/gestionar-catalogo/*`. |
| **Cliente Autenticado** | `cliente_id` activo y `rol == 'CLIENTE'` | Se registra por `/registro` (el sistema fuerza `rol = 'CLIENTE'`) e inicia sesión en `/ingreso` | Todo lo del Visitante (excepto entrar a `/registro` o `/ingreso`, que lo redirigen a `/`), ver menú de usuario y cerrar sesión (`/cerrar-sesion`), usar `/comprar/<id>` y verificar compra previa en `/plantilla/<id>/verificar-compra` (recibiendo aviso de si ya adquirió o no la plantilla). | No ve «Gestionar catálogo» en el menú. Si intenta entrar a `/gestionar-catalogo/*`, `requiere_rol('ADMINISTRADOR')` lo envía a `/ingreso` y este, al ver sesión activa, lo redirige a `/`. |
| **Administrador** | `cliente_id` activo y `rol == 'ADMINISTRADOR'` | Cuenta inicial creada automáticamente en el arranque por `database/conexion.py` | Ver el enlace «Gestionar catálogo» en el menú desplegable de usuario; listar, filtrar, registrar, editar y activar/inactivar plantillas en `/gestionar-catalogo/*`; ver páginas públicas y el detalle de plantillas (`/plantilla/<id>`). | No puede comprar plantillas ni ejecutar verificación de compra previa: en `/plantilla/<id>` el servidor pasa `es_admin = True` para ocultar la acción de compra; si llama a `/plantilla/<id>/verificar-compra` es redirigido a `/` y si tenía `plantilla_pendiente_compra` al iniciar sesión se descarta. |

### 2.2. Actores secundarios / sistemas externos

| Actor secundario | Dónde se integra | Responsabilidad en el sistema |
|---|---|---|
| **Servidor SMTP externo** (`smtp.gmail.com:587`, TLS) | `logic/recuperacion.py` (`_enviar_correo_smtp`), configurado en `database/config.py` | Recibe la solicitud del Modelo `RecuperacionContrasena` y envía por correo electrónico el código de verificación de 6 dígitos en CU-003. Si el envío falla, el Modelo elimina el código recién creado para evitar registros huérfanos. |
| **Motor SQLite local** (`database/plataforma_legal.db`) | `database/conexion.py` y todos los modelos en `logic/` | Persistencia relacional de las tablas `usuarios`, `plantillas`, `codigo_recuperacion` y `compras`. Cada conexión habilita `PRAGMA foreign_keys = ON`. |
| **Sistema de archivos del servidor** | `database/config.py`, `controllers/catalogo.py`, `app.py` | Almacena de forma separada los documentos `.docx` en `almacen_privado/plantillas_word/` (fuera de `static/`, inaccesible vía URL) y las imágenes de portada en `static/plantillas/` (públicas). |

### 2.3. Actores del equipo de desarrollo (contexto SENA ADSO)

| Rol humano / IA | Responsabilidad |
|---|---|
| **Instructor líder (Boris)** | Toma las decisiones de alcance, aprueba cada capa/incremento antes de pasar al siguiente y autoriza cambios a reglas o dependencias. |
| **Aprendices ADSO** | Nivel inicial, ritmo lento; utilizan VS Code y Git por CMD. Todo el código y sus comentarios deben ser comprensibles para ellos. |
| **Agentes de IA** (Antigravity, Gemini, Claude, Perplexity) | Diseño, auditoría, generación de código y verificación técnica bajo las reglas estrictas de `AGENTS.md`. |

---

## 3. Stack tecnológico autorizado y prohibiciones

### Stack autorizado
- **Lenguaje y Framework:** Python 3 + Flask (`3.1.3` en `requirements.txt`).
- **Base de datos:** SQLite (`sqlite3` de la biblioteca estándar de Python).
- **Frontend:** HTML5, CSS3 puro y JavaScript vanilla (sin frameworks ni librerías externas).
- **Documentos:** Word (`.docx`) almacenados como archivos en disco.
- **Herramientas:** VS Code, Git, CMD, UML (Draw.io).

### Dependencias exactas (`requirements.txt`)
```text
blinker==1.9.0
click==8.3.1
colorama==0.4.6
Flask==3.1.3
itsdangerous==2.2.0
Jinja2==3.1.6
MarkupSafe==3.0.3
Werkzeug==3.1.6
```

### Prohibiciones estrictas
- **Prohibido instalar o usar:** Bootstrap, Tailwind, Django, React, Vue, jQuery, SQLAlchemy u otros ORMs, librerías de pago o cualquier paquete nuevo sin aprobación escrita del instructor.
- **Prohibido en SQL:** concatenación de cadenas para consultas. El 100 % de las consultas deben ser parametrizadas con `?`.
- **Prohibido el borrado físico** de usuarios o plantillas en operación normal (se emplea estado `ACTIVO` / `INACTIVO`).

---

## 4. Arquitectura (MVC por capas) y reglas inviolables

```text
Vista (templates/*.html + static/css|js)  ─►  Controlador (app.py, controllers/*.py)  ─►  Modelo (logic/*.py)  ─►  SQLite
```

| Capa | Ubicación | Qué SÍ hace | Qué NUNCA hace |
|---|---|---|---|
| **Modelo** | `logic/*.py` | Validaciones definitivas, reglas de negocio, consultas SQL parametrizadas (`?`), cifrado/verificación de contraseñas, envío SMTP, retorna tuplas `(bool, código/datos)` o diccionarios estructurados. | Importar Flask, usar `session`, emitir `flash`, generar HTML o leer `request`. |
| **Controlador** | `app.py`, `controllers/*.py`, `auxiliares_controlador.py` | Recibe la petición HTTP, valida sesión/rol (`requiere_sesion`/`requiere_rol`), lee `request.form`/`request.files`/`request.args`, delega al Modelo, gestiona guardado/compensación de archivos en disco, emite `flash(mensaje, categoria)`, responde con `redirect`, `render_template` o `jsonify`. | Escribir SQL directo o implementar validaciones de negocio definitivas que pertenecen al Modelo. |
| **Vista** | `templates/*.html`, `static/css/*.css`, `static/js/*.js` | Mostrar información con Jinja2 (`{% extends "base.html" %}`), formularios, estilos institucionales y validaciones de comodidad en JS del lado del navegador. | Lógica de negocio, consultas a datos o decisiones de seguridad. |

### Reglas inviolables de desarrollo
1. **No modificar capas ni incrementos cerrados directamente:** todo cambio sobre código ya cerrado debe ir encerrado como **adendo**:
   ```python
   # >>> INICIO ADENDO INCREMENTO N — descripción
   ...
   # <<< FIN ADENDO INCREMENTO N
   ```
2. **Entrega capa por capa:** orden MVC de adentro hacia afuera (`Modelo -> Controlador -> Vista`), con aprobación del instructor entre capas.
3. **Documentación en 5 partes:** cada elemento relevante se comenta con `Elemento`, `Comentario técnico`, `Función técnica`, `Rol arquitectónico` y `Diccionario` (en lenguaje simple, sin tuteo). En `catalogo.css` se usa `Propósito · Efecto · Resultado · Nota de diseño · Diccionario`.
4. **Cero complejidad innecesaria:** ante dos soluciones válidas, elegir la más simple y legible para un aprendiz principiante.
5. **Orden de `flash`:** siempre `flash(mensaje, categoria)` con categorías `'exito'` o `'excepcion'` (la clase `.mensaje-error` no existe en CSS; los errores de campo usan `.error-campo`).
6. **Toda tarea cierra con prueba:** ejecutar pruebas o comprobaciones reales y mostrar el resultado antes de dar algo por terminado.

---

## 5. Estructura completa del proyecto (verificada en disco)

Ruta local actual de trabajo: `c:\Plataforma_Legal` (en `AGENTS.md` figura históricamente como `C:\Plataforma_Legal_Ag_IA`).

```text
Plataforma_Legal/
├── .gitignore                          # Ignora *.db, env_legal/, __pycache__/, docs/, almacen_privado/, static/plantillas/
├── AGENTS.md                           # Guía oficial de arquitectura, reglas y diseño para agentes de IA (actualizada a Inc. 4)
├── README.md                           # Resumen general del proyecto e instrucciones de arranque
├── requirements.txt                    # Dependencias Python autorizadas
├── app.py                              # Punto de entrada Flask: rutas públicas, auth, CU-003, CU-05, Inc. 6 y registro de Blueprints
├── auxiliares_controlador.py           # Helpers de autorización: requiere_sesion() y requiere_rol(rol_requerido)
├── schema.sql                          # [Residuo en raíz] El archivo activo que usa conexion.py es database/schema.sql
│
├── almacen_privado/                    # [Ignorado por Git] Fuera de static/; inaccesible directamente por URL
│   └── plantillas_word/                # Archivos Word (.docx) subidos con nombre único (UUID)
│
├── controllers/                        # Controladores modulares (Blueprints)
│   ├── __init__.py
│   └── catalogo.py                     # Blueprint catalogo_bp (/gestionar-catalogo) — CU-04 Gestionar catálogo
│
├── database/                           # Configuración, conexión y esquema SQLite
│   ├── __init__.py
│   ├── config.py                       # Rutas absolutas (RUTA_BD, RUTA_SCHEMA, RUTA_WORD_PRIVADA, RUTA_PORTADAS) y config SMTP
│   ├── conexion.py                     # obtener_conexion() (con PRAGMA foreign_keys = ON), inicializar_bd() y admin inicial
│   ├── schema.sql                      # Esquema SQL activo: tablas usuarios, plantillas, codigo_recuperacion, compras
│   ├── plataforma_legal.db             # [Ignorado por Git] Base de datos SQLite local activa
│   └── Plataforma_legal,db             # [Archivo residual con coma en el nombre; no lo usa config.py]
│
├── logic/                              # Capa Modelo (reglas de negocio y acceso SQLite)
│   ├── __init__.py
│   ├── usuario.py                      # Clase Usuario (CU-01 Registro, CU-02 Ingreso)
│   ├── plantilla.py                    # Clase Plantilla (CU-04 Catálogo, CU-05 Tienda activa, Inc. 6 Detalle)
│   ├── recuperacion.py                 # Clase RecuperacionContrasena (CU-003 Recuperar contraseña + SMTP)
│   └── compra.py                       # Clase Compra (Inc. 6 Verificación de compra previa de solo lectura)
│
├── pruebas/                            # Pruebas automáticas aisladas (usan BD y carpetas temporales)
│   ├── __init__.py
│   └── probar_controlador_catalogo.py  # Suite de 67 casos de prueba (CO-01 a CO-67) para CU-04
│
├── static/                             # Recursos estáticos públicos servidos por Flask
│   ├── css/
│   │   ├── base.css                    # Layout maestro, encabezado, navegación, footer y menú desplegable (NO modificar)
│   │   ├── tienda.css                  # Estilos de la Página Principal (index.html)
│   │   ├── detalle.css                 # Estilos de la Página de Documento (detalle.html)
│   │   ├── registro.css                # Estilos de formularios, campos, errores y mensajes flash (reutilizado por otras vistas)
│   │   ├── ingreso.css                 # Estilos complementarios de ingreso.html
│   │   ├── recuperar.css               # Estilos de las pantallas de CU-003
│   │   ├── catalogo.css                # Estilos de gestionar_catalogo.html (tabla, filtros, diálogo modal)
│   │   ├── legal.css                   # Estilos de privacidad.html y terminos.html
│   │   ├── nosotros.css                # Estilos de nosotros.html
│   │   └── preguntas.css               # Estilos de preguntas.html (acordeón <details>)
│   ├── js/
│   │   ├── menu_usuario.js             # Alterna el menú desplegable del usuario autenticado
│   │   ├── menu_hamburguesa.js         # Comportamiento del menú móvil
│   │   ├── registro_validaciones.js    # Validaciones de comodidad del formulario de registro
│   │   ├── ingreso_validaciones.js     # Validaciones de comodidad del formulario de ingreso
│   │   ├── recuperar_validaciones.js   # Validaciones de comodidad de las etapas de recuperación (CU-003)
│   │   ├── tienda_filtros.js           # Filtrado en tiempo real vía fetch a /api/plantillas-activas (CU-05)
│   │   ├── catalogo_ventana.js         # Control del <dialog id="ventana-plantilla"> en CU-04
│   │   └── catalogo_validaciones.js    # Validaciones de comodidad de los 8 campos del catálogo (CU-04)
│   ├── img/                            # Imágenes institucionales y de apoyo
│   │   ├── logo/logo.svg
│   │   ├── nosotros/nosotros.png
│   │   ├── plantillas/                 # Imágenes de muestra (PLANTILLA 1.jpeg .. PLANTILLA 5.jpeg)
│   │   ├── preguntas/preguntas.svg
│   │   ├── privacidad/privacidad.svg
│   │   ├── terminos/terminos.svg
│   │   └── tienda/lupa.svg
│   └── plantillas/                     # [Ignorado por Git] Portadas reales subidas desde Gestionar catálogo (UUID)
│
├── templates/                          # Plantillas HTML Jinja2 (todas heredan de base.html)
│   ├── base.html                       # Layout maestro (bloques: titulo_pestana, estilos_adicionales, contenido)
│   ├── index.html                      # Página Principal — catálogo público activo con búsqueda y filtros (CU-05)
│   ├── detalle.html                    # Página de Documento — detalle de plantilla y verificación de compra (Inc. 6)
│   ├── registro.html                   # Formulario de registro de cliente (CU-01)
│   ├── ingreso.html                    # Formulario de inicio de sesión (CU-02)
│   ├── recuperar.html                  # CU-003 Etapa 1: solicitud de correo registrado
│   ├── verificar_codigo.html           # CU-003 Etapa 2: verificación y reenvío de código de 6 dígitos
│   ├── nueva_contrasena.html           # CU-003 Etapa 3: definición de nueva contraseña
│   ├── gestionar_catalogo.html         # Panel administrativo del catálogo (CU-04, solo Administrador)
│   ├── preguntas.html                  # Preguntas frecuentes
│   ├── nosotros.html                   # Quiénes somos
│   ├── privacidad.html                 # Política de privacidad
│   └── terminos.html                   # Términos y condiciones
│
├── docs/                               # [Ignorado por Git] Documentación funcional, diagramas UML, matrices y guías
│   ├── CONTEXTO_PROYECTO_LEGALIS.md    # Este documento de contexto maestro
│   ├── paleta_colores_y_estilos.md     # Guía visual de referencia
│   ├── Gestionar Catalogo/             # Artefactos de análisis, diseño, diagramas .drawio y archivos de prueba de CU-04
│   ├── Pagina Principal/               # Matriz de requisitos, CU-05, diagramas y diseño de interfaz
│   ├── pagina de documento/            # Matriz de requisitos, CU, diagramas, informes de prompts y pruebas (Inc. 6)
│   ├── Recuperar cuenta/               # Matriz de requisitos, CU-003 y diagramas
│   └── Reemplazar/                     # Copias de trabajo/respaldo locales (no forman parte de la app activa)
│
└── env_legal/                          # [Ignorado por Git] Ambiente virtual Python local
```

---

## 6. Mapa completo de rutas HTTP y manejo de sesión

### 6.1. Rutas vigentes (verificadas en `app.py` y `controllers/catalogo.py`)

| Ruta | Métodos | Archivo y función | Acceso | Propósito |
|---|---|---|---|---|
| `/` | `GET` | `app.py:inicio` | Público | Página Principal (CU-05): lista plantillas activas con búsqueda y categorías. |
| `/api/plantillas-activas` | `GET` | `app.py:api_plantillas_activas` | Público | Endpoint JSON (`?nombre=&categoria=`) para filtrado en vivo en `/`. |
| `/comprar/<id_texto>` | `GET` | `app.py:comprar_plantilla` | Usuario con sesión | Valida sesión, ID y disponibilidad (`ACTIVO`); redirige a `/plantilla/<id>` (o a `/ingreso` sin sesión). |
| `/plantilla/<id_texto>` | `GET` | `app.py:detalle_plantilla` | Público (diferenciado por rol) | Página de Documento (Inc. 6): muestra detalle de plantilla activa, oculta `archivo_word`, oculta compra si es `ADMINISTRADOR`. |
| `/plantilla/<id_texto>/verificar-compra` | `GET`, `POST` | `app.py:verificar_compra_plantilla` | Solo `CLIENTE` | Verifica en `compras` si el cliente ya adquirió la plantilla. Sin sesión guarda `plantilla_pendiente_compra` y envía a `/ingreso`. |
| `/registro` | `GET`, `POST` | `app.py:registro` | Solo Visitante | Registro de nuevos clientes (`rol = 'CLIENTE'`). |
| `/ingreso` | `GET`, `POST` | `app.py:ingreso` | Solo Visitante | Autenticación; si existe `plantilla_pendiente_compra` y el usuario es `CLIENTE`, retorna a verificar compra. |
| `/cerrar-sesion` | `GET` | `app.py:cerrar_sesion` | Usuario con sesión | Ejecuta `session.clear()` y redirige a `/`. |
| `/recuperar` | `GET`, `POST` | `app.py:recuperar` | Público | CU-003 Etapa 1: valida correo, genera código de 6 dígitos y envía por SMTP. |
| `/recuperar/verificar` | `GET`, `POST` | `app.py:verificar_codigo` | Con sesión temporal `rec_id_usuario` | CU-003 Etapa 2: valida el código (vigencia 15 min, máx. 3 intentos, uso único). |
| `/recuperar/reenviar` | `POST` | `app.py:reenviar_codigo` | Con sesión temporal `rec_id_usuario` | CU-003: invalida código anterior y envía uno nuevo por SMTP. |
| `/recuperar/nueva-contrasena` | `GET`, `POST` | `app.py:nueva_contrasena` | Con `rec_id_usuario` y `rec_codigo_verificado` | CU-003 Etapa 3: valida nueva clave y actualiza contraseña + inactiva código en transacción única. |
| `/recuperar/cancelar` | `GET`, `POST` | `app.py:cancelar_recuperacion` | Público | CU-003: invalida códigos vigentes, limpia sesión temporal y redirige a `/ingreso`. |
| `/preguntas` | `GET` | `app.py:preguntas` | Público | Preguntas frecuentes (`preguntas.html`). |
| `/nosotros` | `GET` | `app.py:nosotros` | Público | Quiénes somos (`nosotros.html`). |
| `/privacidad` | `GET` | `app.py:privacidad` | Público | Política de privacidad (`privacidad.html`). |
| `/terminos` | `GET` | `app.py:terminos` | Público | Términos y condiciones (`terminos.html`). |
| `/gestionar-catalogo/` | `GET` | `controllers/catalogo.py:listado` | Solo `ADMINISTRADOR` | Listado administrativo de plantillas con filtros (nombre, categoría, estado). |
| `/gestionar-catalogo/registrar` | `POST` | `controllers/catalogo.py:registrar` | Solo `ADMINISTRADOR` | Registra nueva plantilla con archivos Word y portada (con compensación si falla la BD). |
| `/gestionar-catalogo/editar/<id_texto>` | `GET` | `controllers/catalogo.py:abrir_edicion` | Solo `ADMINISTRADOR` | Abre la ventana modal cargada con los datos de una plantilla para editar. |
| `/gestionar-catalogo/editar/<id_texto>/guardar` | `POST` | `controllers/catalogo.py:guardar_edicion` | Solo `ADMINISTRADOR` | Guarda cambios de plantilla y reemplaza archivos solo tras confirmar en BD. |
| `/gestionar-catalogo/estado/<id_texto>` | `POST` | `controllers/catalogo.py:cambiar_estado` | Solo `ADMINISTRADOR` | Alterna el estado entre `ACTIVO` e `INACTIVO`. |

### 6.2. Claves utilizadas en `session`
- **Autenticación permanente de la sesión:** `cliente_id`, `cliente_nombre`, `rol` (`'CLIENTE'` o `'ADMINISTRADOR'`).
- **Flujo temporal CU-003 (Recuperar contraseña):** `rec_id_usuario`, `rec_correo_mostrado`, `rec_codigo_verificado` (se eliminan con `_limpiar_sesion_recuperacion()`).
- **Flujo temporal Incremento 6 (Página de Documento):** `plantilla_pendiente_compra` (ID entero para retornar desde `/ingreso`) y `verificacion_compra` (diccionario temporal `{plantilla_id, tipo, mensaje}` consumido con `session.pop`).

---

## 7. Base de datos (SQLite — `database/schema.sql`)

Cada conexión abierta por `database/conexion.py:obtener_conexion()` activa `PRAGMA foreign_keys = ON` y usa `sqlite3.Row`. Al arrancar `app.py`, `inicializar_bd()` ejecuta `database/schema.sql` (`CREATE TABLE IF NOT EXISTS`) y garantiza la existencia del usuario Administrador inicial.

> **Nota técnica:** `CREATE TABLE IF NOT EXISTS` no altera tablas existentes. Si se añade una columna nueva en `schema.sql`, se requiere migración manual o recreación del archivo `.db`.

### Tablas actuales (4)

1. **`usuarios`**
   - `id` (`INTEGER PRIMARY KEY AUTOINCREMENT`)
   - `nombre_completo` (`TEXT NOT NULL`)
   - `correo_electronico` (`TEXT NOT NULL UNIQUE`) — en registro e ingreso se normaliza en MAYÚSCULAS.
   - `contrasena_hash` (`TEXT NOT NULL`) — hash generado con Werkzeug.
   - `rol` (`TEXT NOT NULL DEFAULT 'CLIENTE'`) — `'CLIENTE'` o `'ADMINISTRADOR'`.
   - `estado` (`TEXT NOT NULL DEFAULT 'ACTIVO'`) — `'ACTIVO'` o `'INACTIVO'`.
   - `aceptacion_terminos` (`INTEGER NOT NULL`) — `0` o `1`.

2. **`plantillas`**
   - `id` (`INTEGER PRIMARY KEY AUTOINCREMENT`)
   - `nombre` (`TEXT NOT NULL`)
   - `version` (`TEXT NOT NULL`)
   - `descripcion` (`TEXT NOT NULL`)
   - `categoria` (`TEXT NOT NULL`) — 6 categorías oficiales: `Salud`, `Educación`, `Laboral`, `Pensión`, `Derecho de petición`, `Habeas data`.
   - `precio` (`INTEGER NOT NULL`) — pesos colombianos enteros (`1` a `1.000.000`).
   - `estado` (`TEXT NOT NULL`) — sin default; `'ACTIVO'` o `'INACTIVO'`.
   - `archivo_word` (`TEXT NOT NULL`) — nombre único del `.docx` en `almacen_privado/plantillas_word/`.
   - `portada` (`TEXT NOT NULL`) — nombre único de la imagen en `static/plantillas/`.
   - `fecha_registro` (`TEXT NOT NULL DEFAULT (datetime('now','localtime'))`)
   - `registrado_por` (`INTEGER NOT NULL`)
   - **Restricciones:** `UNIQUE (nombre COLLATE NOCASE, version COLLATE NOCASE)` (tildes sí se distinguen por RN46) y `FOREIGN KEY (registrado_por) REFERENCES usuarios(id)`.

3. **`codigo_recuperacion`** (CU-003)
   - `id` (`INTEGER PRIMARY KEY AUTOINCREMENT`)
   - `id_usuario` (`INTEGER NOT NULL`)
   - `codigo` (`TEXT NOT NULL`) — 6 dígitos numéricos generados con `secrets`.
   - `fecha_creacion` (`TEXT NOT NULL`)
   - `fecha_expiracion` (`TEXT NOT NULL`) — creación + 15 minutos.
   - `usado` (`INTEGER NOT NULL DEFAULT 0`)
   - `intentos_fallidos` (`INTEGER NOT NULL DEFAULT 0`) — máximo 3.
   - `activo` (`INTEGER NOT NULL DEFAULT 1`)
   - **Restricción:** `FOREIGN KEY (id_usuario) REFERENCES usuarios(id)`.

4. **`compras`** (Incremento 6 — tabla mínima puente)
   - `id` (`INTEGER PRIMARY KEY AUTOINCREMENT`)
   - `usuario_id` (`INTEGER NOT NULL`)
   - `plantilla_id` (`INTEGER NOT NULL`)
   - **Restricciones:** `FOREIGN KEY (usuario_id) REFERENCES usuarios(id)` y `FOREIGN KEY (plantilla_id) REFERENCES plantillas(id)`.
   - *Nota:* hoy se usa únicamente en modo **solo lectura** para verificar compra previa; las columnas de pago/fecha/valor se definirán en el futuro incremento de compras.

---

## 8. Contratos de los módulos principales (Modelo y Controlador)

### `logic/usuario.py` — Clase `Usuario` (CU-01, CU-02)
- **Atributos:** `id`, `nombre_completo`, `correo_electronico`, `contrasena_plana`, `confirmar_correo`, `confirmar_contrasena`, `aceptacion_terminos`, `rol`.
- **Métodos:** `validar_obligatoriedad()`, `validar_formato_correo()`, `validar_coincidencia()`, `validar_long_contrasena()`, `validar_unicidad_correo()`, `registrar_usuario()`, `validar_campos_ingreso()`, `validar_contrasena()`, `verificar_estado_cuenta()`, `cargar_perfil()`.

### `logic/plantilla.py` — Clase `Plantilla` (CU-04, CU-05, Inc. 6)
- **Constantes:** `CATEGORIAS_VALIDAS`, `ESTADOS_VALIDOS`, `PRECIO_MAXIMO` (`1_000_000`), `LIMITE_WORD_BYTES` (`5 MB`), `LIMITE_PORTADA_BYTES` (`2 MB`), `EXTENSIONES_WORD` (`.docx`), `EXTENSIONES_PORTADA` (`.jpg`, `.jpeg`, `.png`), `ERROR_BD`, `DUPLICADA`, `NO_EXISTE`.
- **Métodos de instancia:** `limpiar_espacios()`, `validar_obligatoriedad_textos()`, `validar_obligatoriedad_listas()`, `validar_longitud_nombre()`, `validar_longitud_descripcion()`, `validar_formato_version()`, `validar_precio_digitos()`, `validar_precio_rango()`, `validar_categoria()`, `validar_estado()`, `validar_archivo_word()`, `validar_portada()`, `validar_unicidad(excluir_id)`, `validar_todo(es_edicion, archivo_word, portada)`, `registrar()`, `cargar_por_id(id_plantilla)`, `actualizar()`, `cambiar_estado()`.
- **Métodos estáticos:**
  - `listar(nombre="", categoria="", estado="")`: consulta administrativa completa (CU-04).
  - `listar_activas(nombre="", categoria="")`: consulta pública solo de plantillas `ACTIVO` ordenadas de más reciente a más antigua (CU-05).
  - `verificar_disponibilidad_compra(id_plantilla)`: verifica existencia y estado `ACTIVO` (CU-05).
  - `consultar_plantilla_por_id(id_plantilla)`: devuelve datos públicos de una plantilla activa o códigos de error (`INACTIVA`, `NO_EXISTE`, `ERROR_BD`) sin exponer `archivo_word` (Inc. 6).

### `logic/recuperacion.py` — Clase `RecuperacionContrasena` (CU-003)
- **Atributos:** `id_usuario`, `correo_electronico`, `codigo_ingresado`, `nueva_contrasena`, `confirmar_contrasena`.
- **Métodos:** `validar_formato_correo_recuperacion()`, `buscar_usuario_por_correo()`, `invalidar_codigos_anteriores()`, `generar_y_enviar_codigo(correo_destino)`, `_eliminar_codigo_por_id(id_codigo)`, `_enviar_correo_smtp(correo_destino, codigo)`, `verificar_codigo()`, `validar_nueva_contrasena()`, `actualizar_contrasena_transaccion()`.

### `logic/compra.py` — Clase `Compra` (Incremento 6)
- **Constantes:** `YA_ADQUIRIDA`, `NO_ADQUIRIDA`, `ERROR_BD`.
- **Método estático:** `verificar_compra_previa(usuario_id, plantilla_id)` — ejecuta `SELECT 1 FROM compras WHERE usuario_id = ? AND plantilla_id = ? LIMIT 1` y retorna `(True, YA_ADQUIRIDA | NO_ADQUIRIDA)` o `(False, ERROR_BD)`.

### `controllers/catalogo.py` — Blueprint `catalogo_bp` (CU-04)
- **Prefijo:** `/gestionar-catalogo`.
- **Seguridad:** todas sus 5 rutas inician con `requiere_rol('ADMINISTRADOR')` y aplican cabeceras anti-caché (`_sin_cache`).
- **Compensación de archivos:** si falla el `INSERT` en BD, elimina los archivos recién subidos; en edición, los archivos anteriores solo se borran tras confirmar el `UPDATE` en BD.

### `auxiliares_controlador.py`
- `requiere_sesion()`: si falta `session['cliente_id']`, redirige a `/ingreso`; si existe, retorna `None`.
- `requiere_rol(rol_requerido)`: exige sesión y que `session['rol'] == rol_requerido`; de lo contrario redirige a `/ingreso`.

---

## 9. Sistema de diseño visual (resumen normativo)

- **Fuente única:** `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji"`.
- **Unidades tipográficas:** usar siempre `rem` (raíz 16 px) en vistas nuevas.
- **Separación de estilos:** `base.css` define únicamente la estructura maestra y nunca se modifica; cada pantalla enlaza su hoja hija mediante `{% block estilos_adicionales %}`.
- **Paleta institucional oficial:**
  - Fondo página: `#F5F5F7` · Fondo tarjetas: `#FFFFFF` · Fondo secundario: `#FAFAFA`
  - Texto principal: `#333333` · Lectura extensa: `#555555` · Enlaces base: `#666666` · Oscuro hover: `#000000`
  - Bordes: `#E5E5E5` (suave), `#B3B3B3` (hover), `#F0F0F0` (separador interno)
  - Acento institucional: `#1F4E79` · Hover oscuro: `#163A5C` · Hover suave: `#E8EEF4` · Neutro inactivo: `#EEEEEE`
  - Estados: Error `#D32F2F` / `#FDECEA` · Éxito `#2E7D32` / `#E8F5E9` · Excepción `#E65100` / `#FFF3E0`

---

## 10. Ejecución, pruebas y precauciones operativas

### Ejecución local (desde la raíz `c:\Plataforma_Legal`)
1. Activar ambiente virtual: `env_legal\Scripts\activate` (o invocar `env_legal\Scripts\python.exe`).
2. Comprobar importación e inicialización de BD:
   ```cmd
   python -c "import app"
   ```
3. Ejecutar la suite automática del Controlador del catálogo (67 casos aislados, no toca la BD real):
   ```cmd
   python -m pruebas.probar_controlador_catalogo
   ```
4. Iniciar el servidor de desarrollo Flask (`http://127.0.0.1:5000`):
   ```cmd
   python app.py
   ```

### Precauciones operativas críticas
- **Git:** nunca ejecutar `git add .` (puede arrastrar archivos locales como `.vscode/settings.json` o `desktop.ini`); agregar siempre archivos por nombre explícito. La carpeta `docs/` está ignorada por Git.
- **Secretos:** `app.secret_key`, la credencial del administrador inicial y las credenciales SMTP están actualmente escritas en código (pendiente migrarlas a variables de entorno en un incremento futuro). **Nunca copiar sus valores a documentos ni prompts.**
- **Sincronización con Google Drive:** evitar trabajar dentro de carpetas sincronizadas por Google Drive porque genera archivos `desktop.ini` incluso dentro de `.git`.
- **Reglas de negocio (RN):** antes de citar o documentar una regla de negocio, verificar su número y redacción en la Matriz de Requisitos correspondiente dentro de `docs/`, nunca deducirla solo del código.

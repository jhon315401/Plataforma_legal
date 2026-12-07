# Contexto Maestro y Trazabilidad — Siguiente Incremento: Panel «Mis compras» del Cliente

> **Propósito de este documento:** entregar a otro agente de IA (o colaborador técnico) el contexto completo, verificado en código real y sin ambigüedades de **Plataforma Legalis (PMV)** tras completar el incremento **Comprar Documento**, para diseñar, documentar e implementar el siguiente incremento: **Panel de compras del cliente («Mis compras»)** con total trazabilidad y sin alucinaciones.
>
> **Regla de oro:** si este documento (o `AGENTS.md`) y el código fuente llegan a contradecirse, **manda siempre el código fuente** y se debe informar la diferencia al instructor.
>
> **Seguridad:** este documento **no contiene** claves secretas, contraseñas de administrador ni credenciales SMTP. Nunca copie credenciales a documentos ni prompts.
>
> **Estilo obligatorio:** no tutear en comentarios, mensajes ni documentos (emplear «el aprendiz», «los aprendices», «usted»).

---

## 1. ¿En qué consiste el proyecto y cuál es su estado real actual?

**Plataforma Legalis** es un Producto Mínimo Viable (PMV) de una **tienda web de plantillas jurídicas de acciones de tutela en formato Word (`.docx`)**, desarrollado como proyecto de formación del programa **Análisis y Desarrollo de Software (ADSO)** del **SENA**. Todo el código debe ser comprensible para un aprendiz principiante y documentado en lenguaje sencillo.

### Estado real verificado en código (hasta hoy)

| Incremento / Caso de Uso | Estado actual en código | Qué incluye |
|---|---|---|
| **Inc. 1:** Estructura base | Cerrado | `base.html`, `base.css`, navegación visitante, menú desplegable de usuario, menú móvil y páginas informativas (`/preguntas`, `/nosotros`, `/privacidad`, `/terminos`). |
| **Inc. 2:** CU-01 Registrar cliente | Cerrado | `/registro`, Modelo `Usuario` (`logic/usuario.py`), validaciones en Python y JS, rol forzado a `CLIENTE`. |
| **Inc. 3:** CU-02 Iniciar y cerrar sesión | Cerrado | `/ingreso`, `/cerrar-sesion`, `session`, helpers `requiere_sesion()` y `requiere_rol()` en `auxiliares_controlador.py`. |
| **Inc. 4:** CU-04 Gestionar catálogo | Cerrado (67/67 pruebas OK) | Blueprint `catalogo_bp` (`/gestionar-catalogo/*`), Modelo `Plantilla`, CRUD administrativo (sin eliminar), subida de `.docx` a almacén privado y portada a `static/plantillas/`. |
| **CU-003:** Recuperar contraseña | Implementado en código | 3 etapas (`/recuperar`, `/recuperar/verificar`, `/recuperar/reenviar`, `/recuperar/nueva-contrasena`, `/recuperar/cancelar`), tabla `codigo_recuperacion`, envío real SMTP. |
| **Inc. 5:** CU-05 Página Principal | Implementado en código | `/` con listado público solo de plantillas `ACTIVO`, búsqueda y filtro por categoría en tiempo real vía `/api/plantillas-activas`. |
| **Inc. 6:** Página de Documento | Implementado en código | `/plantilla/<id_texto>`, detalle sin exponer `archivo_word`, modo revisión para `ADMINISTRADOR`, botón «Comprar plantilla». |
| **Inc. 7:** Comprar Documento | **Recién implementado y probado** | Tabla `compras` con 4 columnas (`id`, `usuario_id`, `plantilla_id`, `resultado`), Modelo `Compra` (`logic/compra.py`), Blueprint `compra_bp` (`controllers/compra.py`), vistas `comprar_documento.html` y pantalla reservada `mis_compras.html`, CSS `comprar.css`, JS `comprar_validaciones.js` y adendos en `app.py` y `detalle.html`. |
| **Siguiente incremento:** **Panel «Mis compras» del Cliente** | **Por diseñar e implementar** | Consulta del historial propio del Cliente Autenticado y descarga controlada del archivo Word (`.docx`) de sus adquisiciones exitosas (`RN18`, `RN19`, `RN20` de Comprar Documento). |

### Qué todavía NO existe (fuera de alcance hasta hoy)
- Historial de compras del cliente y descarga de archivos `.docx` desde `almacen_privado/plantillas_word/` (**objetivo del siguiente incremento «Mis compras»**).
- Enlace visible «Mis compras» en el menú desplegable del cliente dentro de `templates/base.html` (actualmente solo existe «Gestionar catálogo» para `ADMINISTRADOR` y «Cerrar sesión»).
- Eliminación física o lógica de plantillas en el catálogo administrativo (el botón «Eliminar» permanece deshabilitado a propósito).
- Pasarela de pagos externa real (el PMV utiliza la simulación oficial de 3 resultados: `'ÉXITO'`, `'NO APROBADO'`, `'EXCEPCIÓN DEL SISTEMA'`).

---

## 2. Actores que interactúan en el proyecto (y su rol en «Mis compras»)

### 2.1. Actores humanos del sistema (roles y permisos reales en código)

| Actor | Identificación en `session` | Rol en el sistema general | Rol específico en el siguiente incremento («Mis compras») |
|---|---|---|---|
| **Cliente Autenticado** | `cliente_id` activo y `rol == 'CLIENTE'` | Se registra en `/registro` e inicia sesión en `/ingreso`. Explora `/`, consulta `/plantilla/<id>` y realiza compras en `/comprar-documento/<id>`. | **Actor Primario.** Accede a `/mis-compras` (desde su menú de usuario o redirigido desde Comprar Documento), visualiza los mensajes `flash` de resultado, consulta únicamente **sus propios registros** en `compras` (filtrados por `session['cliente_id']`) y descarga el archivo Word (`.docx`) únicamente de sus compras con resultado `'ÉXITO'`, conservando ese derecho aunque la plantilla pase luego a estado `INACTIVO` (`RN20`). |
| **Visitante** (Cliente no autenticado) | Sin `cliente_id` en sesión | Explora `/`, páginas informativas, detalle de plantillas, registro, ingreso y recuperación de contraseña. | **Actor Secundario.** No puede ver `/mis-compras` ni descargar ningún archivo `.docx`. Cualquier solicitud a `/mis-compras` o a una ruta de descarga es rechazada por `requiere_rol('CLIENTE')` y redirigida a `/ingreso` (CU-02). |
| **Administrador** | `cliente_id` activo y `rol == 'ADMINISTRADOR'` | Cuenta inicial creada automáticamente por `database/conexion.py`. Administra `/gestionar-catalogo/*` y ve `/plantilla/<id>` solo en modo de revisión. | **Actor Secundario.** No tiene acceso al panel «Mis compras» del cliente (`requiere_rol('CLIENTE')` lo rechaza). Cuando el Administrador inactiva una plantilla en CU-04 (`estado = 'INACTIVO'`), los registros `'ÉXITO'` previos en `compras` no se alteran ni se eliminan y el Cliente conserva el derecho de consulta y descarga (`RN20`). |

### 2.2. Actores secundarios / sistemas externos

| Actor secundario | Ubicación / Integración | Responsabilidad (incluyendo «Mis compras») |
|---|---|---|
| **Sistema (Plataforma Legalis)** | `app.py`, `controllers/*.py`, `logic/*.py` | **Actor automatizado.** Exige sesión activa y rol `CLIENTE` en cada petición, filtra siempre por `session['cliente_id']` (nunca confía en un `usuario_id` enviado desde el navegador), comprueba que la compra pertenezca al cliente y tenga `resultado = 'ÉXITO'` antes de entregar el `.docx`, y oculta detalles técnicos ante fallos. |
| **Motor SQLite local** | `database/plataforma_legal.db` vía `database/conexion.py` | Almacena `usuarios`, `plantillas`, `codigo_recuperacion` y `compras`. Cada conexión activa `PRAGMA foreign_keys = ON` y `sqlite3.Row`. |
| **Almacén privado de archivos Word** | `RUTA_WORD_PRIVADA` (`almacen_privado/plantillas_word/` en `database/config.py`) | Aloja los archivos `.docx` fuera de `static/`, inaccesibles directamente por URL. En «Mis compras», el Controlador leerá el nombre del archivo desde el Modelo, aplicará `os.path.basename()` y lo entregará mediante respuesta controlada de Flask (`send_from_directory` / `send_file` como adjunto) solo tras validar propiedad y resultado `'ÉXITO'`. |
| **Servidor SMTP externo** | `logic/recuperacion.py` + `database/config.py` | Envía códigos de 6 dígitos en CU-003 (no interviene en «Mis compras»). |

### 2.3. Actores del equipo de desarrollo (contexto SENA ADSO)
- **Instructor líder (Boris):** define alcance, valida requisitos y aprueba cada capa (`Modelo → Controlador → Vista`) antes de pasar a la siguiente.
- **Aprendices ADSO:** nivel inicial, ritmo lento; trabajan con VS Code y Git por CMD. Todo código debe ser simple y comentado en 5 partes.
- **Agentes de IA:** diseñan, auditan, generan código y prueban sin alucinar y respetando `AGENTS.md`.

---

## 3. Stack autorizado, arquitectura MVC y reglas inviolables

### Stack autorizado (`requirements.txt`)
- Python 3 + **Flask 3.1.3**, **Werkzeug 3.1.6**, **Jinja2 3.1.6**, `blinker==1.9.0`, `click==8.3.1`, `colorama==0.4.6`, `itsdangerous==2.2.0`, `MarkupSafe==3.0.3`.
- SQLite (`sqlite3` estándar), HTML5, CSS3 puro, JavaScript vanilla, Word (`.docx`), Git, Draw.io.
- **Prohibido:** Bootstrap, Tailwind, Django, React, Vue, jQuery, ORMs o librerías nuevas sin aprobación escrita del instructor.

### Arquitectura MVC estricta
```text
Vista (templates/*.html + static/css|js)  ─►  Controlador (app.py, controllers/*.py)  ─►  Modelo (logic/*.py)  ─►  SQLite
```
- **Modelo (`logic/`):** reglas de negocio, validaciones definitivas, SQL 100 % parametrizado (`?`), retorna `(bool, codigo_o_datos)`. **Nunca** importa Flask, `session`, `flash` ni HTML.
- **Controlador (`controllers/`, `app.py`):** exige sesión/rol (`requiere_rol('CLIENTE')`), lee petición, delega al Modelo, entrega descargas controladas de archivos, emite `flash(mensaje, categoria)` en ese orden exacto y responde con `redirect` o `render_template`. **Nunca** escribe SQL directo.
- **Vista (`templates/`, `static/`):** hereda `base.html`, enlaza `registro.css` + hoja propia sin modificar `base.css`, usa JS vanilla solo para comodidad.

### Reglas inviolables
1. **No modificar capas ni incrementos cerrados directamente:** todo ajuste sobre archivos ya existentes se encierra como **adendo**:
   ```python
   # >>> INICIO ADENDO INCREMENTO MIS COMPRAS — descripción
   ...
   # <<< FIN ADENDO INCREMENTO MIS COMPRAS
   ```
2. **Entrega capa por capa:** `Modelo → Controlador → Vista`, con aprobación del instructor entre capas.
3. **Documentación pedagógica en 5 partes (sin tuteo):** `Elemento`, `Comentario técnico`, `Función técnica`, `Rol arquitectónico` y `Diccionario` (en CSS: `Propósito`, `Efecto`, `Resultado`, `Nota de diseño`, `Diccionario`).
4. **Cero complejidad innecesaria** y **no ser complaciente** (señalar inconsistencias entre documentos y código).
5. **Toda tarea cierra con pruebas ejecutadas y verificadas** (incluyendo la suite de regresión `python -m pruebas.probar_controlador_catalogo` → 67/67 OK).

---

## 4. Estructura actual completa del proyecto (verificada en disco)

```text
c:\Plataforma_Legal\
├── .gitignore                          # Ignora *.db, env_legal/, __pycache__/, docs/, almacen_privado/, static/plantillas/
├── AGENTS.md                           # Guía oficial de arquitectura y reglas para agentes de IA
├── README.md                           # Instrucciones generales del proyecto
├── requirements.txt                    # Dependencias autorizadas
├── app.py                              # Punto de entrada Flask: auth, públicas, CU-003, CU-05, Inc. 6, ruta reservada /mis-compras y Blueprints
├── auxiliares_controlador.py           # Helpers: requiere_sesion() y requiere_rol(rol_requerido) (NO son decoradores; se llaman dentro de la ruta)
│
├── almacen_privado/                    # [Ignorado por Git] Fuera de static/; protegido del navegador
│   └── plantillas_word/                # Archivos Word (.docx) reales nombrados por UUID (referenciados en plantillas.archivo_word)
│
├── controllers/
│   ├── __init__.py
│   ├── catalogo.py                     # Blueprint catalogo_bp (/gestionar-catalogo) — CU-04 (solo ADMINISTRADOR)
│   └── compra.py                       # Blueprint compra_bp (/comprar-documento/<id_texto>) — Comprar Documento (solo CLIENTE)
│
├── database/
│   ├── __init__.py
│   ├── config.py                       # RUTA_BD, RUTA_SCHEMA, CARPETA_RAIZ, RUTA_WORD_PRIVADA, RUTA_PORTADAS y config SMTP
│   ├── conexion.py                     # obtener_conexion() (PRAGMA foreign_keys = ON), inicializar_bd() + migración segura de compras.resultado
│   ├── schema.sql                      # Esquema SQL activo: usuarios, plantillas, codigo_recuperacion, compras
│   └── plataforma_legal.db             # [Ignorado por Git] Base de datos SQLite local activa
│
├── logic/
│   ├── __init__.py
│   ├── usuario.py                      # Clase Usuario (CU-01, CU-02)
│   ├── plantilla.py                    # Clase Plantilla (CU-04, CU-05, Inc. 6)
│   ├── recuperacion.py                 # Clase RecuperacionContrasena (CU-003)
│   └── compra.py                       # Clase Compra (Inc. 6 + Comprar Documento: validar_resultado_simulacion, verificar_compra_previa, tiene_compra_exitosa, registrar_compra)
│
├── pruebas/
│   ├── __init__.py
│   └── probar_controlador_catalogo.py  # Suite aislada de 67 casos (CO-01 a CO-67) — regresión obligatoria
│
├── static/
│   ├── css/                            # base.css, tienda.css, detalle.css, registro.css, ingreso.css, recuperar.css, catalogo.css, comprar.css, legal.css, nosotros.css, preguntas.css
│   ├── js/                             # menu_usuario.js, menu_hamburguesa.js, registro_validaciones.js, ingreso_validaciones.js, recuperar_validaciones.js, tienda_filtros.js, catalogo_ventana.js, catalogo_validaciones.js, comprar_validaciones.js
│   ├── img/                            # logo/logo.svg, nosotros/, preguntas/, privacidad/, terminos/, tienda/lupa.svg
│   └── plantillas/                     # [Ignorado por Git] Portadas públicas subidas desde CU-04
│
├── templates/
│   ├── base.html                       # Layout maestro (bloques: titulo_pestana, estilos_adicionales, contenido)
│   ├── index.html                      # Página Principal (CU-05)
│   ├── detalle.html                    # Página de Documento (Inc. 6 + adendo Comprar Documento)
│   ├── comprar_documento.html          # Resumen de compra y simulación (Comprar Documento)
│   ├── mis_compras.html                # Pantalla reservada actual de /mis-compras (muestra mensajes flash; base para el siguiente incremento)
│   ├── registro.html, ingreso.html, recuperar.html, verificar_codigo.html, nueva_contrasena.html
│   ├── gestionar_catalogo.html
│   └── preguntas.html, nosotros.html, privacidad.html, terminos.html
│
└── docs/                               # [Ignorado por Git] Documentación funcional, UML y guías por incremento
```

---

## 5. Base de datos real actual (`database/schema.sql`)

Todas las conexiones abiertas por `database/conexion.py:obtener_conexion()` activan `PRAGMA foreign_keys = ON` y `sqlite3.Row`.

### Tablas vigentes (4)
1. **`usuarios`:** `id` (PK), `nombre_completo`, `correo_electronico` (UNIQUE), `contrasena_hash`, `rol` (`'CLIENTE'` | `'ADMINISTRADOR'`), `estado` (`'ACTIVO'` | `'INACTIVO'`), `aceptacion_terminos` (`0` | `1`).
2. **`plantillas`:** `id` (PK), `nombre`, `version`, `descripcion`, `categoria` (6 oficiales), `precio` (INTEGER COP), `estado` (`'ACTIVO'` | `'INACTIVO'`), `archivo_word` (nombre único en `RUTA_WORD_PRIVADA`), `portada` (nombre único en `RUTA_PORTADAS`), `fecha_registro`, `registrado_por` (FK → `usuarios(id)`). Restricción: `UNIQUE (nombre COLLATE NOCASE, version COLLATE NOCASE)`.
3. **`codigo_recuperacion` (CU-003):** `id` (PK), `id_usuario` (FK → `usuarios(id)`), `codigo`, `fecha_creacion`, `fecha_expiracion`, `usado`, `intentos_fallidos`, `activo`.
4. **`compras` (formalizada en Comprar Documento — 4 columnas exactas):**
   - `id INTEGER PRIMARY KEY AUTOINCREMENT`
   - `usuario_id INTEGER NOT NULL` (`FOREIGN KEY (usuario_id) REFERENCES usuarios(id)`)
   - `plantilla_id INTEGER NOT NULL` (`FOREIGN KEY (plantilla_id) REFERENCES plantillas(id)`)
   - `resultado TEXT NOT NULL` — valores oficiales: `'ÉXITO'`, `'NO APROBADO'`, `'EXCEPCIÓN DEL SISTEMA'`.

> **Regla técnica de migración (`RN22` / Lección 9 de `AGENTS.md`):** `CREATE TABLE IF NOT EXISTS` no agrega columnas a una tabla que ya existe en `plataforma_legal.db`. Si la Matriz de Requisitos de «Mis compras» llegara a aprobar una columna adicional (por ejemplo, `fecha_compra`), deberá agregarse en `database/schema.sql` **y** mediante migración segura (`PRAGMA table_info(compras)` + `ALTER TABLE compras ADD COLUMN ...`) en `database/conexion.py`, tal como ya se hizo para `compras.resultado`. Si no se aprueba ninguna columna nueva, **no inventar ninguna**.

---

## 6. Rutas vigentes relevantes y contratos existentes

| Ruta | Métodos | Ubicación | Acceso | Uso actual |
|---|---|---|---|---|
| `/` | `GET` | `app.py:inicio` | Público | Catálogo de plantillas `ACTIVO`. |
| `/plantilla/<id_texto>` | `GET` | `app.py:detalle_plantilla` | Público (diferenciado por rol) | Detalle de plantilla; calcula `ya_adquirida` para `CLIENTE` y deshabilita «Comprar plantilla» si ya tiene `'ÉXITO'`. |
| `/comprar-documento/<id_texto>` | `GET`, `POST` | `controllers/compra.py:comprar_documento` | Solo `CLIENTE` | Resumen de compra y simulación de 3 resultados; al registrar redirige por PRG a `url_for('mis_compras')`. |
| `/mis-compras` | `GET` | `app.py:mis_compras` | Solo `CLIENTE` | **Ruta reservada actual:** valida `requiere_rol('CLIENTE')` y renderiza `templates/mis_compras.html` mostrando los mensajes `flash`. |
| `/gestionar-catalogo/*` | `GET`, `POST` | `controllers/catalogo.py` | Solo `ADMINISTRADOR` | Administración de plantillas (incluye cambio de estado `ACTIVO` ↔ `INACTIVO`). |

### Contratos clave en `logic/compra.py` (clase `Compra`)
- Constantes: `YA_ADQUIRIDA`, `NO_ADQUIRIDA`, `ERROR_BD`, `ERROR_BD_PLANTILLA`, `RESULTADO_EXITO = "ÉXITO"`, `RESULTADO_NO_APROBADO = "NO APROBADO"`, `RESULTADO_EXCEPCION = "EXCEPCIÓN DEL SISTEMA"`, `RESULTADOS_PERMITIDOS`, `RESULTADO_INVALIDO`, `NO_EXISTE`, `INACTIVA`.
- Métodos estáticos existentes:
  - `verificar_compra_previa(usuario_id, plantilla_id)` → `(True, YA_ADQUIRIDA | NO_ADQUIRIDA)` o `(False, ERROR_BD)`.
  - `tiene_compra_exitosa(usuario_id, plantilla_id)` → `(True, True | False)` o `(False, ERROR_BD)`.
  - `validar_resultado_simulacion(resultado)` → `(True, resultado)` o `(False, RESULTADO_INVALIDO)`.
  - `registrar_compra(usuario_id, plantilla_id, resultado)` → `(True, resultado)` o `(False, codigo)`.

### Claves activas en `session`
- `cliente_id`, `cliente_nombre`, `rol` (`'CLIENTE'` o `'ADMINISTRADOR'`).
- `plantilla_pendiente_compra` (retorno desde CU-02 a Página de Documento).
- `rec_id_usuario`, `rec_correo_mostrado`, `rec_codigo_verificado` (CU-003).

---

## 7. Continuidad y trazabilidad para el incremento «Panel Mis compras del Cliente»

### 7.1. Requisitos heredados obligatorios desde Comprar Documento (`RN18`, `RN19`, `RN20`)
1. **Recepción de redirección (`RN18`):** `/mis-compras` sigue siendo el destino de la redirección Post-Redirect-Get al finalizar Comprar Documento; los mensajes `flash` (`MSJ-FP-01` en `.mensaje-exito`, `MSJ-FA-11` y `MSJ-FA-12` en `.mensaje-excepcion`) deben permanecer visibles en la parte superior sin desplazarse.
2. **Aislamiento de propiedad (`RN07` / seguridad):** el Cliente Autenticado solo puede consultar **sus propias compras** y descargar archivos únicamente de sus propias compras con `resultado = 'ÉXITO'`, leyendo siempre `usuario_id = session.get('cliente_id')` en el servidor. Nunca confiar en un ID de usuario recibido por URL o formulario.
3. **Protección del archivo Word (`RN19`):** los archivos `.docx` permanecen en `almacen_privado/plantillas_word/` (`RUTA_WORD_PRIVADA`). La descarga debe hacerse a través de una ruta controlada de Flask que:
   - Exija `requiere_rol('CLIENTE')`.
   - Valide que el ID solicitado sea entero positivo.
   - Verifique en el Modelo que exista una compra con `compras.usuario_id = session['cliente_id']` y `compras.resultado = 'ÉXITO'` asociada a esa plantilla/compra.
   - Aplique `os.path.basename()` sobre `plantillas.archivo_word`, compruebe existencia física en `RUTA_WORD_PRIVADA` y entregue el archivo como descarga (`as_attachment=True`) sin exponer rutas internas del servidor.
4. **Derecho permanente ante inactivación (`RN20`):** la consulta `JOIN` entre `compras` y `plantillas` **NO debe filtrar por `plantillas.estado = 'ACTIVO'`**. Si una plantilla comprada exitosamente pasó después a `INACTIVO`, el cliente debe seguir viéndola en «Mis compras» y poder descargar su `.docx`.
5. **Control de acceso por rol:** `Visitante` y `ADMINISTRADOR` son rechazados por `requiere_rol('CLIENTE')` tanto en el listado `/mis-compras` como en la ruta de descarga.

### 7.2. Puntos que se deben confirmar en la Matriz de Requisitos (NO alucinar ni asumir)
Antes de escribir código del incremento **«Mis compras»**, se deben definir explícitamente con el instructor en la Matriz de Requisitos y el Caso de Uso:
1. **Alcance del listado:** ¿se listan únicamente las compras con resultado `'ÉXITO'` o los 3 resultados (`'ÉXITO'`, `'NO APROBADO'`, `'EXCEPCIÓN DEL SISTEMA'`) mostrando el botón «Descargar Word» solo en las de `'ÉXITO'`? *(Nota de trazabilidad: Comprar Documento redirige a `/mis-compras` en los 3 resultados para que el cliente consulte el resultado de la operación).*
2. **Enlace en el menú de usuario (`templates/base.html`):** confirmar la adenda en el menú desplegable de `base.html` para mostrar «Mis compras» (`url_for('mis_compras')`) exclusivamente cuando `session.get('rol') == 'CLIENTE'` (análogo a «Gestionar catálogo» para `ADMINISTRADOR`).
3. **Columnas de `compras`:** confirmar si se trabaja solo con las 4 columnas actuales (`id`, `usuario_id`, `plantilla_id`, `resultado`) o si la Matriz aprueba añadir `fecha_compra` (en cuyo caso requerirá migración `ALTER TABLE` en `database/conexion.py`).
4. **Filtros y orden:** confirmar si el panel tendrá solo listado ordenado (`ORDER BY compras.id DESC`) o algún filtro (por nombre, categoría o resultado).
5. **Mensajes literales exactos:** definir los códigos y textos literales para estado vacío (sin compras aún), error técnico al consultar `compras`, compra no encontrada / ajena al usuario, archivo `.docx` faltante en disco y descarga sobre compra no exitosa.
6. **Nombre del archivo descargado:** definir si se entrega con un nombre amigable (por ejemplo, derivado de `nombre` + `version` + `.docx`) o el nombre almacenado.

### 7.3. Plan de trabajo sugerido por capas (respetando `AGENTS.md`)
1. **Fase 0 — Análisis y Diseño:** Matriz de Requisitos, Caso de Uso, Diagramas UML (Actividades, Secuencia, Modelo Conceptual y Lógico) y Mockup alineado a `paleta_colores_y_estilos.md`.
2. **Fase 1 — Capa de Datos:** solo si la Matriz aprueba columnas nuevas en `compras`, actualizar `database/schema.sql` y añadir migración segura en `database/conexion.py`.
3. **Fase 2 — Capa Modelo (`logic/compra.py`):** añadir métodos estáticos parametrizados en `Compra` (por ejemplo, `listar_por_usuario(usuario_id)` con `INNER JOIN plantillas` sin filtrar por `plantillas.estado`, y `obtener_archivo_para_descarga(usuario_id, compra_id)` exigiendo `resultado = 'ÉXITO'`).
4. **Fase 3 — Capa Controlador (`controllers/compra.py` + adendo en `app.py`):** migrar/conectar `/mis-compras` y crear la ruta de descarga protegida con `requiere_rol('CLIENTE')`, cabeceras anti-caché y verificación física en `RUTA_WORD_PRIVADA`.
5. **Fase 4 — Capa Vista:** reemplazar el contenido reservado de `templates/mis_compras.html`, crear `static/css/mis_compras.css` (cargado después de `registro.css`, sin tocar `base.css`, responsivo `<= 768 px` en `rem`) y añadir el enlace «Mis compras» en `templates/base.html` como adendo solo para `CLIENTE`.
6. **Fase 5 — Verificación y Pruebas:** pruebas aisladas en BD temporal (propiedad de datos, intento de IDOR con compra de otro cliente, descarga bloqueada en `NO APROBADO`/`EXCEPCIÓN`, descarga permitida cuando la plantilla pasó a `INACTIVO`, rechazo a Visitante y Administrador) + regresión `67/67` de `probar_controlador_catalogo`.

---

## 8. Sistema de diseño visual y comandos de verificación

- **Fuente única:** `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji"` en unidades `rem`.
- **Paleta oficial:** Fondo `#F5F5F7` · Tarjeta `#FFFFFF` · Secundario `#FAFAFA` · Texto `#333333` / `#555555` / `#666666` · Borde `#E5E5E5` · Acento `#1F4E79` (hover `#163A5C`, suave `#E8EEF4`) · Éxito `#2E7D32`/`#E8F5E9` (`.mensaje-exito`) · Excepción `#E65100`/`#FFF3E0` (`.mensaje-excepcion`) · Error `#D32F2F`/`#FDECEA` (`.error-campo`).
- **Comandos de prueba (desde `c:\Plataforma_Legal`):**
  ```cmd
  env_legal\Scripts\python.exe -c "import app"
  env_legal\Scripts\python.exe -m pruebas.probar_controlador_catalogo
  env_legal\Scripts\python.exe app.py
  ```
- **Precaución Git:** no usar `git add .`; agregar archivos por nombre. La carpeta `docs/` está en `.gitignore`.

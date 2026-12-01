# Plataforma Legalis (PMV)

Tienda web de plantillas de tutelas en formato Word (.docx). Proyecto de formación del programa Análisis y Desarrollo de Software (SENA). El código se documenta para que un aprendiz principiante lo pueda entender.

**Tecnologías:** Python 3 + Flask 3.1.2, SQLite, HTML5/CSS, JavaScript (sin librerías externas), Git.

## Estado del proyecto

| Incremento | Qué incluye | Estado |
|---|---|---|
| 1. Estructura base | Diseño general (`base.html` y `base.css`), menú para visitantes y menú desplegable del usuario | Cerrado |
| 2. Registrar usuario (CU-01) | Registro de clientes con validaciones en Python y en JavaScript | Cerrado |
| 3. Iniciar sesión (CU-02) | Ingreso, cierre de sesión y control de acceso por rol | Cerrado |
| 4. Gestionar catálogo (CU-04) | El Administrador lista, filtra, registra, edita y activa o inactiva plantillas | Cerrado: Modelo, Controlador (con 67 pruebas) y Vista. |

**Páginas informativas disponibles:** inicio, preguntas frecuentes, quiénes somos, política de privacidad y términos y condiciones.

**Todavía no existe:**
- La compra de plantillas y la eliminación de plantillas (el botón "Eliminar" del catálogo está deshabilitado a propósito, "disponible en el incremento de compras").
- Un listado público de plantillas para los clientes: la página de inicio aún no las muestra.
- La recuperación de acceso: la ruta `/recuperar` está reservada, pero ese incremento todavía no se ha desarrollado y no tiene formulario.

El detalle de cada incremento está en la sección 12 de [AGENTS.md](AGENTS.md).

## Para personas

Se requiere Python 3 instalado.

1. Crear el ambiente virtual: `python -m venv env_legal`
2. Activarlo (CMD): `env_legal\Scripts\activate`
3. Instalar dependencias: `pip install -r requirements.txt`
4. Ejecutar: `python app.py`
5. Abrir en el navegador: `http://127.0.0.1:5000`

**Primer arranque:** el sistema crea solo la base de datos (`database/plataforma_legal.db`) y un usuario Administrador inicial. Pregunte al instructor por sus datos de ingreso; no se publican en este archivo.

**Roles:**
- **Visitante:** ve las páginas informativas y puede registrarse o iniciar sesión.
- **Cliente:** se crea con el formulario de registro; el sistema siempre le asigna este rol.
- **Administrador:** además de lo anterior, ve en el menú del usuario la opción "Gestionar catálogo". Si un Cliente intenta entrar a esa ruta, el sistema lo envía a la ruta de ingreso, que al detectar la sesión activa lo lleva a la página de inicio.

## Rutas del sistema

| Ruta | Para qué sirve | Quién la usa |
|---|---|---|
| `/` | Página de inicio | Todos |
| `/registro` | Registro de clientes | Visitante |
| `/ingreso` | Inicio de sesión | Visitante |
| `/cerrar-sesion` | Cierra la sesión | Usuario con sesión |
| `/recuperar` | Reservada para la recuperación de acceso (incremento aún sin desarrollar) | Todos |
| `/preguntas`, `/nosotros`, `/privacidad`, `/terminos` | Páginas informativas | Todos |
| `/gestionar-catalogo/` y las rutas que cuelgan de ella (registrar, editar, cambiar estado) | Gestión del catálogo | Administrador |

## Base de datos

SQLite, en el archivo `database/plataforma_legal.db`. Cada vez que arranca la aplicación se ejecuta `database/schema.sql`, que crea las tablas que falten. Las que ya existen no se modifican: un cambio en el archivo no llega a una base anterior sin migrarla o crearla de nuevo (en este último caso se pierden los datos).

- **`usuarios`:** nombre, correo (no se puede repetir), contraseña guardada como hash (nunca la original), rol (`CLIENTE` o `ADMINISTRADOR`), estado (`ACTIVO` o `INACTIVO`) y aceptación de términos.
- **`plantillas`:** nombre, versión, descripción, categoría, precio en pesos, estado, nombres del archivo Word y de la portada, fecha de registro y quién la registró. No se puede repetir la combinación de nombre y versión.

## Cómo probar

Desde la carpeta raíz del proyecto, con el ambiente virtual activo:

```
python -m pruebas.probar_controlador_catalogo
python -c "import app"
```

- La primera línea ejecuta las 67 pruebas del Controlador del catálogo (67 correctas el 2026-11-27). Usan una copia temporal de la base de datos y carpetas temporales; no tocan los datos reales. La Vista y el JavaScript no tienen pruebas automáticas: se verifican en el navegador.
- La segunda comprueba rápido que `app.py` se importa sin errores. Al importarlo también se inicializa la base de datos real (tablas y Administrador inicial, si faltan).

## Carpetas principales

```
Plataforma_Legal_Ag_IA/
├── app.py                      # Arranque de la aplicación y rutas generales (registro, ingreso, páginas informativas)
├── auxiliares_controlador.py   # Revisión de sesión y de rol (requiere_sesion, requiere_rol)
├── controllers/                # Rutas agrupadas por módulo (catalogo.py)
├── logic/                      # Modelo: reglas de negocio y acceso a la base de datos (usuario.py, plantilla.py)
├── database/                   # Conexión, configuración de rutas y schema.sql
├── templates/                  # Pantallas HTML (base.html es la estructura que heredan todas)
├── static/
│   ├── css/                    # Estilos: uno general (base.css) y uno por pantalla
│   ├── js/                     # Validaciones del lado del navegador y menú del usuario
│   ├── img/                    # Logo e imágenes de las páginas
│   └── plantillas/             # Portadas subidas desde el catálogo
├── pruebas/                    # Pruebas automáticas
├── almacen_privado/            # Archivos Word de las plantillas, fuera del alcance del navegador
├── requirements.txt            # Dependencias
└── AGENTS.md                   # Guía de arquitectura y reglas del proyecto
```

**Arquitectura:** el proyecto se organiza en tres capas. El **Modelo** (`logic/`) valida y guarda los datos; el **Controlador** (`app.py` y `controllers/`) recibe las peticiones y decide qué responder; la **Vista** (`templates/` y `static/`) es lo que ve el usuario. La validación definitiva siempre la hace el Modelo; la de JavaScript solo ayuda al usuario a corregir antes de enviar.

**No se suben a Git:** `*.db`, `env_legal/`, `__pycache__/`, `docs/`, `almacen_privado/` y `static/plantillas/`.

## Reglas de trabajo

- **Capas cerradas:** no se modifican; los cambios se hacen como adendos entre las marcas `>>> INICIO ADENDO INCREMENTO N` y `<<< FIN ADENDO INCREMENTO N`.
- **Comentarios:** cada elemento se documenta en 5 partes (Elemento, Comentario técnico, Función técnica, Rol arquitectónico y Diccionario), en lenguaje sencillo y sin tuteo. Cada término se define en el diccionario del bloque donde aparece. Con ese criterio están revisados el catálogo (controlador, modelo, vista, CSS y JS) y la carpeta `database/`. `app.py` y `auxiliares_controlador.py` tienen las 5 partes, sin esa revisión; el resto del proyecto está pendiente.
- **Git:** agregue los archivos por nombre y no use `git add .`, porque arrastraría archivos locales como `.vscode/settings.json` y los `desktop.ini` de Google Drive. Trabaje en `C:\Plataforma_Legal_Ag_IA`, no dentro de Google Drive. Si `git fetch` falla con `bad object ... desktop.ini`, consulte al instructor (lección 2 de AGENTS.md).
- **Secretos:** la clave secreta de sesión y la credencial del Administrador inicial están escritas en el código; está previsto moverlas a variables de entorno en un incremento futuro. No las copie a documentos.
- **Pruebas:** toda tarea termina ejecutando las pruebas y mostrando el resultado.

## Para agentes de IA

Lea primero **[AGENTS.md](AGENTS.md)**: contiene la arquitectura, las reglas, la estructura de carpetas, la base de datos, los contratos de cada capa, el sistema de diseño visual (paleta, tipografía, tamaños) y el estado de cada incremento.

# ═══════════════════════════════════════════════════════════
# ARCHIVO:    config.py
# FUNCIÓN:    Módulo de configuración global del sistema (rutas de carpetas y archivos)
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# AUTOR:      Equipo de desarrollo
# VERSIÓN:    1.1 (Incremento 4 y comentarios en lenguaje sencillo para aprendizaje)
# ═══════════════════════════════════════════════════════════
#
# ¿Para qué sirve este archivo?
# Aquí se guardan, en un solo lugar, las direcciones (rutas) de los archivos
# y carpetas importantes del proyecto: la base de datos, el archivo schema.sql,
# las portadas y los archivos Word.
# Cualquier otro archivo del proyecto puede importarlas desde aquí.
#
# ¿Qué ventajas tiene?
# - Evita escribir la misma dirección en muchos archivos (si cambia, se corrige en un solo lugar).
# - Facilita el mantenimiento: es más fácil encontrar y corregir.
# - Permite mover el proyecto a otro computador sin tener que cambiar el código.
# - Mantiene el proyecto ordenado y listo para crecer.
# ═══════════════════════════════════════════════════════════

# ───────────────────────────────────────────────────────────
# Elemento:           import os
# Comentario técnico: Trae la herramienta de Python para trabajar con carpetas, archivos y rutas del computador.
# Función técnica:    Permite calcular rutas y crear carpetas, y funciona igual en Windows, Mac o Linux.
# Rol arquitectónico: Es la única herramienta que necesita este archivo de configuración.
# Diccionario:
#   - import: palabra de Python que significa "traer una herramienta ya hecha para usarla aquí".
#   - os: herramienta de Python para conectarse con el sistema operativo (Windows, por ejemplo).
#   - sistema operativo: programa principal del computador, como Windows, que maneja los archivos y las carpetas.
#   - ruta: dirección de un archivo o carpeta. Ejemplo: C:\Plataforma_Legal_Ag_IA\database.
# ───────────────────────────────────────────────────────────
import os

# ── SECCIÓN 1: RUTAS DE ARCHIVOS ──────────────────────────────

# ───────────────────────────────────────────────────────────
# Elemento:           Constante CARPETA_ACTUAL
# Comentario técnico: Guarda la ruta de la carpeta donde está este archivo (la carpeta database).
# Función técnica:    Es el punto de partida para calcular las demás rutas de la base de datos.
# Rol arquitectónico: Dato base de la configuración: de aquí salen RUTA_BD y RUTA_SCHEMA.
# Diccionario:
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - __file__: variable especial de Python que contiene el nombre del archivo actual.
#   - os.path.dirname(): quita el nombre del archivo y deja solo la carpeta que lo contiene.
#   - Ejemplo: si el archivo es C:\Plataforma_Legal_Ag_IA\database\config.py, el resultado es C:\Plataforma_Legal_Ag_IA\database.
#   - Observación: según cómo se ejecute el programa, esta ruta puede salir incompleta (relativa). Por eso, más abajo, CARPETA_RAIZ usa os.path.abspath.
#   - CARPETA_ACTUAL: constante con la ruta de la carpeta database.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
#   - variable: nombre que guarda un dato para usarlo después.
#   - ruta: dirección de un archivo o de una carpeta.
# ───────────────────────────────────────────────────────────
CARPETA_ACTUAL = os.path.dirname(__file__)

# ───────────────────────────────────────────────────────────
# Elemento:           print(CARPETA_ACTUAL)
# Comentario técnico: Escribe en la consola la ruta de la carpeta database.
# Función técnica:    Mensaje de ayuda para el programador, útil para comprobar que la ruta es la esperada.
# Rol arquitectónico: Apoyo de depuración. No es parte de la lógica del sistema.
# Diccionario:
#   - print: orden que escribe un texto en la consola.
#   - consola: ventana de texto donde el programa muestra mensajes.
#   - depurar: buscar y corregir errores en el programa, mirando qué valores tienen las variables.
#   - Observación: este mensaje sale cuando el programa carga config.py por primera vez; los import siguientes de la misma ejecución no lo repiten.
#   - CARPETA_ACTUAL: constante con la ruta de la carpeta database.
#   - variable: nombre que guarda un dato para usarlo después.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - ruta: dirección de un archivo o de una carpeta.
# ───────────────────────────────────────────────────────────
print(CARPETA_ACTUAL)

# ───────────────────────────────────────────────────────────
# Elemento:           Constante RUTA_BD
# Comentario técnico: Guarda la ruta completa del archivo de la base de datos, llamado plataforma_legal.db.
# Función técnica:    Indicarle al programa dónde está (o dónde se creará) la base de datos.
# Rol arquitectónico: Constante de configuración que usa conexion.py para abrir la base de datos.
# Diccionario:
#   - os.path.join(): une partes de una ruta poniendo el separador correcto (\ en Windows, / en otros sistemas).
#   - plataforma_legal.db: nombre del archivo de la base de datos SQLite.
#   - SQLite: base de datos pequeña que vive dentro de un solo archivo.
#   - Ejemplo de resultado: C:\Plataforma_Legal_Ag_IA\database\plataforma_legal.db.
#   - RUTA_BD: constante con la ruta del archivo de la base de datos.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - CARPETA_ACTUAL: constante con la ruta de la carpeta database.
#   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - ruta: dirección de un archivo o de una carpeta.
# ───────────────────────────────────────────────────────────
RUTA_BD = os.path.join(CARPETA_ACTUAL, 'plataforma_legal.db')

# ───────────────────────────────────────────────────────────
# Elemento:           print(RUTA_BD)
# Comentario técnico: Escribe en la consola la ruta del archivo de la base de datos.
# Función técnica:    Mensaje de ayuda para comprobar dónde está la base de datos.
# Rol arquitectónico: Apoyo de depuración. No es parte de la lógica del sistema.
# Diccionario:
#   - print: orden que escribe un texto en la consola.
#   - depurar: buscar y corregir errores en el programa.
#   - RUTA_BD: constante con la ruta del archivo de la base de datos.
#   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - ruta: dirección de un archivo o de una carpeta.
#   - consola: ventana de texto donde el programa muestra mensajes.
# ───────────────────────────────────────────────────────────
print(RUTA_BD)

# ───────────────────────────────────────────────────────────
# Elemento:           Constante RUTA_SCHEMA
# Comentario técnico: Guarda la ruta completa del archivo schema.sql.
# Función técnica:    Indicarle al programa dónde está el archivo con las órdenes que crean las tablas de la base de datos.
# Rol arquitectónico: Constante de configuración que usa conexion.py al inicializar la base de datos.
# Diccionario:
#   - schema.sql: archivo de texto con órdenes SQL que describen y crean las tablas.
#   - SQL: lenguaje con el que se le piden cosas a una base de datos.
#   - tabla: como una hoja de Excel: filas (registros) y columnas (datos).
#   - Ejemplo de resultado: C:\Plataforma_Legal_Ag_IA\database\schema.sql.
#   - RUTA_SCHEMA: constante con la ruta del archivo schema.sql.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - os: herramienta de Python para trabajar con el sistema operativo.
#   - path: parte de os dedicada a las rutas.
#   - join: en os.path, une partes de una ruta con el separador correcto.
#   - CARPETA_ACTUAL: constante con la ruta de la carpeta database.
#   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - ruta: dirección de un archivo o de una carpeta.
# ───────────────────────────────────────────────────────────
RUTA_SCHEMA = os.path.join(CARPETA_ACTUAL, 'schema.sql')

# ───────────────────────────────────────────────────────────
# Elemento:           print(RUTA_SCHEMA)
# Comentario técnico: Escribe en la consola la ruta del archivo schema.sql.
# Función técnica:    Mensaje de ayuda para comprobar dónde está el archivo de estructura.
# Rol arquitectónico: Apoyo de depuración. No es parte de la lógica del sistema.
# Diccionario:
#   - print: orden que escribe un texto en la consola.
#   - Observación: aquí está escrito "print (" con un espacio antes del paréntesis; funciona igual que "print(".
#   - RUTA_SCHEMA: constante con la ruta del archivo schema.sql.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - ruta: dirección de un archivo o de una carpeta.
#   - consola: ventana de texto donde el programa muestra mensajes.
# ───────────────────────────────────────────────────────────
print (RUTA_SCHEMA)

# ── SECCIÓN 2: RUTAS DE ALMACENAMIENTO DEL CATÁLOGO (INCREMENTO 4) ──

# >>> INICIO ADENDO INCREMENTO 4 — CU-04 Gestionar catálogo

# ───────────────────────────────────────────────────────────
# Elemento:           Constante CARPETA_RAIZ
# Comentario técnico: Guarda la ruta completa de la carpeta principal del proyecto (una carpeta más arriba que database).
# Función técnica:    Poder calcular rutas del proyecto sin importar desde dónde se ejecute el programa.
# Rol arquitectónico: Dato base para las rutas de almacenamiento de archivos del catálogo.
# Diccionario:
#   - os.path.abspath(): convierte una ruta en ruta absoluta, es decir, completa desde la raíz del disco. Ejemplo: C:\Plataforma_Legal_Ag_IA\database.
#   - os.path.dirname(): devuelve la carpeta superior de una ruta (la carpeta que contiene a otra).
#   - carpeta raíz: la carpeta principal que contiene todo el proyecto (database, logic, controllers, static...).
#   - CARPETA_ACTUAL: constante de arriba con la ruta de la carpeta database.
#   - Ejemplo de resultado: C:\Plataforma_Legal_Ag_IA.
#   - CARPETA_RAIZ: constante con la ruta de la carpeta principal del proyecto.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - ruta: dirección de un archivo o de una carpeta.
#   - catálogo: conjunto de plantillas que el sistema administra y muestra.
# ───────────────────────────────────────────────────────────
CARPETA_RAIZ      = os.path.dirname(os.path.abspath(CARPETA_ACTUAL))

# ───────────────────────────────────────────────────────────
# Elemento:           Constante RUTA_WORD_PRIVADA
# Comentario técnico: Guarda la ruta de la carpeta privada donde se guardan los archivos Word (.docx) de las plantillas.
# Función técnica:    Tener un solo lugar que diga dónde se guardan los documentos Word, que en este incremento nadie descarga.
# Rol arquitectónico: Configuración del almacenamiento seguro de archivos del catálogo.
# Diccionario:
#   - os.path.join(): une partes de una ruta poniendo el separador correcto según el sistema operativo.
#   - CARPETA_RAIZ: carpeta principal del proyecto.
#   - almacen_privado: carpeta que NO está dentro de static, así que el navegador no puede abrir sus archivos escribiendo una dirección.
#   - plantillas_word: subcarpeta donde quedan los archivos Word.
#   - Ejemplo de resultado: C:\Plataforma_Legal_Ag_IA\almacen_privado\plantillas_word.
#   - RUTA_WORD_PRIVADA: constante con la ruta de la carpeta privada de los archivos Word.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - ruta: dirección de un archivo o de una carpeta.
#   - catálogo: conjunto de plantillas que el sistema administra y muestra.
#   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
#   - navegador: programa para ver páginas web, como Chrome o Edge.
#   - incremento: entrega parcial del proyecto que agrega una parte que funciona.
# ───────────────────────────────────────────────────────────
RUTA_WORD_PRIVADA = os.path.join(CARPETA_RAIZ,'almacen_privado','plantillas_word')

# ───────────────────────────────────────────────────────────
# Elemento:           Constante RUTA_PORTADAS
# Comentario técnico: Guarda la ruta de la carpeta pública donde se guardan las imágenes de portada de las plantillas.
# Función técnica:    Indicar dónde están las imágenes que el navegador puede pedir directamente para mostrarlas.
# Rol arquitectónico: Configuración de las imágenes (recursos estáticos) que ve el cliente.
# Diccionario:
#   - os.path.join(): une partes de una ruta poniendo el separador correcto según el sistema operativo.
#   - CARPETA_RAIZ: carpeta principal del proyecto.
#   - static: carpeta estándar de Flask para archivos que el navegador puede pedir directamente (imágenes, CSS, JavaScript).
#   - plantillas: subcarpeta donde se guardan las portadas (carátulas) de las plantillas.
#   - recurso estático: archivo que se entrega tal cual, sin procesarlo, como una imagen.
#   - Ejemplo de resultado: C:\Plataforma_Legal_Ag_IA\static\plantillas.
#   - RUTA_PORTADAS: constante con la ruta de la carpeta pública de las portadas.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - ruta: dirección de un archivo o de una carpeta.
#   - navegador: programa para ver páginas web, como Chrome o Edge.
#   - Flask: herramienta de Python para construir páginas y aplicaciones web.
#   - CSS: lenguaje que define la apariencia de una página web.
#   - JavaScript: lenguaje que da comportamiento a una página web.
# ───────────────────────────────────────────────────────────
RUTA_PORTADAS     = os.path.join(CARPETA_RAIZ,'static','plantillas')

# ───────────────────────────────────────────────────────────
# Elemento:           Instrucción os.makedirs(RUTA_WORD_PRIVADA, exist_ok=True)
# Comentario técnico: Crea la carpeta privada de los archivos Word si todavía no existe.
# Función técnica:    Evitar un error al guardar el primer archivo Word por falta de carpeta.
# Rol arquitectónico: Preparación del almacenamiento al cargar la configuración.
# Diccionario:
#   - os.makedirs(): crea una carpeta y, si hace falta, también las carpetas intermedias que no existan.
#   - exist_ok=True: si la carpeta ya existe, no se produce ningún error.
#   - Observación: esta línea solo crea la carpeta del Word. La carpeta de portadas (RUTA_PORTADAS) no se crea aquí; la crea controllers/catalogo.py (con os.makedirs) cuando guarda la primera portada. Mientras no exista, el listado muestra "Sin portada".
#   - RUTA_WORD_PRIVADA: constante con la ruta de la carpeta privada de los archivos Word.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - ruta: dirección de un archivo o de una carpeta.
# ───────────────────────────────────────────────────────────
os.makedirs(RUTA_WORD_PRIVADA, exist_ok=True)

# <<< FIN ADENDO INCREMENTO 4


# ── SECCIÓN 3: CONFIGURACIÓN DEL SERVIDOR SMTP (CU-003) ──────

# >>> INICIO ADENDO CU-003 — Recuperar contraseña (configuración SMTP)

# ───────────────────────────────────────────────────────────
# Elemento:           Constantes SMTP_SERVIDOR, SMTP_PUERTO, SMTP_CORREO y SMTP_CONTRASENA
# Comentario técnico: Guardan los datos de conexión del servidor de correo electrónico externo (SMTP).
# Función técnica:    Permitir que el Modelo RecuperacionContrasena envíe códigos de verificación de 6 dígitos al correo registrado del usuario (RN07, RF07).
# Rol arquitectónico: Configuración centralizada para la comunicación con el actor secundario Servidor SMTP.
# Diccionario:
#   - SMTP: protocolo estándar de internet para enviar correos electrónicos desde una aplicación.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - SMTP_SERVIDOR: dirección del servidor de correo saliente (aquí, el de Gmail).
#   - SMTP_PUERTO: número de canal por el que se conecta el programa con cifrado TLS (587).
#   - SMTP_CORREO: cuenta de correo desde la cual Legalis envía los mensajes de recuperación.
#   - SMTP_CONTRASENA: clave de aplicación generada por el proveedor de correo para autorizar el envío.
# ───────────────────────────────────────────────────────────
SMTP_SERVIDOR = 'smtp.gmail.com'
SMTP_PUERTO = 587
SMTP_CORREO = 'jhon315401@gmail.com'
SMTP_CONTRASENA = 'pleq joxv gsxu nkpz'

# <<< FIN ADENDO CU-003


# ══════════════════════════════════════════════════════
# NOTA PARA EL APRENDIZ:
# Centralizar estos datos evita errores de rutas al mover el proyecto de carpeta.
# Cuando se requiera la ruta de la base de datos, del schema.sql, de las portadas o de los
# archivos Word, se debe importar desde este archivo en lugar de escribirla de nuevo.
# Ejemplo: from database.config import RUTA_BD
# ══════════════════════════════════════════════════════

# ═══════════════════════════════════════════════════════════
# ARCHIVO:    conexion.py
# FUNCIÓN:    Gestión de conexión e inicialización de la base de datos
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    2.4 (Comentarios en lenguaje sencillo para aprendizaje)
# ═══════════════════════════════════════════════════════════

# ───────────────────────────────────────────────────────────
# Elemento:           import sqlite3
# Comentario técnico: Trae la herramienta de Python que sabe trabajar con bases de datos SQLite.
# Función técnica:    Permite abrir la conexión, ejecutar órdenes SQL, confirmar cambios y atrapar errores de la base de datos.
# Rol arquitectónico: Es la herramienta principal de la capa de persistencia (la que guarda los datos).
# Diccionario:
#   - import: palabra de Python que significa "traer una herramienta ya hecha para usarla aquí".
#   - sqlite3: herramienta de Python para bases de datos SQLite.
#   - base de datos: lugar organizado, como un archivador de tablas, donde se guarda la información.
#   - SQLite: base de datos pequeña que vive dentro de un solo archivo (.db).
#   - persistencia: guardar datos para que no se pierdan al apagar el programa.
#   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
#   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
#   - conexión: canal abierto para comunicarse con el lugar donde se guarda la información.
# ───────────────────────────────────────────────────────────
import sqlite3

# ───────────────────────────────────────────────────────────
# Elemento:           import os
# Comentario técnico: Trae la herramienta de Python para trabajar con carpetas y rutas del computador.
# Función técnica:    Permite averiguar en qué carpeta está este archivo y cuál es la carpeta principal del proyecto.
# Rol arquitectónico: Ayuda a que el proyecto funcione sin importar en qué computador esté guardado.
# Diccionario:
#   - os: herramienta de Python para conectarse con el sistema operativo (Windows, por ejemplo).
#   - ruta: dirección de un archivo o carpeta. Ejemplo: C:\Plataforma_Legal_Ag_IA\database.
#   - carpeta (directorio): lugar del computador donde se guardan archivos.
#   - import: trae al programa una pieza ya escrita para poder usarla.
# ───────────────────────────────────────────────────────────
import os

# ───────────────────────────────────────────────────────────
# Elemento:           import sys
# Comentario técnico: Trae la herramienta de Python para hablar con el intérprete, que es el programa que ejecuta el código Python.
# Función técnica:    Se usa para dos cosas: configurar los textos de la consola y agregar una carpeta a la lista de búsqueda de Python.
# Rol arquitectónico: Prepara el entorno de ejecución antes de usar el resto del archivo.
# Diccionario:
#   - sys: herramienta de Python para controlar cómo se ejecuta el programa.
#   - intérprete: programa que lee el código Python y lo ejecuta línea por línea.
#   - consola: ventana de texto donde el programa muestra mensajes.
#   - import: trae al programa una pieza ya escrita para poder usarla.
# ───────────────────────────────────────────────────────────
import sys

# ───────────────────────────────────────────────────────────
# Elemento:           Configuración de la consola en UTF-8 (sys.stdout y sys.stderr)
# Comentario técnico: Revisa si la consola existe y si se puede reconfigurar; si sí, la pone en UTF-8.
# Función técnica:    Lograr que las tildes, la ñ y los símbolos como ✅ se vean bien en los mensajes de la consola.
# Rol arquitectónico: Preparación del entorno. Sin esto, en Windows los mensajes pueden salir con letras raras.
# Diccionario:
#   - sys.stdout: "salida normal" de la consola; ahí se escriben los mensajes de print.
#   - sys.stderr: "salida de errores" de la consola; ahí se escriben los mensajes de error.
#   - hasattr: pregunta "¿este objeto tiene esta función o dato?".
#   - reconfigure: cambia la configuración de la consola.
#   - UTF-8: forma de guardar texto que entiende tildes, ñ y símbolos.
#   - and: palabra que significa "y": deben cumplirse las dos condiciones.
#   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
#   - encoding='utf-8': indica la forma de escribir el texto, que admite tildes y ñ.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
#   - objeto: elemento concreto creado a partir de un molde del programa.
#   - consola: ventana de texto donde el programa muestra mensajes.
# ───────────────────────────────────────────────────────────
if sys.stdout and hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if sys.stderr and hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

# ── SECCIÓN DE COMPATIBILIDAD DE RUTAS ──────────────────────

# ───────────────────────────────────────────────────────────
# Elemento:           directorio_actual
# Comentario técnico: Guarda la ruta completa de la carpeta donde está este archivo (la carpeta database).
# Función técnica:    Saber dónde estamos parados para poder calcular la carpeta principal del proyecto.
# Rol arquitectónico: Primer paso para que el proyecto encuentre sus archivos sin depender del computador.
# Diccionario:
#   - __file__: variable especial de Python que contiene el nombre del archivo actual.
#   - os.path.abspath(): convierte una ruta en ruta absoluta, es decir, completa desde la raíz del disco. Ejemplo: C:\Plataforma_Legal_Ag_IA\database\conexion.py.
#   - os.path.dirname(): quita el nombre del archivo y deja solo la carpeta que lo contiene.
#   - variable: nombre que guarda un dato para usarlo después.
#   - directorio_actual: variable con la ruta de la carpeta database.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - conexión: canal abierto para comunicarse con el lugar donde se guarda la información.
#   - ruta: dirección de un archivo o de una carpeta.
# ───────────────────────────────────────────────────────────
directorio_actual = os.path.dirname(os.path.abspath(__file__))

# ───────────────────────────────────────────────────────────
# Elemento:           print del directorio actual
# Comentario técnico: Escribe en la consola la ruta de la carpeta donde está este archivo.
# Función técnica:    Es un mensaje de ayuda para el programador, útil mientras se prueba el proyecto.
# Rol arquitectónico: Apoyo de depuración. No es parte de la lógica del sistema.
# Diccionario:
#   - print: orden que escribe un texto en la consola.
#   - depurar: buscar y corregir errores en el programa, mirando qué valores tienen las variables.
#   - Observación: este mensaje aparece cuando el programa carga conexion.py por primera vez; los import siguientes de la misma ejecución no lo repiten.
#   - directorio_actual: variable con la ruta de la carpeta database.
#   - conexión: canal abierto para comunicarse con el lugar donde se guarda la información.
#   - variable: nombre que guarda un dato para usarlo después.
#   - ruta: dirección de un archivo o de una carpeta.
#   - consola: ventana de texto donde el programa muestra mensajes.
# ───────────────────────────────────────────────────────────
print("este es el directorio atual: ", directorio_actual)

# ───────────────────────────────────────────────────────────
# Elemento:           directorio_raiz
# Comentario técnico: Guarda la ruta de la carpeta principal del proyecto (una carpeta más arriba que database).
# Función técnica:    Obtener la carpeta que contiene a database, logic, controllers y los demás.
# Rol arquitectónico: Punto de partida para que Python encuentre todos los módulos del proyecto.
# Diccionario:
#   - os.path.dirname(): devuelve la carpeta superior de una ruta.
#   - carpeta raíz: la carpeta principal que contiene todo el proyecto.
#   - Ejemplo: si directorio_actual es C:\Plataforma_Legal_Ag_IA\database, la raíz es C:\Plataforma_Legal_Ag_IA.
#   - directorio_raiz: variable con la ruta de la carpeta principal del proyecto.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - directorio_actual: variable con la ruta de la carpeta database.
#   - variable: nombre que guarda un dato para usarlo después.
#   - módulo: archivo .py que se puede importar desde otro archivo.
#   - ruta: dirección de un archivo o de una carpeta.
# ───────────────────────────────────────────────────────────
directorio_raiz = os.path.dirname(directorio_actual)

# ───────────────────────────────────────────────────────────
# Elemento:           print del directorio raíz
# Comentario técnico: Escribe en la consola la ruta de la carpeta principal del proyecto.
# Función técnica:    Mensaje de ayuda para el programador, igual que el anterior.
# Rol arquitectónico: Apoyo de depuración. No es parte de la lógica del sistema.
# Diccionario:
#   - print: orden que escribe un texto en la consola.
#   - depurar: buscar y corregir errores en el programa.
#   - directorio_raiz: variable con la ruta de la carpeta principal del proyecto.
#   - variable: nombre que guarda un dato para usarlo después.
#   - ruta: dirección de un archivo o de una carpeta.
#   - consola: ventana de texto donde el programa muestra mensajes.
# ───────────────────────────────────────────────────────────
print("Este es el directorio raiz del proyeto: ", directorio_raiz)

# ───────────────────────────────────────────────────────────
# Elemento:           sys.path.append(directorio_raiz)
# Comentario técnico: Agrega la carpeta principal del proyecto a la lista de lugares donde Python busca archivos para importar.
# Función técnica:    Permitir escribir "from logic.usuario import Usuario" aunque este archivo se ejecute solo, desde la carpeta database.
# Rol arquitectónico: Ajuste de compatibilidad para que las importaciones funcionen en cualquier forma de ejecución.
# Diccionario:
#   - sys.path: lista de carpetas donde Python busca cuando se escribe un import.
#   - append: agrega un elemento al final de una lista.
#   - módulo: archivo .py que se puede importar desde otro archivo.
#   - directorio_raiz: variable con la ruta de la carpeta principal del proyecto.
#   - variable: nombre que guarda un dato para usarlo después.
#   - ruta: dirección de un archivo o de una carpeta.
# ───────────────────────────────────────────────────────────
sys.path.append(directorio_raiz)


# ───────────────────────────────────────────────────────────
# Elemento:           try / except ModuleNotFoundError (importación en dos formas)
# Comentario técnico: Intenta importar la configuración y la clase Usuario; si Python no encuentra un módulo, prueba otra forma.
# Función técnica:    Tener dos caminos para importar: el principal (Forma 1) y uno de respaldo (Forma 2).
# Rol arquitectónico: Plan de respaldo para las importaciones.
# Diccionario:
#   - try: "intenta hacer esto".
#   - except: "si falla con este error, haz esto otro".
#   - ModuleNotFoundError: error que aparece cuando Python no encuentra el módulo que se quiere importar.
#   - Forma 1: import con ruta completa, "database.config"; funciona cuando la carpeta raíz está en sys.path, como se hizo arriba.
#   - Forma 2: import directo, "config"; solo se intenta si la Forma 1 no encuentra un módulo.
#   - clase: molde que describe los datos y las acciones de los elementos que se crean con él.
#   - módulo: archivo .py que se puede importar desde otro archivo.
#   - ruta: dirección de un archivo o de una carpeta.
# ───────────────────────────────────────────────────────────
try:
    # ───────────────────────────────────────────────────────────
    # Elemento:           from database.config import RUTA_BD, RUTA_SCHEMA (Forma 1)
    # Comentario técnico: Trae dos constantes del archivo config.py: la ruta del archivo de la base de datos y la ruta del archivo schema.sql.
    # Función técnica:    Saber dónde está guardada la base de datos y dónde está el archivo que dice cómo crear sus tablas.
    # Rol arquitectónico: Conecta este archivo con la configuración central del proyecto.
    # Diccionario:
    #   - from ... import ...: traer una pieza específica de otro archivo.
    #   - constante: dato en MAYÚSCULAS que no debe cambiar mientras el programa corre.
    #   - RUTA_BD: ruta del archivo .db, que es la base de datos.
    #   - RUTA_SCHEMA: ruta del archivo schema.sql, que describe las tablas.
    #   - database: carpeta del proyecto con los archivos de la base de datos.
    #   - config: archivo config.py, donde están las rutas del proyecto.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    #   - ruta: dirección de un archivo o de una carpeta.
    # ───────────────────────────────────────────────────────────
    from database.config import RUTA_BD, RUTA_SCHEMA

    # ───────────────────────────────────────────────────────────
    # Elemento:           from logic.usuario import Usuario (Forma 1)
    # Comentario técnico: Trae la clase Usuario del archivo usuario.py, que está en la carpeta logic.
    # Función técnica:    Poder crear el usuario administrador inicial desde este archivo.
    # Rol arquitectónico: Une la capa de base de datos con la lógica de usuarios.
    # Diccionario:
    #   - clase: molde para crear objetos. La clase Usuario es el molde de un usuario del sistema.
    #   - objeto: una "copia real" creada a partir de un molde.
    #   - from: indica de qué archivo se va a traer una pieza.
    #   - logic: carpeta del proyecto que contiene las reglas y los datos del sistema.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - usuario (en logic.usuario): archivo usuario.py, donde está escrita la clase Usuario.
    #   - import: trae al programa una pieza ya escrita para poder usarla.
    #   - Usuario: clase que sirve de molde para los usuarios del sistema.
    #   - except: bloque que se ejecuta solo si ocurrió el error indicado dentro del try.
    #   - ModuleNotFoundError: error que aparece cuando Python no encuentra el módulo que se quiere importar.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - módulo: archivo .py que se puede importar desde otro archivo.
    # ───────────────────────────────────────────────────────────
    from logic.usuario import Usuario

except ModuleNotFoundError:

    # ───────────────────────────────────────────────────────────
    # Elemento:           from config import RUTA_BD, RUTA_SCHEMA (Forma 2)
    # Comentario técnico: Trae las mismas dos constantes, pero escribiendo la ruta corta "config".
    # Función técnica:    Respaldo que se usa solo si falló la Forma 1; busca config.py directamente en las carpetas de sys.path.
    # Rol arquitectónico: Respaldo de la importación de configuración.
    # Diccionario:
    #   - except: bloque que solo se ejecuta si el try falló.
    #   - ejecución independiente: correr este archivo directamente, sin pasar por app.py.
    #   - from: indica de qué archivo se va a traer una pieza.
    #   - config: archivo config.py, donde están las rutas del proyecto.
    #   - import: trae al programa una pieza ya escrita para poder usarla.
    #   - RUTA_BD: constante con la ruta del archivo de la base de datos.
    #   - RUTA_SCHEMA: constante con la ruta del archivo schema.sql.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
    #   - ruta: dirección de un archivo o de una carpeta.
    # ───────────────────────────────────────────────────────────
    from config import RUTA_BD, RUTA_SCHEMA

    # ───────────────────────────────────────────────────────────
    # Elemento:           from logic.usuario import Usuario (Forma 2)
    # Comentario técnico: Vuelve a traer la clase Usuario dentro del plan B.
    # Función técnica:    Asegurar que Usuario exista también cuando se usó la Forma 2.
    # Rol arquitectónico: Respaldo de la importación de la clase Usuario.
    # Diccionario:
    #   - clase: molde para crear objetos.
    #   - Observación: esta línea es igual a la de la Forma 1; funciona porque la carpeta raíz ya se agregó a sys.path.
    #   - from: indica de qué archivo se va a traer una pieza.
    #   - logic: carpeta del proyecto que contiene las reglas y los datos del sistema.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - usuario (en logic.usuario): archivo usuario.py, donde está escrita la clase Usuario.
    #   - import: trae al programa una pieza ya escrita para poder usarla.
    #   - Usuario: clase que sirve de molde para los usuarios del sistema.
    #   - objeto: elemento concreto creado a partir de un molde del programa.
    # ───────────────────────────────────────────────────────────
    from logic.usuario import Usuario

# ── SECCIÓN 1: GESTIÓN DE CONEXIÓN ──────────────────────────

# ───────────────────────────────────────────────────────────
# Elemento:           Función obtener_conexion
# Comentario técnico: Abre y entrega una conexión lista para usar con la base de datos SQLite.
# Función técnica:    Conectar con el archivo .db, activar las claves foráneas y configurar cómo se leen las filas.
# Rol arquitectónico: Es la única puerta de entrada a la base de datos: el resto del proyecto llama a esta función.
# Diccionario:
#   - def: palabra de Python que significa "definir una función".
#   - función: grupo de instrucciones con un nombre, que se ejecuta cuando se la llama.
#   - conexión: canal abierto para hablar con la base de datos.
#   - return: orden que termina la función y entrega un resultado a quien la llamó.
#   - obtener_conexion: función que abre y configura la conexión con la base de datos.
#   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
#   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
#   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
# ───────────────────────────────────────────────────────────
def obtener_conexion():

    # ───────────────────────────────────────────────────────────
    # Elemento:           conexion = sqlite3.connect(RUTA_BD)
    # Comentario técnico: Abre el archivo de la base de datos y guarda la conexión en la variable "conexion".
    # Función técnica:    Si el archivo .db no existe, SQLite lo crea vacío.
    # Rol arquitectónico: Paso 1 de la conexión.
    # Diccionario:
    #   - sqlite3.connect(): orden que abre una conexión con un archivo de base de datos.
    #   - RUTA_BD: constante con la ruta del archivo .db, definida en config.py.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - conexion: variable que guarda el canal abierto con la base de datos.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
    #   - ruta: dirección de un archivo o de una carpeta.
    # ───────────────────────────────────────────────────────────
    conexion = sqlite3.connect(RUTA_BD)

    # >>> INICIO ADENDO INCREMENTO 4 — CU-04 Gestionar catálogo

    # ───────────────────────────────────────────────────────────
    # Elemento:           conexion.execute("PRAGMA foreign_keys = ON")
    # Comentario técnico: Enciende la revisión de claves foráneas en esta conexión.
    # Función técnica:    Evitar datos "huérfanos": por ejemplo, una plantilla que dice haber sido registrada por un administrador que no existe.
    # Rol arquitectónico: Protege la coherencia entre las tablas de la base de datos.
    # Diccionario:
    #   - PRAGMA: orden especial de SQLite para consultar o cambiar su configuración interna.
    #   - clave foránea: columna que apunta a una fila de otra tabla. Ejemplo: registrado_por apunta al id de un usuario.
    #   - ON: significa "encendido".
    #   - integridad referencial: regla que impide apuntar a algo que no existe.
    #   - conexion.execute: envía una orden SQL a la base de datos.
    #   - Observación: SQLite trae esta revisión APAGADA en cada conexión nueva, por eso hay que encenderla cada vez.
    #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
    #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    #   - columna: cada encabezado de un cuadro de información, como nombre o correo.
    # ───────────────────────────────────────────────────────────
    conexion.execute("PRAGMA foreign_keys = ON")

    # <<< FIN ADENDO INCREMENTO 4

    # ───────────────────────────────────────────────────────────
    # Elemento:           conexion.row_factory = sqlite3.Row
    # Comentario técnico: Cambia la forma en que se entregan las filas que responde la base de datos.
    # Función técnica:    Permitir leer una columna por su nombre, por ejemplo fila["nombre"], en vez de por su posición, fila[1].
    # Rol arquitectónico: Hace el código más claro y menos propenso a errores al leer datos.
    # Diccionario:
    #   - row_factory: configuración que decide en qué forma llegan las filas.
    #   - sqlite3.Row: tipo de fila de SQLite que permite acceder por nombre de columna o por posición.
    #   - fila: un registro (renglón) de una tabla.
    #   - Observación: una sqlite3.Row se parece a un diccionario, pero NO es uno: no tiene la función .get().
    #   - conexion: variable que guarda el canal abierto con la base de datos.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    #   - columna: cada encabezado de un cuadro de información, como nombre o correo.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    # ───────────────────────────────────────────────────────────
    conexion.row_factory = sqlite3.Row

    # ───────────────────────────────────────────────────────────
    # Elemento:           return conexion
    # Comentario técnico: Entrega la conexión ya configurada a quien llamó la función.
    # Función técnica:    Que otros archivos (como plantilla.py o usuario.py) puedan usar la conexión.
    # Rol arquitectónico: Fin de la función obtener_conexion.
    # Diccionario:
    #   - return: termina la función y entrega un resultado.
    #   - Observación: quien recibe la conexión es responsable de cerrarla con close().
    #   - conexion: variable que guarda el canal abierto con la base de datos.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    # ───────────────────────────────────────────────────────────
    return conexion


# ── SECCIÓN 2: INICIALIZACIÓN INTEGRADA ──────────────────────

# ───────────────────────────────────────────────────────────
# Elemento:           Función inicializar_bd
# Comentario técnico: Crea las tablas de la base de datos leyendo el archivo schema.sql y luego crea al administrador inicial.
# Función técnica:    Dejar la base de datos lista cuando el sistema arranca por primera vez (y también en cada arranque).
# Rol arquitectónico: Paso de arranque que llama app.py antes de atender a los usuarios.
# Diccionario:
#   - schema.sql: archivo de texto con las órdenes SQL que crean las tablas.
#   - SQL: lenguaje con el que se le piden cosas a una base de datos.
#   - tabla: como una hoja de Excel: filas (registros) y columnas (datos).
#   - inicializar: dejar algo listo para usar por primera vez.
#   - def: palabra que crea una función; le siguen su nombre, paréntesis y dos puntos.
#   - inicializar_bd: función que crea las tablas y el administrador inicial.
#   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
#   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
#   - columna: cada encabezado de un cuadro de información, como nombre o correo.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
# ───────────────────────────────────────────────────────────
def inicializar_bd():

    # ───────────────────────────────────────────────────────────
    # Elemento:           conexion = obtener_conexion()
    # Comentario técnico: Pide una conexión nueva a la base de datos.
    # Función técnica:    Tener el canal abierto para ejecutar el archivo schema.sql.
    # Rol arquitectónico: Paso 1 de la inicialización.
    # Diccionario:
    #   - obtener_conexion(): función de arriba que abre y configura la conexión.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - conexion: variable que guarda el canal abierto con la base de datos.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    # ───────────────────────────────────────────────────────────
    conexion = obtener_conexion()

    # ───────────────────────────────────────────────────────────
    # Elemento:           try / except / finally
    # Comentario técnico: Estructura que protege el proceso de inicialización.
    # Función técnica:    Intentar crear las tablas; si falla la base de datos, mostrar el error; y siempre, al final, cerrar la conexión.
    # Rol arquitectónico: Manejo seguro de errores y de recursos.
    # Diccionario:
    #   - try: "intenta hacer esto".
    #   - except: "si falla con este error, haz esto otro".
    #   - finally: "al final, pase lo que pase, haz esto".
    #   - recurso: algo limitado del computador, como una conexión abierta.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    #   - conexión: canal abierto para comunicarse con el lugar donde se guarda la información.
    # ───────────────────────────────────────────────────────────
    try:

        # ───────────────────────────────────────────────────────────
        # Elemento:           with open(RUTA_SCHEMA, 'r', encoding='utf-8') as archivo_sql
        # Comentario técnico: Abre el archivo schema.sql solo para leerlo.
        # Función técnica:    Poder leer el texto con las órdenes que crean las tablas.
        # Rol arquitectónico: Lectura del plano de la base de datos.
        # Diccionario:
        #   - with: bloque que abre un archivo y lo cierra solo al terminar, aunque haya un error.
        #   - open(): orden que abre un archivo.
        #   - 'r': modo "read", es decir, solo lectura.
        #   - encoding='utf-8': forma de leer el texto para que las tildes y la ñ se entiendan bien.
        #   - as archivo_sql: le pone el nombre "archivo_sql" al archivo abierto.
        #   - RUTA_SCHEMA: constante con la ruta del archivo schema.sql.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
        #   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
        #   - ruta: dirección de un archivo o de una carpeta.
        # ───────────────────────────────────────────────────────────
        with open(RUTA_SCHEMA, 'r', encoding='utf-8') as archivo_sql:

            # ───────────────────────────────────────────────────────────
            # Elemento:           script_sql = archivo_sql.read()
            # Comentario técnico: Lee todo el archivo y guarda su texto en una variable.
            # Función técnica:    Tener las órdenes SQL en memoria para ejecutarlas.
            # Rol arquitectónico: Paso 2 de la inicialización.
            # Diccionario:
            #   - read(): lee todo el contenido de un archivo como un solo texto.
            #   - script: conjunto de instrucciones escritas una tras otra.
            #   - memoria: espacio temporal del computador donde el programa guarda sus datos mientras corre.
            #   - script_sql: variable con el texto completo del archivo schema.sql.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - archivo_sql: nombre que recibe el archivo abierto.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - variable: nombre que guarda un dato para usarlo después.
            # ───────────────────────────────────────────────────────────
            script_sql = archivo_sql.read()

            # ───────────────────────────────────────────────────────────
            # Elemento:           conexion.executescript(script_sql)
            # Comentario técnico: Ejecuta de una sola vez todas las órdenes SQL del archivo.
            # Función técnica:    Crear las tablas y demás estructuras de la base de datos.
            # Rol arquitectónico: Paso 3: construye la base de datos.
            # Diccionario:
            #   - executescript: orden que ejecuta varias instrucciones SQL juntas.
            #   - Observación: se ejecuta en cada arranque; por eso el schema.sql debe usar "CREATE TABLE IF NOT EXISTS" para no fallar si la tabla ya existe.
            #   - conexion: variable que guarda el canal abierto con la base de datos.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - script_sql: variable con el texto completo del archivo schema.sql.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
            #   - variable: nombre que guarda un dato para usarlo después.
            # ───────────────────────────────────────────────────────────
            conexion.executescript(script_sql)

            # >>> INICIO ADENDO INCREMENTO COMPRAR DOCUMENTO — Migración segura de compras.resultado (RN22, RNF22)
            # ───────────────────────────────────────────────────────────
            # Elemento:           Verificación PRAGMA table_info(compras) y ALTER TABLE compras ADD COLUMN resultado
            # Comentario técnico: Consulta las columnas reales de la tabla compras; si falta "resultado" en una base previa del Incremento 6, la agrega con ALTER TABLE sin borrar datos.
            # Función técnica:    Garantizar compatibilidad en bases de datos ya creadas donde CREATE TABLE IF NOT EXISTS no modifica tablas existentes.
            # Rol arquitectónico: Cumple RN22 y RNF22 evitando recrear plataforma_legal.db y preservando intactas las tablas usuarios, plantillas y codigo_recuperacion.
            # Diccionario:
            #   - PRAGMA table_info(compras): orden de SQLite que devuelve la lista de columnas de la tabla compras.
            #   - ALTER TABLE ... ADD COLUMN: orden SQL que agrega una columna nueva a una tabla existente sin perder sus filas.
            #   - migración: ajuste controlado de la estructura de una base de datos existente conservando la información guardada.
            # ───────────────────────────────────────────────────────────
            columnas_compras = [
                fila["name"] for fila in conexion.execute("PRAGMA table_info(compras)").fetchall()
            ]
            if "resultado" not in columnas_compras:
                conexion.execute(
                    "ALTER TABLE compras ADD COLUMN resultado TEXT NOT NULL DEFAULT 'ÉXITO'"
                )
            # <<< FIN ADENDO INCREMENTO COMPRAR DOCUMENTO

            # >>> INICIO ADENDO INCREMENTO MIS COMPRAS — Migración idempotente de columnas históricas (RN07, RN08)
            # ───────────────────────────────────────────────────────────
            # Elemento:           ALTER TABLE compras ADD COLUMN ... para las 6 columnas históricas faltantes
            # Comentario técnico: Recorre la tupla de columnas históricas y agrega con ALTER TABLE únicamente aquellas que aún no existen en la tabla compras de la base de datos local.
            # Función técnica:    Actualizar bases de datos SQLite preexistentes sin borrar ni alterar registros previos de compras (RN07, RN08).
            # Rol arquitectónico: Migración segura e idempotente en la capa de persistencia durante inicializar_bd().
            # Diccionario:
            #   - ALTER TABLE ... ADD COLUMN: orden SQL que añade una columna nueva a una tabla existente conservando sus filas.
            #   - idempotente: operación que puede ejecutarse muchas veces produciendo siempre el mismo resultado sin fallar.
            # ───────────────────────────────────────────────────────────
            columnas_historicas_compras = (
                ("codigo_transaccion", "TEXT"),
                ("nombre_plantilla", "TEXT"),
                ("categoria_plantilla", "TEXT"),
                ("version_plantilla", "TEXT"),
                ("precio_pagado", "INTEGER"),
                ("fecha_hora", "TEXT"),
            )
            for nombre_col, tipo_col in columnas_historicas_compras:
                if nombre_col not in columnas_compras:
                    conexion.execute(
                        f"ALTER TABLE compras ADD COLUMN {nombre_col} {tipo_col}"
                    )
            # <<< FIN ADENDO INCREMENTO MIS COMPRAS

            # ───────────────────────────────────────────────────────────
            # Elemento:           conexion.commit()
            # Comentario técnico: Confirma los cambios hechos en la base de datos.
            # Función técnica:    Volver permanentes los cambios; sin esto podrían perderse.
            # Rol arquitectónico: Paso 4: cierre de la transacción.
            # Diccionario:
            #   - commit: confirma los cambios de una transacción.
            #   - transacción: grupo de cambios que se confirman todos juntos o ninguno.
            #   - conexion: variable que guarda el canal abierto con la base de datos.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - variable: nombre que guarda un dato para usarlo después.
            # ───────────────────────────────────────────────────────────
            conexion.commit()

            # ───────────────────────────────────────────────────────────
            # Elemento:           print("✅ Estructura de base de datos creada exitosamente.")
            # Comentario técnico: Muestra un mensaje de éxito en la consola.
            # Función técnica:    Avisar al programador que el schema.sql se ejecutó sin errores.
            # Rol arquitectónico: Mensaje informativo.
            # Diccionario:
            #   - print: orden que escribe un texto en la consola.
            #   - Observación: el mensaje sale en cada arranque, aunque las tablas ya existieran antes.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
            #   - consola: ventana de texto donde el programa muestra mensajes.
            # ───────────────────────────────────────────────────────────
            print("✅ Estructura de base de datos creada exitosamente.")

            # ───────────────────────────────────────────────────────────
            # Elemento:           _crear_administrador_interno()
            # Comentario técnico: Llama a la función que crea al administrador inicial.
            # Función técnica:    Asegurar que siempre exista al menos un administrador para entrar al sistema.
            # Rol arquitectónico: Paso 5: datos iniciales.
            # Diccionario:
            #   - llamar a una función: ordenar que se ejecute.
            #   - guion bajo (_) al inicio del nombre: costumbre de Python que indica "esta función es de uso interno, solo para este archivo".
            #   - administrador: usuario con permiso para gestionar el sistema.
            #   - _crear_administrador_interno: función que crea el administrador inicial si no existe.
            # ───────────────────────────────────────────────────────────
            _crear_administrador_interno()

    # ───────────────────────────────────────────────────────────
    # Elemento:           except sqlite3.Error as error
    # Comentario técnico: Atrapa cualquier error de la base de datos ocurrido en el bloque try.
    # Función técnica:    Mostrar el detalle de un error de la base de datos sin detener el programa; otros errores, como no encontrar schema.sql, no se atrapan aquí.
    # Rol arquitectónico: Manejo de errores técnicos.
    # Diccionario:
    #   - except: bloque que solo se ejecuta si hubo un error.
    #   - sqlite3.Error: tipo de error general de SQLite.
    #   - as error: le pone el nombre "error" al error atrapado para poder mostrarlo.
    #   - f-string: texto con una f delante que permite meter variables entre llaves. Ejemplo: f"Hola {nombre}".
    #   - Observación: esta función solo imprime el error; no le avisa a quien la llamó que falló.
    #   - print: orden que escribe un texto en la consola.
    #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    #   - consola: ventana de texto donde el programa muestra mensajes.
    # ───────────────────────────────────────────────────────────
    except sqlite3.Error as error:

        print(f"❌ Error al inicializar la base de datos: {error}")

    # ───────────────────────────────────────────────────────────
    # Elemento:           finally: conexion.close()
    # Comentario técnico: Bloque que se ejecuta siempre, haya o no error.
    # Función técnica:    Cerrar la conexión con la base de datos para no dejar recursos ocupados.
    # Rol arquitectónico: Cierre seguro de recursos.
    # Diccionario:
    #   - finally: "al final, pase lo que pase".
    #   - close(): cierra la conexión con la base de datos.
    #   - liberar recursos: devolverle al computador lo que se estaba usando.
    #   - conexion: variable que guarda el canal abierto con la base de datos.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - variable: nombre que guarda un dato para usarlo después.
    # ───────────────────────────────────────────────────────────
    finally:

        conexion.close()

# ── SECCIÓN 3: FUNCIÓN AUXILIAR (INTERNA) ────────────────────

# ───────────────────────────────────────────────────────────
# Elemento:           Función _crear_administrador_interno
# Comentario técnico: Crea al usuario administrador inicial si todavía no existe.
# Función técnica:    Llenar los datos del administrador, revisar que su correo no esté registrado y, si no lo está, registrarlo.
# Rol arquitectónico: Función de apoyo interna; solo la usa inicializar_bd.
# Diccionario:
#   - función auxiliar: función pequeña que ayuda a otra función principal.
#   - uso interno: pensada para usarse solo dentro de este archivo.
#   - guion bajo (_) al inicio del nombre: costumbre de Python para marcar el uso interno.
#   - def: palabra que crea una función; le siguen su nombre, paréntesis y dos puntos.
#   - _crear_administrador_interno: función que crea el administrador inicial si no existe.
# ───────────────────────────────────────────────────────────
def _crear_administrador_interno():

    # ───────────────────────────────────────────────────────────
    # Elemento:           admin = Usuario()
    # Comentario técnico: Crea un usuario nuevo y vacío.
    # Función técnica:    Tener un objeto donde guardar los datos del administrador.
    # Rol arquitectónico: Paso 1: crear el objeto.
    # Diccionario:
    #   - Usuario(): crea un objeto a partir de la clase Usuario.
    #   - objeto: una "copia real" creada a partir de un molde.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - admin: variable que guarda el objeto Usuario del administrador inicial.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - clase: molde que describe los datos y las acciones de los elementos que se crean con él.
    # ───────────────────────────────────────────────────────────
    admin = Usuario()

    # ───────────────────────────────────────────────────────────
    # Elemento:           admin.nombre_completo = "JHON BENAVIDES"
    # Comentario técnico: Asigna el nombre del administrador.
    # Función técnica:    Guardar el nombre que se verá en el sistema.
    # Rol arquitectónico: Dato fijo del administrador inicial.
    # Diccionario:
    #   - atributo: dato que pertenece a un objeto. Ejemplo: nombre_completo.
    #   - datos quemados: datos escritos directamente en el código, que no vienen de ningún formulario ni archivo de configuración.
    #   - admin: variable que guarda el objeto Usuario del administrador inicial.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - nombre_completo: atributo con el nombre del usuario.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - objeto: elemento concreto creado a partir de un molde del programa.
    # ───────────────────────────────────────────────────────────
    admin.nombre_completo = "JHON BENAVIDES"

    # ───────────────────────────────────────────────────────────
    # Elemento:           admin.correo_electronico = "JHONALEX315401@GMAIL.COM"
    # Comentario técnico: Asigna el correo del administrador.
    # Función técnica:    Guardar el correo con el que se inicia sesión; también sirve para saber si ya existe.
    # Rol arquitectónico: Dato fijo del administrador inicial.
    # Diccionario:
    #   - correo electrónico: identificador único de cada usuario; no puede repetirse.
    #   - datos quemados: datos escritos directamente en el código.
    #   - admin: variable que guarda el objeto Usuario del administrador inicial.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - correo_electronico: atributo con el correo del usuario.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - objeto: elemento concreto creado a partir de un molde del programa.
    #   - atributo: dato propio de un elemento del programa, como su nombre.
    # ───────────────────────────────────────────────────────────
    admin.correo_electronico = "JHONALEX315401@GMAIL.COM"

    # ───────────────────────────────────────────────────────────
    # Elemento:           admin.contrasena_plana = "12345678"
    # Comentario técnico: Asigna la contraseña inicial, escrita tal cual.
    # Función técnica:    Dar la contraseña con la que el administrador entrará por primera vez.
    # Rol arquitectónico: Dato fijo del administrador inicial. Al registrarse, el método registrar_usuario la convierte en hash antes de guardarla.
    # Diccionario:
    #   - contraseña plana: contraseña escrita normal, sin protección.
    #   - hash: texto calculado a partir de la contraseña, del cual no se puede recuperar la original. En la base de datos se guarda el hash y no la contraseña.
    #   - Observación de seguridad: dejar una contraseña escrita en el código no es recomendable, porque quien lea el archivo la ve. Lo ideal es leerla de una variable de entorno.
    #   - admin: variable que guarda el objeto Usuario del administrador inicial.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - contrasena_plana: atributo con la contraseña tal como se escribe, antes de protegerla.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa.
    #   - atributo: dato propio de un elemento del programa, como su nombre.
    # ───────────────────────────────────────────────────────────
    admin.contrasena_plana = "12345678"

    # ───────────────────────────────────────────────────────────
    # Elemento:           admin.rol = "ADMINISTRADOR"
    # Comentario técnico: Asigna el rol del usuario.
    # Función técnica:    Dar permisos de administrador, es decir, poder gestionar el catálogo y el sistema.
    # Rol arquitectónico: Dato que decide qué puede hacer el usuario.
    # Diccionario:
    #   - rol: tipo de usuario, como ADMINISTRADOR o CLIENTE; define sus permisos.
    #   - permiso: lo que se le deja hacer a un usuario.
    #   - admin: variable que guarda el objeto Usuario del administrador inicial.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - objeto: elemento concreto creado a partir de un molde del programa.
    # ───────────────────────────────────────────────────────────
    admin.rol = "ADMINISTRADOR"

    # ───────────────────────────────────────────────────────────
    # Elemento:           if not admin.validar_unicidad_correo()
    # Comentario técnico: Pregunta a la base de datos si ese correo ya está registrado; el "not" invierte la respuesta.
    # Función técnica:    Crear al administrador solo si NO existe, para no duplicarlo en cada arranque.
    # Rol arquitectónico: Decisión: crear o no crear.
    # Diccionario:
    #   - if: palabra que significa "si". Ejecuta lo de adentro solo si la condición es verdadera.
    #   - not: palabra que invierte una condición.
    #   - validar_unicidad_correo(): método de Usuario que busca si el correo ya existe en la base de datos.
    #   - unicidad: que algo no se repita.
    #   - Observación: el método devuelve True si el correo ya existe y False si no lo encuentra. Si la consulta falla, también devuelve False y se intenta registrar.
    #   - admin: variable que guarda el objeto Usuario del administrador inicial.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa.
    # ───────────────────────────────────────────────────────────
    if not admin.validar_unicidad_correo():

        # ───────────────────────────────────────────────────────────
        # Elemento:           admin.registrar_usuario()
        # Comentario técnico: Guarda al administrador en la base de datos.
        # Función técnica:    Crear el usuario; este método convierte la contraseña en hash antes de guardarla.
        # Rol arquitectónico: Escritura del administrador inicial.
        # Diccionario:
        #   - registrar_usuario(): método de Usuario que inserta una fila en la tabla usuarios.
        #   - hash: texto calculado a partir de la contraseña, del cual no se puede recuperar la original. En la base de datos se guarda el hash y no la contraseña.
        #   - admin: variable que guarda el objeto Usuario del administrador inicial.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
        #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - objeto: elemento concreto creado a partir de un molde del programa.
        # ───────────────────────────────────────────────────────────
        admin.registrar_usuario()

        # ───────────────────────────────────────────────────────────
        # Elemento:           print("✅ Administrador inicial creado con éxito.")
        # Comentario técnico: Muestra un mensaje de éxito en la consola.
        # Función técnica:    Avisar en la consola que terminó el paso de creación del administrador.
        # Rol arquitectónico: Mensaje informativo.
        # Diccionario:
        #   - print: orden que escribe un texto en la consola.
        #   - Observación: aquí no se revisa la respuesta de registrar_usuario(); el mensaje sale aunque el registro haya fallado.
        #   - consola: ventana de texto donde el programa muestra mensajes.
        # ───────────────────────────────────────────────────────────
        print("✅ Administrador inicial creado con éxito.")

    # ───────────────────────────────────────────────────────────
    # Elemento:           else: print("ℹ️ El Administrador ya estaba registrado.")
    # Comentario técnico: Rama que se ejecuta cuando el correo ya existía.
    # Función técnica:    Avisar que no se creó nada, para no duplicar al administrador.
    # Rol arquitectónico: Mensaje informativo del caso "ya existe".
    # Diccionario:
    #   - else: palabra que significa "en caso contrario".
    #   - print: orden que escribe un texto en la consola.
    #   - consola: ventana de texto donde el programa muestra mensajes.
    # ───────────────────────────────────────────────────────────
    else:

        print("ℹ️ El Administrador ya estaba registrado.")

# ── BLOQUE DE PRUEBA RÁPIDA ────────────────────────────────

# ───────────────────────────────────────────────────────────
# Elemento:           if __name__ == "__main__": inicializar_bd()
# Comentario técnico: Pregunta si este archivo se ejecutó directamente; si sí, crea la base de datos.
# Función técnica:    Permitir probar la creación de la base de datos escribiendo "python conexion.py", sin abrir toda la aplicación.
# Rol arquitectónico: Atajo de pruebas. Cuando otro archivo importa conexion.py, este bloque NO se ejecuta.
# Diccionario:
#   - __name__: variable especial de Python con el nombre del módulo actual.
#   - "__main__": valor que toma __name__ cuando el archivo se ejecuta directamente.
#   - importar: traer un archivo desde otro; en ese caso __name__ vale "conexion" y no "__main__".
#   - ==: pregunta "¿es igual a?".
#   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
#   - inicializar_bd: función que crea las tablas y el administrador inicial.
#   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
#   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
#   - conexión: canal abierto para comunicarse con el lugar donde se guarda la información.
#   - variable: nombre que guarda un dato para usarlo después.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
#   - módulo: archivo .py que se puede importar desde otro archivo.
# ───────────────────────────────────────────────────────────
if __name__ == "__main__":

    inicializar_bd()
# ═══════════════════════════════════════════════════════════

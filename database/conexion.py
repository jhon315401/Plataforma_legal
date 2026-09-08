# ===============================================================
# ARCHIVO:          conexion.py
# FUNCION:          Gestion de conexion e inicilizacion de la base de datos
# PROYECTO:         PMV plataforma Legal - SENA ADSO
# VERSION:          2.3 (Correccion de Modulo)

# importamos sqlite3 para poder crear y gestionar bases de datos SQLite.
import sqlite3

# Importamos os para trabajar con rutas, carpetas y funciones del sistema opertativo.
import os

# Importamos la libreria "sys" para comunicarnos con el entorno
# donde se esta ejecutando Python. Esta libreria permite acceder
# a informacion del programa y controlar ciertos aspecto de su ejecucion,
# como recibir argumentos desde la terminal, mostrar errores.
# o finalizar el programa manualmente.
# El modulo sys en Python es una libreria integrada que sirve para interactuar directamente
# con el sistema operativo y el interprete de Python
# Permite controlar la ejecucion del programa, leer datos desde la terminal y conocer
# informacion de la computadora donde corre el codigo.
import sys

# -- SECCION DE COMPATIBILIDAD DE RUTAS ---------------------------

# Guardamos en la varibale "directorio_actual" la ruta completa
# de la carpeta donde se encuentra este archivo Python.
#
# "__file__" representa el archivo actual
# "os.path.dirname()": es una funcion de la libreria integrada "os" que sirve para extraer la
# ruta del directorio (carpeta) que contiene a un archivo especifico.
# "os.path.abspath()" obtiene su ruta absoluta:  Es la ubicacion unica y exacta en la
# # computadora (ej. C:/usuarios/Proyecto/ mi_carpeta/ datos.csv o /home/user/Proyecto/
# mi_carpeta/datos.csv).
# resultado:    H:\Mi unidad\Plataforma_legal\database
directorio_actual = os.path.dirname(os.path.abspath(__file__))
print ("este es el directorio actual: ", directorio_actual)

# Obtenemos la carpeta raiz del proyecto.
# "os.path.dirname()" toma la ruta de "directorio_actual"
# y devuelve la carpeta superior que la contiene.
# resultado: H:\Mi unidad\Plataforma_Legal
directorio_raiz = os.path.dirname(directorio_actual)
print ("Este es el directorio raiz del proyecto: ", directorio_raiz)

# Agregamos la carpeta raiz del proyecto a la lista de rutas de Python
# Esto permite importar archivos o modulos que se encuentran
# en otras carpetas del proyecto.
#
#"sys.path" sirve para añadir una carpeta a la lista de rutas donde
# Python busca modulos y paquete para importar.
# Al ejectura esta linea, le indicas a python que
# ademas de busacr en sus carpeta internas,
# tambien revise dentro del directorio_raiz cuando escribas un import.
sys.path.append(directorio_raiz)

#Intentamos importar los modulos usando diferentes rutas.
# Esto permite que el programa funcione correctamente
# tanto si se ejecuta des la raiz del proyecto
# como si este archivo se ejectura de manera independiente.
try:
    # Forma 1:Cuando  Ejecutamos desde la raiz (app.py)
    
    # Importamos las constantes "RUTA_DB" y "RUTA_SCHEMA"
    # desde el archivo "config.py" que se encuentra
    # dentro de la carpeta "database".
    # Estas constantes almacenan las rutas de la base de datos
    # Y del archivo de estructura SQL del proyecto
    from database.config import RUTA_BD, RUTA_SCHEMA

    # Importamos la clase "Usuario" desde el modulo "usuario"
    # que se encuentra dentro de la carpeta "logic".
    # Esta clase normalmente contiene la logica y las funciones
    # relacionadas con la gestion de usuarios en el sistema.
    from logic.usuario import Usuario

# Si python no encuentra alguno de los modulos importados
# se genera el error "ModuleNotFoundError"
# Con "except" capturamos ese error para ejecutar
# una alternativa y evitar que el programa se detenga.
except ModuleNotFoundError:

    # Forma 2: Cuando ejecutamos este archivo solo para pruebas

    # Si el archivo se ejecuta de forma independiente y Python
    # no encuentra la carpeta "database", importamos directamente
    # las constantes desde "config.py" ubicado en el mismo nivel.
    # Esto sirve como una ruta alternativa para que el programa
    # siga funcionando correctamente durante pruebas o ejecuciones locales
    from config import RUTA_BD, RUTA_SCHEMA

    # Volvemos a importar la clase "Usuario" para asegurarnos
    # de que este disponible tambien en este metodo alternativo de importacion
    # Esto permite que el archivo funcione correctamente
    # incluso cuando se ejecuta de manera independiente.
    from logic.usuario import Usuario

# -- SECCION 1: GESTION DE CONEXION ---------------------

# Definimos una funcion llamada "obtener_coenxion"
# cuya tarea es crear y devolver una conexion con la base de datos SQLite.
def obtener_conexion():

    # Usa la ruta del archivo .db definida en config.py
    # Utilizamos la ruta de la base de datos almacenada
    # en la constante "RUTA_BD", definida previamente en el archivo de confifuracion.
    # "sqlite3.connect ()" abre la conexion con el archivo. db.
    conexion = sqlite3.connect(RUTA_BD)

    # Configuramos la conexion para que los resultados
    # de las consultas se puedan manejar como diccionarios.
    # Esto permite acceder a las columnas usando sus nombres en lugar de posiciones
    # numericas
    conexion.row_factory =sqlite3.Row

    # Devolvemos la conexion conexion crada para poder utilizarla
    # en otras partes del programa
    return conexion

# --- SECCION 2: INICIALIZACION INTEGRADA --------------------------

# Definimos la funcion "inicalizar_bd".
# Su objetivo es crear la estructura de la base de datos
# ejecutando el archivo "schema.sql"
def inicializar_bd():

    # Creamos una conexion con la base de datos
    # utilizando la funcion definidia anteriormente.
    conexion = obtener_conexion ()

    # Iniciamos un bloque "try" para intentar ejecutar
    # el proceso de inicializacion y poder manejar errores
    # en caso de que ocurran.
    try:

        # abrimos el archivo "schema.sql" en modo lectura ("r")
        # "encoding='utf-8" permiete leer correctamente
        # caracteres especiales como tildes o simbolos
        # "with open (...)" asegura que el archivo se cierre
        # automaticamente al finalizar su uso.
        with open (RUTA_SCHEMA, 'r', encoding='utf-8') as archivo_sql:

            # Leemos todo el contenido del archivo SQL
            # y lo guardamos en la variable "script_sql"
            script_sql = archivo_sql.read()

            # Ejecutamos todas las instrucciones SQL contenidas
            # En el archivo, como la creacion de tablas
            # y configuraciones de la base de datos.
            conexion.executescript(script_sql)

            # Guardamos los cambios realizados en la base de datos de forma permanente.
            conexion.commit()

            # Mostramos un mensaje en consola indicando que la estructura de la base de datos fue creada
            # fue creada correctamente.
            print("✔ Estructura de base de datos creada exitosamente.")

            # Llama a la creacion del admin automaticamente
            
            # Ejecutamos la funcion "_crear_administrador_interno()"
            # para crear automaticamente un usuario administrador
            # en la base de datos.
            # El nombre comienza con guion bajo (_) para indicar
            # que es una funcion de uso interno del modulo,
            # es decir, fue creada para ser utilizada solamente
            # dentro de este archivo y no desde otras partes del programa
            _crear_administrador_interno ()

    # Capturamos cualquier error relacionado
    # con SQLite para evitar que el programa falle
    # y mostrar un mensaje mas claro.
    except sqlite3.Error as error:

        # Mostramos el detalle del error ocurrido
        # durante la inicializacion de la base de datos.
        print (f"⚠ Error al inicializar la base de datos: {error}")

    # El bloque "finally" se ejecuta siempre,
    # ocurra o no un error
    # Aqui cerramos la conexion con la base de datos
    # Para liberar recursos y evitar problemas
    finally:

        # Cerramos la coenxion activa con la base de datos.
        conexion.close ()

# ------- SECCION 3: FUNCION AUXILIAR (INTERNA) -------------------------

# Definimos la funcion "_crear_administrador_interno ()"
# El guion bajo (_) al inicio del nombre indica que esta función
# fue diseñada para uso interno del modulo, es decir,
# no deberia  ser llamada directamente desde otros archivos
# su objetivo es crear automaticamente un usuario administrador
# cuando el sistema inicia por primera vez.
def _crear_administrador_interno ():

    # Creamos un nuevo objeto de la clase "Usuario".
    # Este objeto almacenara toda la informacion
    # del administrador que sera registrado.
    admin = Usuario ()

    # Asignamos el nombre completo del administrador.
    # Estos datos están escritos directamente en el codigo.
    # por este se conocen como "datos quemados" o datos fijos.
    admin.nombre_completo = "INSTRUCTOR BORIS"

    # Asignamos el correo electronico del administrador.
    # Este correo servira como identificador unico dentro del sistema.
    admin.correo_electronico = "vesgaboris3@gmail.com"

    # Guardamos la contraseña en texto plano temporalmente.
    # Normalmente, antes de alamcenarla en la base de datos.
    # el sistema deberia cifrarla para mayor seguridad
    admin.contrasena_plana = "Legalis@2026"

    # Definimos el rol de usuario.
    # El rol "ADMINISTRADOR" otorga permisos especiales para gestionar el sistema.
    admin.rol = "ADMINISTRADOR"

    # Verificamos si el correo ya existe en la base de datos.
    # "validar_unicidad_correo ()" comprueba si ya hay
    # un usuario registrado con ese mismo correo.
    # El "not" significa: "si el correo No existe", entonces se puede crear.
    if not admin.validar_unicidad_correo ():

        # Registramos el nuevo usuario administrador en la base de datos.
        admin.registrar_usuario()

        # Mostramos un mensaje indicando
        # que el administrador fue creado correctamente.
        print ("✅ Administrador inicial creado con exito.")

    # si el correo ya estaba registrado,
    # mostramos un mensaje informativo
    # para evitar crear usuario duplicados
    else:

        # Informamos que el administrador
        # ya existia previamente en el sistema.
        print("⚠ El administrador ya estaba registrado.")

# --- BLOQUE DE PRUEBA RAPIDA ----------------------------------

# "__name__" es una variable especial de Python
# Cuando este archivo se ejecuta directamente,
# Python asigna el valor "__main__" a "__name__"
# Esto permite diferenciar si el archivo
    # - Se ejecuta por si solo
    # - O si fue importado desde otro archivo.
# Si ejecuta el archivo directamente (ej. python mi_script):
    # Python le asigna el valor "__main__" a la variable __name__.
# Si el archivo es importado desde otro script (ej. import mi_script):
    # Python asigna a __name__ el nombre del archivo (sin la extension.py).

if __name__ == "__main__" :

    # LLamamos a la funcion "inicializar_bd()"
    # para crear la estructura de la base de datos
    # y configurar el sistema al iniciar el programa.
    inicializar_bd ()

# =============================================================================
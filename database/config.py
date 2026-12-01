# =============================================================

# config.py
#-------------------------------------------------------------
#modulo de configuracion global del sistema 

#este archivo centra las rutas utilizadas por la aplicacion
# permitiendo que cualquier modulo pueda acceder a archivos criticos
# (como la base de datos o scripts SQL) desde una unica fuente

# Ventajas:
# - evitar rutas herdcodeadas
# - facilita el mantenimiento del proyecto
# - permite mover la aplicacion entre equipos sin modificar codigo

# proyecto: PMV Plataforma legal LEGALIS - SENA ADSO

# Autor: Equipo de desarollo

# Verdion: 1.0

# ===================================================================

# Importancia de libreria "os" para poder interactuar con el sistema operativo
# permite relizar tareas comunes como leer carpetas, crear archivos, buscar rutas y ejecutar comendos del sistema
# sin importar el sistema operativo (Windows, Mac o Linux)
import os

#_____ SECCION 1: RUTAS DE ARCHIVOS _________________________
# Obtenemos la ruta de la carpeta donde se encuentra este archivo python
# "__file__" reperesentada el archivo actual y "os.path.dirname()"
# resultado: H:\Mi unidad\Plataforma_Legal\database
CARPETA_ACTUAL = os.path.dirname (__file__)
print (CARPETA_ACTUAL)

#Construimos la ruta completa de la base de datos
# "os.path..join()"  une las partes de una ruta  de forma segura
# para que funcine correctamente en cualquier sistema operativo
# resultado: H: \mi unidada\plataforma_legal \database\plataforma_legal.db
RUTA_BD = os.path.join (CARPETA_ACTUAL, 'Plataforma_legal.db')
print (RUTA_BD)

#Creamos la ruta completa del archivo "achema.sql"
# el cual normalmente contiene las instrucciones SQL
# necesarias para crear las tablas y estructura de la base de datos 
# resultado: H \Mi unida\plataforma_legal\database\shema.sql
RUTA_SCHEMA = os.path.join (CARPETA_ACTUAL, 'schema.sql')
print (RUTA_SCHEMA)

# _____ SECCION 2: CONFIGURACION DEL SERVIDOR SMTP (CU-003) _________
# Constantes utilizadas para el envio de codigos de verificacion
# de 6 digitos por correo electronico durante la recuperacion de contrasena.
SMTP_SERVIDOR = 'smtp.gmail.com'
SMTP_PUERTO = 587
SMTP_CORREO = 'jhon315401@gmail.com'
SMTP_CONTRASENA = 'pleq joxv gsxu nkpz'

#===============================================================
# NOTA PARA EL APRENDIZ
# Centralizar estos datos evita errores de la ruta al mover el proyecto de carpeta
#==============================================================
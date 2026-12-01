# ═══════════════════════════════════════════════════════════
# ARCHIVO:    app.py
# FUNCIÓN:    Punto de entrada de la aplicación web Flask (rutas generales, registro, ingreso y cierre de sesión)
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.1 (Comentarios en lenguaje sencillo para aprendizaje)
# ═══════════════════════════════════════════════════════════
#
# ¿Qué hace este archivo?
# Es el archivo que se ejecuta para encender la página web de Legalis.
# Crea la aplicación, prepara la base de datos, conecta el grupo de rutas del
# catálogo y define las rutas básicas: inicio, registro de clientes, ingreso,
# cierre de sesión y las páginas informativas.
#
# Palabras que se repiten en este archivo:
#   - ruta: dirección web que el navegador pide. Ejemplo: /registro.
#   - función de ruta: función de Python que atiende una ruta y decide qué pantalla mostrar.
#   - Usuario: clase del Modelo (logic/usuario.py) con los datos y las reglas de un usuario.
#   - GET / POST: GET pide una pantalla; POST envía datos de un formulario para procesarlos.
#   - flash: guarda un aviso corto (éxito o error) que se muestra en la siguiente pantalla.
#   - redirect + url_for: ordenan al navegador ir a otra ruta (url_for calcula la dirección por el nombre de la función).
#   - sesión: memoria temporal de cada usuario que inició sesión.
# ═══════════════════════════════════════════════════════════

# ───────────────────────────────────────────────────────────
# Elemento:           import sys
# Comentario técnico: Trae la herramienta de Python para hablar con el intérprete, que es el programa que ejecuta el código.
# Función técnica:    Permite configurar la consola donde el programa escribe sus mensajes.
# Rol arquitectónico: Preparación del entorno antes de arrancar la aplicación.
# Diccionario:
#   - import: palabra de Python que significa "traer una herramienta ya hecha para usarla aquí".
#   - sys: herramienta de Python para controlar cómo se ejecuta el programa.
#   - intérprete: programa que lee el código Python y lo ejecuta línea por línea.
#   - consola: ventana de texto donde el programa muestra mensajes.
# ───────────────────────────────────────────────────────────
import sys

# ───────────────────────────────────────────────────────────
# Elemento:           if sys.stdout and hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')
# Comentario técnico: Pregunta si la salida normal de la consola existe y se puede reconfigurar; si sí, la pone en UTF-8.
# Función técnica:    Que las tildes, la ñ y los símbolos (como ✅) se vean bien en los mensajes de la consola.
# Rol arquitectónico: Compatibilidad: evita errores en consolas que no permiten esta configuración.
# Diccionario:
#   - if: palabra que significa "si". Ejecuta lo de adentro solo si la condición es verdadera.
#   - and: palabra que significa "y": deben cumplirse las dos condiciones.
#   - sys.stdout: "salida normal" de la consola; ahí se escriben los mensajes de print.
#   - hasattr: pregunta "¿este objeto tiene esta función o dato?".
#   - reconfigure: cambia la configuración de la salida.
#   - UTF-8: forma de guardar texto que entiende tildes, ñ y símbolos.
# ───────────────────────────────────────────────────────────
if sys.stdout and hasattr(sys.stdout, 'reconfigure'):

    sys.stdout.reconfigure(encoding='utf-8')

# ───────────────────────────────────────────────────────────
# Elemento:           if sys.stderr and hasattr(sys.stderr, 'reconfigure'): sys.stderr.reconfigure(encoding='utf-8')
# Comentario técnico: Hace lo mismo que el bloque anterior, pero para la salida de errores de la consola.
# Función técnica:    Que los mensajes de error con tildes o ñ no se vean dañados.
# Rol arquitectónico: Compatibilidad: evita errores en consolas que no permiten esta configuración.
# Diccionario:
#   - sys.stderr: "salida de errores" de la consola; ahí se escriben los mensajes de error.
#   - UTF-8: forma de guardar texto que entiende tildes, ñ y símbolos.
# ───────────────────────────────────────────────────────────
if sys.stderr and hasattr(sys.stderr, 'reconfigure'):

    sys.stderr.reconfigure(encoding='utf-8')

# ───────────────────────────────────────────────────────────
# Elemento:           from flask import Flask, render_template, request, redirect, url_for, flash, session
# Comentario técnico: Trae siete herramientas de Flask, el programa que convierte este proyecto en una página web.
# Función técnica:    Dar a este archivo lo necesario para crear la aplicación, recibir datos, mostrar pantallas, redirigir y manejar la sesión.
# Rol arquitectónico: Dependencia principal del framework web.
# Diccionario:
#   - Flask: herramienta de Python para crear páginas web; también es el nombre de la clase que crea la aplicación.
#   - render_template: arma una pantalla HTML combinando un molde (carpeta templates) con datos.
#   - request: contiene todo lo que el navegador envió (formularios, método GET o POST).
#   - redirect: ordena al navegador ir a otra dirección.
#   - url_for: calcula la dirección de una función de ruta por su nombre.
#   - flash: guarda un aviso temporal para la siguiente pantalla.
#   - session: memoria temporal de cada usuario que inició sesión.
#   - # type: ignore: nota para el editor de código: "no marques advertencias en esta línea".
#   - HTML: lenguaje con el que se escriben las páginas web.
# ───────────────────────────────────────────────────────────
from flask import Flask, render_template, request, redirect, url_for, flash, session # type: ignore

# ==============================================================
# IMPORTS — INCREMENTO: REGISTRAR CLIENTE
# ==============================================================

# ───────────────────────────────────────────────────────────
# Elemento:           from database.config import RUTA_BD, RUTA_SCHEMA
# Comentario técnico: Trae dos constantes con las rutas de la base de datos y del archivo schema.sql.
# Función técnica:    Dejar disponibles las rutas de la base de datos para este archivo.
# Rol arquitectónico: Une app.py con la configuración central del proyecto.
# Diccionario:
#   - constante: dato en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - RUTA_BD: ruta del archivo .db, que es la base de datos.
#   - RUTA_SCHEMA: ruta del archivo schema.sql, que describe las tablas.
#   - Observación: en este archivo estas dos constantes se importan pero no se usan más abajo; quien las usa de verdad es conexion.py.
# ───────────────────────────────────────────────────────────
from database.config import RUTA_BD, RUTA_SCHEMA

# ───────────────────────────────────────────────────────────
# Elemento:           from database.conexion import inicializar_bd
# Comentario técnico: Trae la función que crea las tablas de la base de datos y el administrador inicial.
# Función técnica:    Asegurar que la base de datos esté lista antes de atender usuarios.
# Rol arquitectónico: Une app.py con la capa de base de datos.
# Diccionario:
#   - inicializar_bd: función de conexion.py que ejecuta schema.sql y crea al administrador si no existe.
#   - tabla: como una hoja de Excel: filas (registros) y columnas (datos).
# ───────────────────────────────────────────────────────────
from database.conexion import inicializar_bd

# ───────────────────────────────────────────────────────────
# Elemento:           from logic.usuario import Usuario
# Comentario técnico: Trae la clase Usuario, que es el Modelo de los usuarios.
# Función técnica:    Usar sus validaciones y su guardado desde las rutas de registro e ingreso.
# Rol arquitectónico: Une app.py con el Modelo (arquitectura MVC).
# Diccionario:
#   - clase: molde para crear objetos. La clase Usuario es el molde de un usuario del sistema.
#   - objeto: una "copia real" creada a partir de un molde.
#   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
#   - MVC: forma de organizar un programa en Modelo, Vista y Controlador.
# ───────────────────────────────────────────────────────────
from logic.usuario import Usuario

# ───────────────────────────────────────────────────────────
# Elemento:           app = Flask(__name__)
# Comentario técnico: Crea la aplicación web y la guarda en la variable "app".
# Función técnica:    Es el objeto central: aquí se registran las rutas, la configuración y el servidor.
# Rol arquitectónico: Corazón de la aplicación Flask.
# Diccionario:
#   - Flask(): crea una aplicación web.
#   - __name__: variable especial de Python con el nombre del archivo actual; Flask la usa para saber dónde buscar las carpetas templates y static.
#   - variable: nombre que guarda un dato para usarlo después.
# ───────────────────────────────────────────────────────────
app = Flask(__name__)

# ───────────────────────────────────────────────────────────
# Elemento:           app.secret_key = 'Legalis@SENA@2026#PMV'
# Comentario técnico: Define la clave secreta de la aplicación.
# Función técnica:    Flask la usa para firmar las cookies de la sesión; así nadie puede cambiar a mano los datos de sesión.
# Rol arquitectónico: Seguridad de las sesiones de usuario.
# Diccionario:
#   - clave secreta: texto que solo debe conocer el servidor.
#   - cookie: archivo pequeño que el navegador guarda; aquí guarda la sesión.
#   - firmar: agregar una marca que permite detectar si alguien alteró el dato.
#   - Observación de seguridad: la clave está escrita en el código. En un sistema real debe leerse de una variable de entorno o de un archivo protegido, que no se suba a git.
# ───────────────────────────────────────────────────────────
app.secret_key = 'Legalis@SENA@2026#PMV'

# ───────────────────────────────────────────────────────────
# Elemento:           with app.app_context(): inicializar_bd()
# Comentario técnico: Abre el contexto de la aplicación y llama a la función que prepara la base de datos.
# Función técnica:    Crear las tablas y el administrador inicial cada vez que se enciende la aplicación.
# Rol arquitectónico: Arranque: prepara los datos antes de recibir peticiones.
# Diccionario:
#   - with: bloque que abre algo y lo cierra solo al terminar.
#   - app.app_context(): "ambiente" de la aplicación; algunas herramientas de Flask solo funcionan dentro de él.
#   - inicializar_bd(): función que ejecuta schema.sql y crea al administrador si no existe.
# ───────────────────────────────────────────────────────────
with app.app_context():
    inicializar_bd()

# >>> INICIO ADENDO INCREMENTO 4 — CU-04 Gestionar catálogo (Controlador)

# ───────────────────────────────────────────────────────────
# Elemento:           from controllers.catalogo import catalogo_bp y app.register_blueprint(catalogo_bp)
# Comentario técnico: Trae el grupo de rutas del catálogo y lo conecta a la aplicación.
# Función técnica:    Activar las rutas /gestionar-catalogo/... definidas en controllers/catalogo.py.
# Rol arquitectónico: Une la aplicación con el Controlador del CU-04 (Gestionar catálogo).
# Diccionario:
#   - Blueprint: grupo de rutas que se arma en un archivo aparte y luego se conecta a la aplicación principal.
#   - catalogo_bp: variable que guarda ese grupo.
#   - register_blueprint: orden de Flask que conecta el grupo a la aplicación.
#   - CU-04: caso de uso 4, una tarea que el sistema permite hacer.
#   - Observación: se conecta después de preparar la base de datos.
# ───────────────────────────────────────────────────────────
from controllers.catalogo import catalogo_bp
app.register_blueprint(catalogo_bp)
# <<< FIN ADENDO INCREMENTO 4

# ==============================================================
# RUTAS — INCREMENTO: REGISTRAR CLIENTE
# ==============================================================

# ───────────────────────────────────────────────────────────
# Elemento:           @app.route('/registro', methods=['GET', 'POST']) y def registro()
# Comentario técnico: Conecta la ruta /registro con la función registro, que atiende tanto GET como POST.
# Función técnica:    Con GET muestra el formulario de registro; con POST recibe, revisa y guarda los datos de un cliente nuevo.
# Rol arquitectónico: Función de ruta del registro de clientes.
# Diccionario:
#   - decorador: línea que empieza con @ y le agrega un comportamiento a la función que está debajo.
#   - @app.route(...): conecta una dirección web con una función.
#   - methods=['GET', 'POST']: lista de formas de pedido que acepta la ruta.
#   - GET: pedir una pantalla.
#   - POST: enviar datos de un formulario para procesarlos.
#   - def: palabra de Python que significa "definir una función".
#   - endpoint: nombre interno de una ruta; aquí es "registro", el mismo nombre de la función, y se usa en url_for('registro').
# ───────────────────────────────────────────────────────────
@app.route('/registro', methods=['GET', 'POST'])
def registro():

    # ───────────────────────────────────────────────────────────
    # Elemento:           if session.get('cliente_id'): return redirect(url_for('inicio'))
    # Comentario técnico: Pregunta si ya hay un usuario con sesión iniciada; si sí, lo manda a la página de inicio.
    # Función técnica:    Evitar que alguien que ya ingresó vuelva a ver el formulario de registro.
    # Rol arquitectónico: Primera revisión de la ruta.
    # Diccionario:
    #   - session.get('cliente_id'): lee de la sesión el número del usuario; si no hay sesión, devuelve None (nada).
    #   - 'cliente_id': clave con la que se guarda el número del usuario en la sesión.
    #   - redirect: ordena al navegador ir a otra dirección.
    #   - url_for('inicio'): calcula la dirección de la función inicio.
    #   - return: termina la función y entrega un resultado.
    # ───────────────────────────────────────────────────────────
    if session.get('cliente_id'):

        return redirect(url_for('inicio'))

    # ───────────────────────────────────────────────────────────
    # Elemento:           if request.method == 'GET': return render_template('registro.html')
    # Comentario técnico: Pregunta si el navegador solo está pidiendo la pantalla; si sí, muestra el formulario vacío.
    # Función técnica:    Mostrar registro.html la primera vez que el usuario entra a /registro.
    # Rol arquitectónico: Rama de "mostrar formulario".
    # Diccionario:
    #   - request.method: forma en que el navegador hizo el pedido ('GET' o 'POST').
    #   - ==: pregunta "¿es igual a?".
    #   - render_template('registro.html'): arma la pantalla con el molde registro.html de la carpeta templates.
    # ───────────────────────────────────────────────────────────
    if request.method == 'GET':
        return render_template('registro.html')

    # ───────────────────────────────────────────────────────────
    # Elemento:           if request.method == 'POST':
    # Comentario técnico: Pregunta si el navegador envió el formulario.
    # Función técnica:    Abrir el bloque que procesa y guarda los datos del cliente nuevo.
    # Rol arquitectónico: Rama de "procesar formulario".
    # Diccionario:
    #   - POST: forma de enviar datos de un formulario al servidor para procesarlos.
    # ───────────────────────────────────────────────────────────
    if request.method == 'POST':

        # ───────────────────────────────────────────────────────────
        # Elemento:           usuario = Usuario()
        # Comentario técnico: Crea un usuario nuevo y vacío.
        # Función técnica:    Tener un objeto donde guardar y validar los datos del formulario.
        # Rol arquitectónico: Paso 1: crear el objeto del Modelo.
        # Diccionario:
        #   - Usuario(): crea un objeto a partir de la clase Usuario.
        #   - objeto: una "copia real" creada a partir de un molde.
        #   - variable: nombre que guarda un dato para usarlo después.
        # ───────────────────────────────────────────────────────────
        usuario = Usuario()

        # ───────────────────────────────────────────────────────────
        # Elemento:           usuario.nombre_completo, correo_electronico, confirmar_correo, contrasena_plana, confirmar_contrasena y rol
        # Comentario técnico: Lee los campos del formulario y los guarda en los atributos del usuario.
        # Función técnica:    Nombre y correos se limpian de espacios y se pasan a MAYÚSCULAS; las contraseñas se guardan tal cual; el rol siempre es CLIENTE.
        # Rol arquitectónico: Paso 2: cargar los datos del formulario en el Modelo.
        # Diccionario:
        #   - request.form: los campos del formulario enviados con POST.
        #   - .get('campo', ''): busca el campo; si no llegó, devuelve '' (texto vacío).
        #   - strip(): borra los espacios del inicio y del final de un texto.
        #   - upper(): convierte un texto a MAYÚSCULAS. Así "Ana@Mail.com" y "ana@mail.com" se tratan como el mismo correo.
        #   - atributo: dato que pertenece a un objeto. Ejemplo: usuario.nombre_completo.
        #   - contrasena_plana: la contraseña escrita normal, sin proteger; el Modelo la convierte en hash antes de guardarla.
        #   - rol="CLIENTE": todo el que se registra por esta ruta queda como cliente, nunca como administrador.
        # ───────────────────────────────────────────────────────────
        usuario.nombre_completo     = request.form.get('nombre_completo', '').strip().upper()
        usuario.correo_electronico  = request.form.get('correo_electronico', '').strip().upper()
        usuario.confirmar_correo = request.form.get('confirmar_correo', '').strip().upper()
        usuario.contrasena_plana    = request.form.get('contrasena', '')
        usuario.confirmar_contrasena = request.form.get('confirmar_contrasena', '')
        usuario.rol="CLIENTE"

        # ───────────────────────────────────────────────────────────
        # Elemento:           usuario.aceptacion_terminos = request.form.get('aceptacion_terminos')
        # Comentario técnico: Lee la casilla de aceptar términos y condiciones, sin valor por defecto.
        # Función técnica:    El navegador envía 'on' si la casilla está marcada, y no envía nada si no lo está (entonces vale None).
        # Rol arquitectónico: Paso 3: aceptación de términos, que el Modelo valida.
        # Diccionario:
        #   - casilla (checkbox): cuadrito que se marca con un clic.
        #   - 'on': valor que envía el navegador cuando la casilla está marcada.
        #   - None: significa "nada"; aquí, casilla sin marcar.
        # ───────────────────────────────────────────────────────────
        usuario.aceptacion_terminos = request.form.get('aceptacion_terminos')

        # ───────────────────────────────────────────────────────────
        # Elemento:           obligatorio, vacio = usuario.validar_obligatoriedad()
        # Comentario técnico: Le pide al Modelo que revise que los campos obligatorios no estén vacíos.
        # Función técnica:    Obtener si la revisión pasó (True o False) y, si no, el mensaje de error.
        # Rol arquitectónico: Paso 4: primera validación.
        # Diccionario:
        #   - validar_obligatoriedad(): método de Usuario que revisa campos vacíos.
        #   - desempaquetar: sacar cada valor de una tupla y guardarlo en su propia variable.
        #   - tupla: grupo de valores entre paréntesis que no se puede modificar. Ejemplo: (False, "mensaje").
        #   - obligatorio: True si todo está lleno; False si falta algo.
        #   - vacio: mensaje de error cuando algo falta.
        # ───────────────────────────────────────────────────────────
        obligatorio, vacio= usuario.validar_obligatoriedad()

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not obligatorio: flash(vacio, 'excepcion') y return redirect(url_for('registro'))
        # Comentario técnico: Si la revisión falló, guarda el mensaje de error y devuelve al usuario al formulario de registro.
        # Función técnica:    Mostrar el error y dejar que el usuario lo corrija.
        # Rol arquitectónico: Salida por error en la validación 1.
        # Diccionario:
        #   - not: palabra que invierte una condición; "not obligatorio" es verdadero si obligatorio es False.
        #   - flash(mensaje, 'excepcion'): guarda un aviso temporal; 'excepcion' lo marca como error.
        #   - redirect(url_for('registro')): ordena al navegador ir otra vez a /registro.
        # ───────────────────────────────────────────────────────────
        if not obligatorio:

            flash(vacio, 'excepcion')

            return redirect(url_for('registro'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           formato, no_valido = usuario.validar_formato_correo()
        # Comentario técnico: Le pide al Modelo que revise que el correo tenga un formato básico válido.
        # Función técnica:    Obtener si pasó (True o False) y, si no, el mensaje de error. Hoy la revisión comprueba que tenga el símbolo @.
        # Rol arquitectónico: Paso 5: segunda validación.
        # Diccionario:
        #   - formato: True si el formato es válido; False si no.
        #   - no_valido: None cuando todo está bien; un mensaje cuando falla.
        #   - asignación múltiple: guardar los dos valores de una tupla en dos variables en una sola línea.
        # ───────────────────────────────────────────────────────────
        formato, no_valido= usuario.validar_formato_correo()

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not formato: flash(no_valido, 'excepcion') y return redirect(url_for('registro'))
        # Comentario técnico: Si el formato no es válido, guarda el mensaje de error y devuelve al usuario al formulario.
        # Función técnica:    Pedirle al usuario que corrija el correo.
        # Rol arquitectónico: Salida por error en la validación 2.
        # Diccionario:
        #   - flash: guarda un aviso temporal para la siguiente pantalla.
        #   - redirect: ordena al navegador ir a otra dirección.
        # ───────────────────────────────────────────────────────────
        if not formato:

            flash(no_valido, 'excepcion')

            return redirect(url_for('registro'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           coincidencia, no_coinciden = usuario.validar_coincidencia()
        # Comentario técnico: Le pide al Modelo que compare el correo con su confirmación y la contraseña con su confirmación.
        # Función técnica:    Asegurar que el usuario no se equivocó al escribir.
        # Rol arquitectónico: Paso 6: tercera validación.
        # Diccionario:
        #   - coincidencia: True si los pares coinciden; False si alguno no.
        #   - no_coinciden: None cuando todo está bien; un mensaje cuando hay diferencia.
        # ───────────────────────────────────────────────────────────
        coincidencia, no_coinciden=usuario.validar_coincidencia()

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not coincidencia: flash(no_coinciden, 'excepcion') y return redirect(url_for('registro'))
        # Comentario técnico: Si algo no coincide, guarda el mensaje y devuelve al usuario al formulario.
        # Función técnica:    Pedirle al usuario que corrija los datos que no coinciden.
        # Rol arquitectónico: Salida por error en la validación 3.
        # Diccionario:
        #   - flash: guarda un aviso temporal para la siguiente pantalla.
        # ───────────────────────────────────────────────────────────
        if not coincidencia:

            flash(no_coinciden, 'excepcion')

            return redirect(url_for('registro'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           longitud, muy_corta = usuario.validar_long_contrasena()
        # Comentario técnico: Le pide al Modelo que revise que la contraseña tenga al menos 8 caracteres.
        # Función técnica:    Obligar a usar contraseñas de una longitud mínima.
        # Rol arquitectónico: Paso 7: cuarta validación.
        # Diccionario:
        #   - longitud: True si la contraseña cumple el mínimo; False si no.
        #   - muy_corta: None cuando todo está bien; un mensaje cuando es muy corta.
        #   - carácter: una letra, número o símbolo dentro de un texto.
        # ───────────────────────────────────────────────────────────
        longitud, muy_corta=usuario.validar_long_contrasena()

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not longitud: flash(muy_corta, 'excepcion') y return redirect(url_for('registro'))
        # Comentario técnico: Si la contraseña es muy corta, guarda el mensaje y devuelve al usuario al formulario.
        # Función técnica:    Pedirle al usuario una contraseña más larga.
        # Rol arquitectónico: Salida por error en la validación 4.
        # Diccionario:
        #   - flash: guarda un aviso temporal para la siguiente pantalla.
        # ───────────────────────────────────────────────────────────
        if not longitud:

            flash(muy_corta, 'excepcion')

            return redirect(url_for('registro'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           existe = usuario.validar_unicidad_correo()
        # Comentario técnico: Le pide al Modelo que consulte la base de datos para saber si el correo ya está registrado.
        # Función técnica:    Evitar dos cuentas con el mismo correo.
        # Rol arquitectónico: Paso 8: quinta validación, con consulta a la base de datos.
        # Diccionario:
        #   - unicidad: que algo no se repita.
        #   - existe: True si el correo ya está registrado; False si está libre.
        # ───────────────────────────────────────────────────────────
        existe= usuario.validar_unicidad_correo()

        # ───────────────────────────────────────────────────────────
        # Elemento:           if existe: flash(...) y return redirect(url_for('registro'))
        # Comentario técnico: Si el correo ya existe, guarda el mensaje y devuelve al usuario al formulario.
        # Función técnica:    Pedirle al usuario que use un correo diferente.
        # Rol arquitectónico: Salida por error en la validación 5.
        # Diccionario:
        #   - if existe: se ejecuta solo si existe vale True.
        #   - flash('texto', 'excepcion'): guarda ese texto como aviso de error.
        # ───────────────────────────────────────────────────────────
        if existe:

            flash('El Correo electrónico ya se encuentra registrado, ingrese uno diferente', 'excepcion')

            return redirect(url_for('registro'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           else: exito = usuario.registrar_usuario()
        # Comentario técnico: Rama "en caso contrario": el correo está libre, así que le pide al Modelo que guarde al usuario.
        # Función técnica:    Insertar el usuario nuevo en la tabla usuarios; la contraseña se guarda como hash.
        # Rol arquitectónico: Paso 9: escritura en la base de datos.
        # Diccionario:
        #   - else: palabra que significa "en caso contrario" (cuando el if anterior no se cumplió).
        #   - registrar_usuario(): método de Usuario que inserta la fila en la base de datos.
        #   - hash: versión cifrada y sin vuelta atrás de la contraseña.
        #   - exito: True si se guardó; False si hubo un error.
        # ───────────────────────────────────────────────────────────
        else:

            exito=usuario.registrar_usuario()

            # ───────────────────────────────────────────────────────────
            # Elemento:           if not exito: flash(...) y return redirect(url_for('registro'))
            # Comentario técnico: Si no se pudo guardar, avisa de un error de conexión y devuelve al usuario al formulario.
            # Función técnica:    Pedirle al usuario que intente más tarde.
            # Rol arquitectónico: Salida por error de base de datos.
            # Diccionario:
            #   - not exito: verdadero si exito es False.
            # ───────────────────────────────────────────────────────────
            if not exito:

                flash('Error de conexión con el servidor. Por favor intente más tarde', 'excepcion')

                return redirect(url_for('registro'))

            # ───────────────────────────────────────────────────────────
            # Elemento:           else: flash("¡Registro exitoso! ...", 'exito') y return render_template('registro.html')
            # Comentario técnico: Si se guardó bien, guarda el aviso de éxito y vuelve a mostrar la pantalla de registro.
            # Función técnica:    Confirmar "Registro exitoso" y avisar que ya puede iniciar sesión.
            # Rol arquitectónico: Respuesta de éxito.
            # Diccionario:
            #   - 'exito': tipo de aviso para mostrarlo como éxito.
            #   - render_template: arma la pantalla con un molde HTML. Aquí no usa redirect: muestra directamente la pantalla.
            # ───────────────────────────────────────────────────────────
            else:

                flash("¡Registro exitoso! Ya puedes iniciar sesión.", 'exito')

                return render_template('registro.html')

# ==============================================================
# RUTA:INICIO - INDEX
# ==============================================================

# ───────────────────────────────────────────────────────────
# Elemento:           @app.route('/') y def inicio()
# Comentario técnico: Conecta la ruta raíz "/" (la página principal) con la función inicio.
# Función técnica:    Mostrar la página principal del sitio con la pantalla index.html.
# Rol arquitectónico: Función de ruta de la página principal.
# Diccionario:
#   - '/': ruta raíz; es la dirección que se abre al entrar al sitio.
#   - endpoint: nombre interno de la ruta; aquí es "inicio" y se usa en url_for('inicio').
#   - render_template('index.html'): arma la pantalla con el molde index.html de la carpeta templates.
#   - return: termina la función y entrega la pantalla al navegador.
# ───────────────────────────────────────────────────────────
@app.route('/')
def inicio():
    return render_template('index.html')

# ==============================================================
# RUTA:PREGUNTAS FRECUENTES
# ==============================================================

# ───────────────────────────────────────────────────────────
# Elemento:           @app.route('/preguntas') y def preguntas()
# Comentario técnico: Conecta la ruta /preguntas con la función preguntas.
# Función técnica:    Mostrar la pantalla de preguntas frecuentes (preguntas.html).
# Rol arquitectónico: Función de ruta de una página informativa.
# Diccionario:
#   - render_template: arma la pantalla HTML combinando un molde (carpeta templates) con datos; usa el motor Jinja2.
#   - Jinja2: herramienta que permite poner datos dentro de los moldes HTML.
#   - return: termina la función y entrega la pantalla al navegador.
# ───────────────────────────────────────────────────────────
@app.route('/preguntas')
def preguntas():

    return render_template('preguntas.html')

# ==============================================================
# RUTA: QUIÉNES SOMOS (IDENTIDAD INSTITUCIONAL)
# ==============================================================

# ───────────────────────────────────────────────────────────
# Elemento:           @app.route('/nosotros') y def nosotros()
# Comentario técnico: Conecta la ruta /nosotros con la función nosotros.
# Función técnica:    Mostrar la pantalla "Quiénes somos" (nosotros.html).
# Rol arquitectónico: Función de ruta de una página informativa.
# Diccionario:
#   - render_template: arma la pantalla HTML con un molde de la carpeta templates.
#   - return: termina la función y entrega la pantalla al navegador.
# ───────────────────────────────────────────────────────────
@app.route('/nosotros')
def nosotros():

    return render_template('nosotros.html')

# ==============================================================
# RUTA: POLÍTICA DE PRIVACIDAD (LEGAL)
# ==============================================================

# ───────────────────────────────────────────────────────────
# Elemento:           @app.route('/privacidad') y def privacidad()
# Comentario técnico: Conecta la ruta /privacidad con la función privacidad.
# Función técnica:    Mostrar la política de privacidad (privacidad.html).
# Rol arquitectónico: Función de ruta de una página legal.
# Diccionario:
#   - política de privacidad: texto legal que explica cómo se usan y protegen los datos personales.
#   - render_template: arma la pantalla HTML con un molde de la carpeta templates.
#   - return: termina la función y entrega la pantalla al navegador.
# ───────────────────────────────────────────────────────────
@app.route('/privacidad')
def privacidad():

    return render_template('privacidad.html')

# ==============================================================
# RUTA: TÉRMINOS Y CONDICIONES (LEGAL)
# ==============================================================

# ───────────────────────────────────────────────────────────
# Elemento:           @app.route('/terminos') y def terminos()
# Comentario técnico: Conecta la ruta /terminos con la función terminos.
# Función técnica:    Mostrar los términos y condiciones (terminos.html).
# Rol arquitectónico: Función de ruta de una página legal.
# Diccionario:
#   - términos y condiciones: reglas que el usuario acepta al usar el sitio.
#   - render_template: arma la pantalla HTML con un molde de la carpeta templates.
#   - return: termina la función y entrega la pantalla al navegador.
# ───────────────────────────────────────────────────────────
@app.route('/terminos')
def terminos():

    return render_template('terminos.html')

# ==============================================================
# RUTAS TEMPORALES
# ==============================================================

# ───────────────────────────────────────────────────────────
# Elemento:           @app.route('/ingreso', methods=['GET', 'POST']) y def ingreso()
# Comentario técnico: Conecta la ruta /ingreso con la función ingreso, que atiende GET y POST.
# Función técnica:    Con GET muestra el formulario de ingreso; con POST revisa las credenciales y, si son correctas, inicia la sesión.
# Rol arquitectónico: Función de ruta del inicio de sesión.
# Diccionario:
#   - credenciales: el correo y la contraseña con los que un usuario se identifica.
#   - autenticación: comprobar que alguien es quien dice ser.
#   - methods=['GET', 'POST']: lista de formas de pedido que acepta la ruta.
#   - endpoint: nombre interno de la ruta; aquí es "ingreso".
# ───────────────────────────────────────────────────────────
@app.route('/ingreso', methods=['GET', 'POST'])
def ingreso():

    # ───────────────────────────────────────────────────────────
    # Elemento:           if session.get('cliente_id'): return redirect(url_for('inicio'))
    # Comentario técnico: Pregunta si ya hay una sesión iniciada; si sí, manda al usuario a la página de inicio.
    # Función técnica:    No mostrar el formulario de ingreso a quien ya ingresó.
    # Rol arquitectónico: Primera revisión de la ruta.
    # Diccionario:
    #   - session.get('cliente_id'): lee el número del usuario de la sesión; si no hay sesión, devuelve None.
    #   - redirect(url_for('inicio')): ordena al navegador ir a la página principal.
    # ───────────────────────────────────────────────────────────
    if session.get('cliente_id'):

        return redirect(url_for('inicio'))

    # ───────────────────────────────────────────────────────────
    # Elemento:           if request.method == 'GET': return render_template('ingreso.html')
    # Comentario técnico: Si el navegador solo pide la pantalla, muestra el formulario de ingreso.
    # Función técnica:    Mostrar ingreso.html la primera vez que el usuario entra a /ingreso.
    # Rol arquitectónico: Rama de "mostrar formulario".
    # Diccionario:
    #   - request.method: forma en que el navegador hizo el pedido ('GET' o 'POST').
    #   - render_template: arma la pantalla HTML con un molde de la carpeta templates.
    # ───────────────────────────────────────────────────────────
    if request.method == 'GET':

        return render_template('ingreso.html')

    # ───────────────────────────────────────────────────────────
    # Elemento:           if request.method == 'POST':
    # Comentario técnico: Pregunta si el navegador envió el formulario de ingreso.
    # Función técnica:    Abrir el bloque que revisa las credenciales.
    # Rol arquitectónico: Rama de "procesar formulario".
    # Diccionario:
    #   - POST: forma de enviar datos de un formulario al servidor.
    # ───────────────────────────────────────────────────────────
    if request.method == 'POST':

        # ───────────────────────────────────────────────────────────
        # Elemento:           usuario = Usuario()
        # Comentario técnico: Crea un usuario nuevo y vacío.
        # Función técnica:    Tener un objeto donde guardar y validar las credenciales.
        # Rol arquitectónico: Paso 1: crear el objeto del Modelo.
        # Diccionario:
        #   - Usuario(): crea un objeto a partir de la clase Usuario.
        #   - objeto: una "copia real" creada a partir de un molde.
        # ───────────────────────────────────────────────────────────
        usuario = Usuario()

        # ───────────────────────────────────────────────────────────
        # Elemento:           usuario.correo_electronico y usuario.contrasena_plana
        # Comentario técnico: Lee el correo y la contraseña del formulario y los guarda en el usuario.
        # Función técnica:    El correo se limpia de espacios y se pasa a MAYÚSCULAS (así se guardó al registrarse); la contraseña se guarda tal cual.
        # Rol arquitectónico: Paso 2: cargar las credenciales en el Modelo.
        # Diccionario:
        #   - request.form.get('campo', ''): lee un campo del formulario; si no llegó, devuelve '' (texto vacío).
        #   - strip(): borra los espacios del inicio y del final.
        #   - upper(): convierte un texto a MAYÚSCULAS.
        # ───────────────────────────────────────────────────────────
        usuario.correo_electronico = request.form.get(
            'correo_electronico', '').strip().upper()
        usuario.contrasena_plana = request.form.get('contrasena', '')

        # ───────────────────────────────────────────────────────────
        # Elemento:           campos_ok, mensaje_campos = usuario.validar_campos_ingreso()
        # Comentario técnico: Le pide al Modelo que revise que el correo y la contraseña no estén vacíos.
        # Función técnica:    Obtener si pasó (True o False) y, si no, el mensaje de error.
        # Rol arquitectónico: Paso 3: primera validación del ingreso.
        # Diccionario:
        #   - campos_ok: True si los campos tienen información; False si alguno está vacío.
        #   - mensaje_campos: None cuando todo está bien; un mensaje cuando falla.
        #   - asignación múltiple: guardar los dos valores de una tupla en dos variables en una sola línea.
        # ───────────────────────────────────────────────────────────
        campos_ok, mensaje_campos = usuario.validar_campos_ingreso()

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not campos_ok: flash(mensaje_campos, 'excepcion') y return redirect(url_for('ingreso'))
        # Comentario técnico: Si hay campos vacíos, guarda el mensaje de error y devuelve al usuario al formulario de ingreso.
        # Función técnica:    Pedirle al usuario que complete los campos.
        # Rol arquitectónico: Salida por error en la validación 1.
        # Diccionario:
        #   - not: invierte una condición.
        #   - flash(mensaje, 'excepcion'): guarda un aviso temporal marcado como error.
        #   - redirect(url_for('ingreso')): ordena al navegador ir otra vez a /ingreso.
        # ───────────────────────────────────────────────────────────
        if not campos_ok:

            flash(mensaje_campos, 'excepcion')

            return redirect(url_for('ingreso'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           formato_ok, mensaje_formato = usuario.validar_formato_correo()
        # Comentario técnico: Le pide al Modelo que revise que el correo tenga un formato básico válido.
        # Función técnica:    Comprobar que el correo tenga el símbolo @.
        # Rol arquitectónico: Paso 4: segunda validación del ingreso.
        # Diccionario:
        #   - formato_ok: True si el formato es válido; False si no.
        #   - mensaje_formato: None cuando todo está bien; un mensaje cuando falla.
        # ───────────────────────────────────────────────────────────
        formato_ok, mensaje_formato = usuario.validar_formato_correo()

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not formato_ok: flash(mensaje_formato, 'excepcion') y return redirect(url_for('ingreso'))
        # Comentario técnico: Si el formato no es válido, guarda el mensaje y devuelve al usuario al formulario de ingreso.
        # Función técnica:    Pedirle al usuario que corrija el correo.
        # Rol arquitectónico: Salida por error en la validación 2.
        # Diccionario:
        #   - flash: guarda un aviso temporal para la siguiente pantalla.
        # ───────────────────────────────────────────────────────────
        if not formato_ok:

            flash(mensaje_formato, 'excepcion')

            return redirect(url_for('ingreso'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           existe = usuario.validar_unicidad_correo()
        # Comentario técnico: Le pide al Modelo que consulte la base de datos para saber si el correo está registrado.
        # Función técnica:    Comprobar que exista una cuenta con ese correo. Aquí se busca que SÍ exista.
        # Rol arquitectónico: Paso 5: tercera validación, con consulta a la base de datos.
        # Diccionario:
        #   - existe: True si el correo está registrado; False si no.
        #   - Observación: en el registro, "existe" es un problema; en el ingreso, lo es "no existe".
        # ───────────────────────────────────────────────────────────
        existe = usuario.validar_unicidad_correo()

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not existe: flash(...) y return redirect(url_for('ingreso'))
        # Comentario técnico: Si el correo no está registrado, guarda un mensaje de error y devuelve al usuario al formulario de ingreso.
        # Función técnica:    Avisar que el correo no tiene cuenta, para que lo verifique.
        # Rol arquitectónico: Salida por error en la validación 3.
        # Diccionario:
        #   - not existe: verdadero si existe es False.
        #   - flash('texto', 'excepcion'): guarda ese texto como aviso de error.
        # ───────────────────────────────────────────────────────────
        if not existe:

            flash('El Correo electrónico no se encuentra registrado, por favor verifique el correo ingresado', 'excepcion')

            return redirect(url_for('ingreso'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           coincide = usuario.validar_contrasena()
        # Comentario técnico: Le pide al Modelo que compare la contraseña escrita con el hash guardado en la base de datos.
        # Función técnica:    Comprobar que la contraseña sea la correcta sin tener que descifrar nada.
        # Rol arquitectónico: Paso 6: cuarta validación del ingreso.
        # Diccionario:
        #   - hash: versión cifrada y sin vuelta atrás de la contraseña.
        #   - check_password_hash: función de Werkzeug que compara una contraseña con un hash.
        #   - coincide: True si la contraseña es correcta; False si no o si no se pudo comprobar.
        # ───────────────────────────────────────────────────────────
        coincide = usuario.validar_contrasena()

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not coincide: flash(...) y return redirect(url_for('ingreso'))
        # Comentario técnico: Si la contraseña no coincide, guarda un mensaje de error y devuelve al usuario al formulario de ingreso.
        # Función técnica:    Pedirle al usuario que verifique la contraseña.
        # Rol arquitectónico: Salida por error en la validación 4.
        # Diccionario:
        #   - not coincide: verdadero si coincide es False.
        # ───────────────────────────────────────────────────────────
        if not coincide:

            flash('Contraseña incorrecta, por favor verifique la contraseña ingresada', 'excepcion')

            return redirect(url_for('ingreso'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           activa = usuario.verificar_estado_cuenta()
        # Comentario técnico: Le pide al Modelo que consulte si la cuenta de ese correo está activa.
        # Función técnica:    Impedir el ingreso de cuentas desactivadas.
        # Rol arquitectónico: Paso 7: quinta validación del ingreso.
        # Diccionario:
        #   - activa: True si la cuenta está en estado "ACTIVO"; False si está desactivada o no se pudo comprobar.
        # ───────────────────────────────────────────────────────────
        activa = usuario.verificar_estado_cuenta()

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not activa: flash(...) y return redirect(url_for('ingreso'))
        # Comentario técnico: Si la cuenta no está activa, guarda un mensaje de error y devuelve al usuario al formulario de ingreso.
        # Función técnica:    Avisar que debe comunicarse con soporte.
        # Rol arquitectónico: Salida por error en la validación 5.
        # Diccionario:
        #   - soporte: área que ayuda a los usuarios con problemas.
        # ───────────────────────────────────────────────────────────
        if not activa:

            flash('La cuenta se encuentra desactivada. Para más información, comuníquese con el área de soporte.', 'excepcion')

            return redirect(url_for('ingreso'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           usuario.cargar_perfil()
        # Comentario técnico: Le pide al Modelo que consulte en la base de datos los datos del usuario.
        # Función técnica:    Cargar en el objeto el id, el nombre completo y el rol, que se necesitan para crear la sesión.
        # Rol arquitectónico: Paso 8: lectura del perfil.
        # Diccionario:
        #   - perfil: los datos básicos de un usuario.
        #   - id: número único que identifica al usuario.
        #   - rol: tipo de usuario, como ADMINISTRADOR o CLIENTE.
        # ───────────────────────────────────────────────────────────
        usuario.cargar_perfil()

        # ───────────────────────────────────────────────────────────
        # Elemento:           session['cliente_id'], session['cliente_nombre'] y session['rol']
        # Comentario técnico: Guarda en la sesión el id, el nombre y el rol del usuario.
        # Función técnica:    Con esto el sistema reconoce al usuario en las siguientes pantallas y sabe qué permisos tiene.
        # Rol arquitectónico: Paso 9: inicio de la sesión.
        # Diccionario:
        #   - session['clave'] = valor: guarda un dato en la sesión bajo un nombre.
        #   - cliente_id: número del usuario. cliente_nombre: su nombre. rol: su tipo de usuario.
        #   - Observación: el catálogo usa estas claves (por ejemplo 'rol') para saber si el usuario es ADMINISTRADOR.
        # ───────────────────────────────────────────────────────────
        session['cliente_id'] = usuario.id

        session['cliente_nombre'] = usuario.nombre_completo

        session['rol'] = usuario.rol

        # ───────────────────────────────────────────────────────────
        # Elemento:           flash(f'¡Bienvenido, {usuario.nombre_completo}!', 'exito')
        # Comentario técnico: Guarda un aviso de bienvenida con el nombre del usuario.
        # Función técnica:    Saludar al usuario en la siguiente pantalla.
        # Rol arquitectónico: Paso 10: aviso de éxito.
        # Diccionario:
        #   - f-string: texto con una f delante que permite meter variables entre llaves. Ejemplo: f"Hola {nombre}".
        #   - 'exito': tipo de aviso para mostrarlo como éxito.
        # ───────────────────────────────────────────────────────────
        flash(f'¡Bienvenido, {usuario.nombre_completo}!', 'exito')

        # ───────────────────────────────────────────────────────────
        # Elemento:           return redirect(url_for('inicio'))
        # Comentario técnico: Lleva al usuario a la página principal.
        # Función técnica:    Terminar el ingreso exitoso mostrando la página de inicio con el saludo.
        # Rol arquitectónico: Paso 11: respuesta final de éxito.
        # Diccionario:
        #   - redirect(url_for('inicio')): ordena al navegador ir a la página principal.
        # ───────────────────────────────────────────────────────────
        return redirect(url_for('inicio'))

# ───────────────────────────────────────────────────────────
# Elemento:           @app.route('/cerrar-sesion') y def cerrar_sesion()
# Comentario técnico: Conecta la ruta /cerrar-sesion con la función cerrar_sesion.
# Función técnica:    Borrar los datos de la sesión del usuario y llevarlo a la página principal.
# Rol arquitectónico: Función de ruta del cierre de sesión.
# Diccionario:
#   - cerrar sesión: dejar de estar identificado en el sistema.
#   - endpoint: nombre interno de la ruta; aquí es "cerrar_sesion".
# ───────────────────────────────────────────────────────────
@app.route('/cerrar-sesion')
def cerrar_sesion():

    # ───────────────────────────────────────────────────────────
    # Elemento:           session.clear()
    # Comentario técnico: Borra todo lo que hay en la sesión.
    # Función técnica:    Eliminar cliente_id, cliente_nombre y rol, así el usuario deja de estar identificado.
    # Rol arquitectónico: Paso 1: cierre de la sesión.
    # Diccionario:
    #   - clear(): borra todos los elementos de un grupo de datos.
    #   - session: memoria temporal de cada usuario que inició sesión.
    # ───────────────────────────────────────────────────────────
    session.clear()

    # ───────────────────────────────────────────────────────────
    # Elemento:           return redirect(url_for('inicio'))
    # Comentario técnico: Lleva al usuario a la página principal.
    # Función técnica:    Mostrar el sitio como lo ve un visitante sin sesión.
    # Rol arquitectónico: Paso 2: respuesta final.
    # Diccionario:
    #   - redirect(url_for('inicio')): ordena al navegador ir a la página principal.
    # ───────────────────────────────────────────────────────────
    return redirect(url_for('inicio'))

# ───────────────────────────────────────────────────────────
# Elemento:           @app.route('/recuperar') y def recuperar()
# Comentario técnico: Conecta la ruta /recuperar con la función recuperar.
# Función técnica:    Ruta pensada para la recuperación de acceso; por ahora muestra la pantalla base.html, no una pantalla propia.
# Rol arquitectónico: Ruta temporal que todavía no tiene su pantalla definitiva.
# Diccionario:
#   - recuperar: volver a obtener el acceso a la cuenta, por ejemplo cuando se olvidó la contraseña.
#   - render_template('base.html'): arma la pantalla con el molde base.html, que es la estructura general del sitio.
#   - ruta temporal: ruta que se dejó lista mientras se construye la funcionalidad completa.
#   - return: termina la función y entrega la pantalla al navegador.
# ───────────────────────────────────────────────────────────
@app.route('/recuperar')
def recuperar():

    return render_template('base.html')

# ==============================================================

# ───────────────────────────────────────────────────────────
# Elemento:           if __name__ == '__main__': app.run(debug=True)
# Comentario técnico: Pregunta si este archivo se ejecutó directamente; si sí, enciende el servidor web de desarrollo.
# Función técnica:    Poder iniciar la página escribiendo "python app.py"; si otro archivo importa app.py, el servidor no se enciende.
# Rol arquitectónico: Punto de arranque de la aplicación.
# Diccionario:
#   - __name__: variable especial de Python con el nombre del módulo actual.
#   - '__main__': valor que toma __name__ cuando el archivo se ejecuta directamente.
#   - ==: pregunta "¿es igual a?".
#   - app.run(): enciende el servidor web de desarrollo.
#   - debug=True: modo de depuración: muestra errores detallados y reinicia el servidor al guardar cambios en el código.
#   - servidor: programa que atiende las peticiones del navegador.
#   - Observación de seguridad: debug=True es solo para desarrollo; no debe usarse cuando el sistema esté publicado en internet.
# ───────────────────────────────────────────────────────────
if __name__ == '__main__':

    app.run(debug=True)

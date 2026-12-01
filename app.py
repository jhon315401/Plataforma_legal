# ======================================================
# Archivo: app.py
# Proyecto: Legalis
# Descripccion: Punto de entrada de la aplicacion flask.
# ======================================================

# ========================================================
# ARCHIVO: app.py
# FUNCION: importacion de librerias base del framework
# ========================================================

# Elemento: Librerias principales de Flask
# Funcion:
# - Flask: crea la aplicacion web.
# - render_template: renderiza vistas HTML.
# - request: captura datos enviados por el cliente.
# - redirect y url_for: gestionan redirecciones entre rutas.
# - flash: muestra mensajes temporales al usuario.
# - session: administra la sesión del usuario autenticado. //ESTUDIAR
from flask import Flask,render_template, request, redirect, url_for, flash, session # type:ignore

# =============================================================
# IMPORTS - INCREMENTO: REGISTRAR CLIENTE
# =============================================================

# Elemento: Configuración de Base de Datos
# Función: Importa las rutas necesarias para acceder a la base
# de datos y al esquema SQL utilizado durante la
# inicialización del sistema.
from database.config import RUTA_BD, RUTA_SCHEMA

# Elemento: inicializar_bd
# Función: Ejecuta la creación de la estructura inicial de la
# base de datos a partir del esquema SQL definido por
# el sistema, garantizando la disponibilidad de las
# tablas requeridas para la operación de Legalis.
from database.conexion import inicializar_bd

# Elemento: Usuario
# Función: Importa la entidad de lógica de negocio responsable
# de encapsular los procesos relacionados con la gestión
# de usuarios, tales como registro, inicio de sesión,
# validaciones de datos, verificación de credenciales y
# carga de información del perfil.
from logic.usuario import Usuario
from logic.recuperacion import RecuperacionContrasena

# Elemento: app
# Funcion: Instancia principal del framework Flask. Representa
# la aplicacion web Legalis y centraliza la configuracion.
# definicion de rutas, gestion de peticiones y ejecucion del servidor web.
app = Flask (__name__)

# Elemento: secret_key
# Función: Define la clave secreta utilizada por Flask para
# proteger la integridad de las sesiones de usuario,
# firmar cookies y garantizar la seguridad de los datos
# almacenados durante la navegación.
# Observación técnica: En un entorno de producción, esta clave no debería estar escrita
# directamente en el código fuente. Lo recomendable es almacenarla en variables de entorno o # archivos de configuración protegidos.
app.secret_key = 'Legalis@SENA@2026#PMV'

# Elemento: Inicialización de la Base de Datos
# Función: Al iniciar la aplicación, se crea un contexto de
#          Flask para ejecutar la configuración inicial de la
#          base de datos, garantizando la existencia de las
#          tablas y estructuras necesarias para la operación
#          del sistema.
with app.app_context():
    inicializar_bd()

# =============================================================
# RUTAS - INCREMENTO: REGISTRAR CLIENTE
# =============================================================

# Elemento: Decorador de Ruta Flask
# Función:
# - '/registro': URL asociada al proceso de registro de usuarios.
# - "GET": Renderiza el formulario de registro.
# - "POST": Recibe, valida y procesa los datos enviados por el
#         usuario para crear una nueva cuenta en el sistema.
# - "@app.route()": Vincula la función que sigue al endpoint
#         correspondiente dentro de la aplicación Flask. // ESTUDIAR
@app.route('/registro', methods=['GET', 'POST'])

# "def": Palabra reservada de Python utilizada para definir una función.
# "registro": Nombre o identificador de la función.
#         Al estar asociada al decorador @app.route('/registro'),
#         también corresponde al nombre del endpoint que Flask
#         utiliza para identificar esta ruta.
# "()"": Paréntesis que indican los parámetros de la función.
#      En este caso están vacíos porque la función no recibe
#      argumentos directamente desde la URL.
# ":" (dos puntos): Indica el inicio del bloque de instrucciones
#                pertenecientes a la función.
# La instrucción define la función "registro", que contiene la
# lógica encargada de procesar las solicitudes realizadas sobre
# la ruta "'/registro'".
def registro ():

    # "request": Objeto de Flask que contiene la información de la
    # solicitud "HTTP" enviada por el cliente.
    # "method": Atributo del objeto "Request" que indica el método HTTP
    # utilizado para realizar la petición ("GET", "POST", "PUT", "DELETE", etc.).
    # "GET": Método HTTP utilizado para solicitar recursos o páginas
    # al servidor sin enviar información para su procesamiento.
    # La instrucción verifica si la solicitud recibida corresponde
    # a una petición HTTP de tipo GET para ejecutar la lógica
    # asociada a la visualización inicial de la página o formulario.
    if request.method == 'GET':
        return render_template('registro.html')

    # "request": Objeto de Flask que encapsula toda la información
    # asociada a la solicitud "HTTP" recibida por el servidor.
    # "method": Atributo que identifica el método "HTTP" utilizado
    # por el cliente para realizar la petición.
    # "POST": Método "HTTP" empleado para enviar datos al servidor
    # con el propósito de ser procesados o almacenados.
    # La instrucción verifica si la solicitud recibida corresponde
    # a una petición "HTTP" de tipo POST, lo que indica que el usuario
    # ha enviado información desde un formulario u otro mecanismo de captura de datos.
    if request.method == 'POST':

        # "Usuario": Clase importada desde el módulo logic.usuario que
        #         representa el modelo de usuario dentro del sistema.
        # "()": Constructor de la clase Usuario utilizado para crear una
        #     nueva instancia de la clase.
        # "usuario": Variable que almacena la referencia al objeto Usuario
        #         creado en memoria.
        # La instrucción instancia la clase Usuario, inicializa sus
        # atributos definidos en "__init__()" y permite utilizar sus
        # métodos y propiedades durante el proceso de registro.
        usuario=Usuario()

        # usuario: Objeto instanciado de la clase Usuario que almacena
        # y gestiona la información relacionada con el usuario.
        # "nombre_completo": Atributo del objeto Usuario destinado a
        # almacenar el nombre completo del usuario.
        # "request.form": Colección de datos enviados mediante un formulario
        # HTML utilizando el método "HTTP POST".
        # get(): Método que recupera el valor asociado a una clave dentro
        # del formulario. Si la clave no existe, retorna el valor
        # por defecto especificado como segundo parámetro.
        # "('nombre_completo', '')": # Busca el campo 'nombre_completo' dentro de los datos
        # enviados por el formulario. Si el campo no existe, retorna una cadena
        # vacia ('') para evitar errores durante el procesamiento.
        # strip(): Método de cadena que elimina espacios en blanco al
        # inicio y al final del texto.
        # upper(): Método de cadena que convierte todos los
        # caracteres alfabéticos a mayúsculas.
        # La instrucción obtiene el nombre completo enviado desde el
        # formulario, elimina espacios innecesarios, lo convierte a
        # mayúsculas y lo asigna al atributo nombre_completo del usuario.
        usuario.nombre_completo      = request.form.get('nombre_completo','').strip().upper()
        usuario.correo_electronico   = request.form.get('correo_electronico','').strip().upper()
        usuario.confirmar_correo     = request.form.get('confirmar_correo','').strip().upper()
        usuario.contrasena_plana     = request.form.get('contrasena','')
        usuario.confirmar_contrasena = request.form.get('confirmar_contrasena','')
        usuario.rol="CLIENTE"

        # Se mantiene su lógica original que aprovecha el 'on' / None de HTML.
        usuario.aceptacion_terminos = request.form.get('aceptacion_terminos')

        # usuario: Instancia de la clase Usuario que contiene los datos
        #         capturados desde el formulario de registro.
        # validar_obligatoriedad(): Método que verifica que los campos
        #             obligatorios del objeto Usuario contengan información
        #             válida y no se encuentren vacíos.
        # obligatorio: Variable que recibe el resultado de la validación.
        #                 Generalmente contiene un valor booleano:
        #                 True si la validación es exitosa, False en caso contrario.
        # vacio: Variable que recibe el mensaje asociado al resultado de
        #         la validación, normalmente indicando qué campo obligatorio
        #         no cumple la condición requerida.
        # La instrucción ejecuta la validación de obligatoriedad y almacena
        # el resultado y el mensaje retornados por el método.
        obligatorio, vacio= usuario.validar_obligatoriedad()

        # not: Operador lógico de negación que invierte el valor de una
        #     expresión booleana. Convierte True en False y False en True.
        # obligatorio: Variable booleana que contiene el resultado de la
        #                 validación de obligatoriedad realizada previamente.
        # La instrucción verifica si la validación de campos obligatorios
        # ha fallado. Si obligatorio es False, la condición se evalúa
        # como True y se ejecuta el bloque condicional.
        if not obligatorio:

            # "flash()": Función de Flask que almacena mensajes temporales
            # en la sesión para ser mostrados al usuario en la siguiente respuesta HTTP.
            # vacio: Variable que contiene el mensaje generado por el proceso de validación.
            # "'excepcion'": Categoría o tipo del mensaje flash utilizada por la interfaz
            # para aplicar formato visual o comportamiento específico.
            # La instrucción registra un mensaje temporal de error para
            # informar al usuario el resultado de la validación.
            flash(vacio, 'excepcion')

            # "return": Palabra reservada de Python utilizada para finalizar
            #         la ejecución de la función actual y devolver un valor
            #         o una respuesta al código que realizó la llamada.
            # "redirect()": Función de Flask que genera una respuesta HTTP de
            #             redirección para enviar al navegador hacia otra URL.
            # "url_for()": Función de Flask que genera dinámicamente la URL
            #             correspondiente a un endpoint registrado.
            # "'registro'": Nombre del endpoint asociado a la función "registro()".
            # La instrucción genera la URL del endpoint "'registro'", crea una
            # respuesta de redirección HTTP y la devuelve al navegador.
            # Como resultado, el usuario es enviado nuevamente a la ruta
            # "'/registro'".
            return redirect(url_for('registro'))

        # usuario: Instancia de la clase Usuario que contiene los datos
        #         capturados desde el formulario de registro.
        # "validar_formato_correo()": Método de la clase Usuario que verifica
        #         si el correo electrónico cumple el formato básico
        #         requerido por el sistema. En la implementación actual,
        #         comprueba la presencia del carácter '@'.
        # formato: Variable que recibe el resultado booleano retornado por el método.
        #         - True → el formato del correo es válido.
        #         - False → el formato del correo no es válido.
        # "no_valido": Variable que recibe el segundo valor retornado por el método.
        #             - None → cuando la validación es correcta.
        #             - Mensaje de error → cuando la validación falla.
        # "formato, no_valido": Utilizan asignación múltiple para
        #     desempaquetar los dos valores retornados por validar_formato_correo().
        # La instrucción ejecuta la validación del formato del correo y
        # almacena por separado el resultado de la validación y el mensaje correspondiente.
        formato, no_valido = usuario.validar_formato_correo()

        # not: Operador lógico de negación que invierte un valor booleano.
        # formato: Variable que contiene el resultado de la validación.
        # La instrucción verifica si el resultado de la validación es False.
        # Si formato es False, "not formato" se evalúa como True y se
        # ejecuta el bloque condicional.
        if not formato:

            # "flash()"": Función de "Flask" que almacena temporalmente un
            #  mensaje en la sesión para ser recuperado posteriormente por la plantilla.
            # "no_valido": Variable que contiene el mensaje de error retornado
            #             por "validar_formato_correo()".
            # "'excepcion'": Categoría asignada al mensaje flash para
            #                 identificarlo como una notificación de error.
            # La instrucción almacena temporalmente el mensaje de validación
            # para mostrarlo al usuario en la interfaz.
            flash(no_valido,'excepcion')

            # "flash()": Función de Flask que almacena temporalmente un
            #  mensaje en la sesión para ser recuperado posteriormente por la plantilla.
            # "no_valido": Variable que contiene el mensaje de error retornado
            #         por "validar_formato_correo()".
            # "'excepcion'": Categoría asignada al mensaje "flash" para
            #                 identificarlo como una notificación de error.
            # La instrucción almacena temporalmente el mensaje de validación
            # para mostrarlo al usuario en la interfaz.
            return redirect(url_for('registro'))

        # usuario: Instancia de la clase Usuario que contiene los datos
        #         capturados desde el formulario de registro.
        # "validar_coincidencia()": Método de la clase Usuario que compara
        # el correo electrónico con su confirmación y la contraseña
        #         con su respectiva confirmación.
        # coincidencia: Variable que recibe el resultado booleano retornado
        #     por el método.
        #                 - True  → los valores comparados coinciden.
        #                 - False → al menos uno de los valores no coincide.
        # "no_coinciden": Variable que recibe el segundo valor retornado
        #                 por el método.
        #                 - None → cuando las comparaciones son correctas.
        #                 - Mensaje de error → cuando existe una diferencia.
        # "coincidencia, no_coinciden": Utilizan asignación múltiple para
        #     desempaquetar los dos valores retornados por el método.
        # La instrucción ejecuta la validación de coincidencia y almacena
        # por separado el resultado de la comparación y el mensaje asociado.
        coincidencia, no_coinciden = usuario.validar_coincidencia()

        # not: Operador lógico de negación que invierte el valor booleano
        #     de la expresión evaluada.
        # coincidencia: Variable que contiene el resultado de la validación.
        # La instrucción verifica si la comparación falló. Si coincidencia
        # es False, "not coincidencia" se evalúa como True y se ejecuta
        # el bloque condicional.
        if not coincidencia:

            # "flash()": Función de Flask que almacena temporalmente un
            #         mensaje en la sesión para recuperarlo posteriormente.
            # "no_coinciden": Variable que contiene el mensaje retornado por
            #                 validar_coincidencia() cuando existe una diferencia.
            # "'excepcion'": Categoría asignada al mensaje flash para
            #                 identificarlo como una notificación de error.
            # La instrucción almacena temporalmente el mensaje de validación
            # para que pueda ser mostrado al usuario.
            flash(no_coinciden, 'excepcion')

            # "redirect()": Función de Flask que genera una respuesta HTTP
            #             de redirección hacia otra ruta.
            # "url_for()": Función que genera dinámicamente la URL asociada
            #             al endpoint indicado.
            # "'registro'": Nombre del endpoint correspondiente a la "registro()".
            # "return": Finaliza la ejecución de la función actual y devuelve
            #         la respuesta de redirección.
            # La instrucción redirige al usuario nuevamente al formulario
            # de registro para corregir los datos que no coinciden.
            return redirect(url_for('registro'))

                # usuario: Instancia de la clase Usuario que contiene los datos
        #         capturados desde el formulario de registro.
        # "validar_long_contrasena()": Método de la clase Usuario que verifica
        #             la longitud de la contraseña almacenada en contrasena_plana.
        #             La validación comprueba que tenga al menos 8 caracteres.
        # longitud: Variable que recibe el primer valor retornado por el método.
        #                 - True  → la contraseña cumple la longitud mínima.
        #                 - False → la contraseña tiene menos de 8 caracteres.
        # muy_corta: Variable que recibe el segundo valor retornado por el método.
        #         - None → cuando la validación es correcta.
        #         - Mensaje de error → cuando la contraseña no cumple la longitud minima.
        # longitud, muy_corta: Utilizan asignación múltiple para
        #         desempaquetar los dos valores retornados por el método.
        # La instrucción ejecuta la validación de longitud de la contraseña
        # y almacena por separado el resultado de la validación y el mensaje asociado.
        longitud, muy_corta = usuario.validar_long_contrasena()

        # not: Operador lógico de negación que invierte el valor booleano
        # de la expresión evaluada.
        # longitud: Variable que contiene el resultado de la validación.
        # La instrucción verifica si la contraseña NO cumple la longitud
        # minima requerida. Si longitud es False, "not longitud" se evalúa
        # como True y se ejecuta el bloque condicional.
        if not longitud:

            # flash(): Función de Flask que almacena temporalmente un
            #         mensaje en la sesión para que pueda ser recuperado
            #         posteriormente por la plantilla.
            # "muy_corta": Variable que contiene el mensaje de error retornado
            #             por "validar_long_contrasena()".
            # "'excepcion'": Categoría asignada al mensaje flash para
            #                 identificarlo como una notificación de error.
            # La instrucción almacena temporalmente el mensaje generado
            # por la validación para mostrarlo al usuario.
            flash(muy_corta, 'excepcion')

            # "redirect()": Función de Flask que genera una respuesta HTTP
            #             de redirección hacia otra ruta.
            # "url_for()": Función de Flask que genera dinámicamente la URL
            #             correspondiente al endpoint indicado.
            # "'registro'": Nombre del endpoint asociado a la función registro().
            # "return": Finaliza la ejecución de la función actual y devuelve
            #         la respuesta de redirección.
            # La instrucción redirige nuevamente al formulario de registro
            # para que el usuario pueda corregir la contraseña.
            return redirect(url_for('registro'))

        # validar_unicidad_correo(): Método que ejecuta una consulta SQL
        # sobre la tabla de usuarios para comprobar la existencia previa del
        # correo electrónico registrado en el objeto Usuario.
        # existe: Variable booleana que almacena el resultado retornado por el método.
        # La instrucción invoca el método de validación y almacena el
        # resultado de la consulta para su posterior evaluación en una estructura condicional.// ESTUDIAR
        existe = usuario.validar_unicidad_correo()

        # if: Estructura condicional que ejecuta el bloque de código
        #     únicamente cuando la expresión evaluada es True.
        # La instrucción verifica si el correo electrónico ya existe
        # en el sistema para impedir la creación de cuentas duplicadas.
        # existe: Variable booleana que contiene el resultado de la
        #                 validación de unicidad del correo electrónico.
        #                 True indica que el correo ya se encuentra registrado
        #                 en la base de datos; False indica que está disponible. //ESTUDIAR
        if existe:

            # flash(): Función de Flask que almacena mensajes temporales
            #             en la sesión del usuario para ser mostrados en la
            #             siguiente respuesta HTTP.
            # 'El Correo electrónico ya se encuentra registrado...':
            #             Mensaje informativo que será presentado al usuario.
            # 'excepcion': Categoría asociada al mensaje flash, utilizada
            #                 por la interfaz para aplicar estilos visuales
            #                 o identificar el tipo de notificación.
            # La instrucción registra un mensaje de alerta indicando que
            # el correo electrónico ya está registrado en el sistema. //ESTUDIAR
            flash('El correo electrónico ya se encuentra registrado, ingrese uno diferente', 'excepcion')

            # "redirect()": Función que genera una respuesta HTTP de
            #             redirección hacia otra ruta de la aplicación.
            # "url_for()": Función que construye dinámicamente la URL de
            #             un endpoint registrado en Flask.
            # "'registro'": Nombre del endpoint asociado al formulario de
            #             registro de usuarios.
            # "return": Finaliza la ejecución de la función actual y
            #         devuelve la respuesta de redirección al cliente.
            # La instrucción redirige al usuario nuevamente al formulario
            # de registro para que ingrese un correo diferente. //ESTUDIAR
            return redirect(url_for('registro'))

        # else: Bloque alternativo de una estructura condicional.
        #     Se ejecuta únicamente cuando la condición evaluada
        #     en el if anterior resulta False.
        # En este caso, significa que el correo electrónico no existe
        # en la base de datos y el proceso de registro puede continuar. //ESTUDIAR
        else:

            # usuario: Instancia de la clase Usuario que contiene los
            #         datos validados del formulario.
            # "registrar_usuario()"": Método que inserta un nuevo registro
            #                 en la tabla usuarios de la base de datos.
            #                 El método retorna:
            #                 - True  → registro exitoso.
            #                 - False → error durante la inserción.
            # exito: Variable booleana que almacena el resultado del
            #         proceso de registro.
            # La instrucción ejecuta el proceso de persistencia del
            # usuario y almacena el resultado de la operación.
            exito = usuario.registrar_usuario()

            # not: Operador lógico que invierte el valor booleano
            #     de la expresión evaluada.
            # exito: Variable que contiene el resultado retornado
            #         por registrar_usuario().
            # La instrucción verifica si ocurrió un error durante
            # el proceso de inserción en la base de datos.
            if not exito:

                # "flash()": Función de Flask que almacena mensajes
                #             temporales en la sesión para mostrarlos
                #             en la siguiente respuesta HTTP.
                # "'excepcion'"": Categoría asociada al mensaje.
                # La instrucción registra una notificación de error
                # para informar que el registro no pudo completarse.
                flash('Error de conexíon con el servidor. Por favor intente más tarde','excepcion')

                # "redirect()": Genera una respuesta HTTP de redirección.
                # "url_for()": Construye la URL asociada al endpoint indicado.
                # "'registro'": Endpoint correspondiente al formulario de registro.
                # "return": Finaliza la ejecución de la función actual y devuelve
                #         la respuesta de redirección al cliente.
                # La instrucción envía nuevamente al usuario a la página
                # de registro para intentar el proceso más tarde.
                return redirect (url_for('registro'))

            # else: Se ejecuta cuando exito contiene el valor True,
            #     indicando que el usuario fue registrado correctamente
            #     en la base de datos.
            else:

                # "flash()": Almacena un mensaje temporal de confirmación.
                # "'exito'"": Categoría utilizada para identificar mensajes
                #             de operación exitosa en la interfaz.
                # La instrucción registra una notificación informando que
                # el usuario fue creado correctamente.
                flash("!Regitro Exitoso Ya puedes iniciar sesión.", 'exito')

                # "flash()": Almacena un mensaje temporal de confirmación.
                # "'exito'"": Categoría utilizada para identificar mensajes
                #             de operación exitosa en la interfaz.
                # La instrucción registra una notificación informando que
                # el usuario fue creado correctamente.
                return render_template('registro.html')

#==================================================================================

#===========================================================
# RUTA;INICIO-INDEX
#===========================================================

# Define la ruta principal del sitio ("/") y la asocia a una función que atenderá las solicitudes HTTP de inicio.
# Indica que cuando un usuario accede a la URL raiz del proyecto, Flask ejectura la función decorada para generar la respuesta correspondiente.
@app.route('/') 

#Define la función controladora que gestiona la vista de inicio cuando se accede a la ruta principal del sitio.
#Actua como controlador: recibe la peticion del usuario desde la ruta / y retorna la respuesta que se mostrara en el navegador.
def inicio():

    """Ruta principal del sistema Legalis.
        Procesa y rendreiza la plantilla index.html mediante jinja2.
        Actuá como página de inicio (home) del sitio web legalis y es la primera vista del usuario."""

    # Renderiza la plantilla index.html y la envia como respuesta al navegador par mostar la página de inicio del sitio.
    #CArga el archivo HTML desde la carpeta templates, procesa sus bloques dinamicos con jinja2 y devuelve la vista al cliente.
    return render_template('index.html')

#Verifica si el archivo se esta ejecutando directamente (no importado como módulo) Para iniciar la aplicación.
#Garantiza que el servidor Flask se ejecute únicamente cuando este archivo sea el programa principal, evitando que se inicie automaticamente si es importado desde otro módulo.

#==================================================
# RUTA: PREGUNTAS FRECUENTES
#==================================================

#Elemento: Decorador de ruta de flask (@app route).
#comentario Tecnico: Registra un punto de acceso (endpoint) en la aplicacion para la URL especifica '/preguntas'.
#Funcion Tecnica: mapea la direccion que el usuario escribe en su navegador hacia una funcion logica en el backend.
#DICCIONARIO: Decorardor de Ruta | es el "GPS" del servidor | La ruta debe coincidir exactamente con el archivo 'href' de tus enlaces en el HTML.
@app.route('/preguntas')

#Elemeneto: Definicion de funcion de python (View Function).
#Comentario Tecnico: Declara el bloque de codigo encargado de procesar la solicitud cuando se accede a la ruta definida.
#funcion Tecnica: Actua como el controlador que orquestara la respuesta que se le entregara al cliente.
#DICCIONARIO: Funcion de vista | Es el motor logicode la pagina | se recomienda que el nombre de la funcion sea igual al nombre de la ruta para mayor claridad.
def preguntas():

    #Elemento: Sentencia de retornocon funcion de renderizado de plantillas.
    #Cometario Tecnico: invoca el motor jinja2 para porcesar y enviar el archivo HTML 'preguntas.html' al navegador.
    #Funcion Tecnica: Conecta la logica del servidor con la interfaz visual (frontend) para mostrar la pagina final al usuario.
    #DICCIONARIO: Renderizador | Transforma codigo estaticoen paginas dinamica | El archivo mencionadodebe existir dentro de la carpeta 'templates´ del proyecto.
    return render_template('preguntas.html')

#==========================================================
#RUTA: QUIENES SOMOS (IDENTIDAD INSTITUCIONAL)
#==========================================================

#Elemento: Decorador de ruta en flask.
#Comentario Tecnico: Asocia la URL "/nosotros" con la funcion que se define inmediatamente despues.
#Funcion Tecnica: Permite que cuando un usuario escriba /nosotros en el navegador, le servidor ejecute una funcion especifica.
#Diccionario: @app.route | Decorador que registra una direccion web (URL) en la aplicacion flask | siempre se coloca encima de la funcion que atendera esa ruta.
@app.route('/nosotros')

#Elemento: Definicion de funcion en python.
#Comentario Tecnico: Declarala funcion llamada "nosotros" que sera ejecurada cuando el usuario visite la ruta asociada.
#Funcion Tecnica: Contiene la logica que generara la respuesta del servidor para la pagina "Nosotros".
#Diccionario: Funcion | Bloque de codigo reutilizable que se ejecuta cuando es llamado | En flask representa una vista (view function).
def nosotros ():

    #Elemento: Funcion Render_template de Flask.
    #Comentario Tecnico: Carga el archivo "nosotros.html". desde la carpeta templates y lo envia al navegador del usuario.
    #Funcion Tecnica: Genera la pagina web que vera al visitante al entrar a la seccion Nosotros.
    #Diccionario: Render_template | Funcion de Flask que convierte un archivo HTML en respuesta web | Permite mostrar paginas dinamicas.
    return render_template('nosotros.html')

# ===========================================================
# RUTA: POLITICA DE PRIVACIDAD (LEGAL)
# ===========================================================

# Elemento: Decorador de ruta para la politica de privacidad
# Comentario Tecnico: Define la URL '/privacidad' que activara la funcion privacidad cuando un usuario accedad a esa direccion.
# Funcion Tecnica: Permite asociar una ruta especifica del sitio web con una funcion controladora dentro de la aplicacion flask.
# Diccionario:
    # @app.route {}           | Decorador Flask | Asocia una URL con una funcion.
    #  '/privacidad'| Ruta URL     | Direccion a la que el usuario accede desde el navegador.
@app.route('/privacidad')

# Elemento: Funcion controladora de la vista  de politica de privacidad
# Comentario Tecnico: Define la funcion que se ejectura cuando el usuario accede a la ruta indicada.
# Funcion Tecnica: Actua como controlador en el patron MVC (Modelo-vista-controlador), Gestionando la solicitud y determinando que respuesta devolver.
# Diccionario:
    # def     | Palabra reservada | Define una funcion en python
    # privacidad | Nombre de funcion | Identificador interno de la vista.
def privacidad () :

# Elemento: Funcion Controladora de la vista de politica de privacidad
# Comentario Tecnico: Define la funcion que se ejecuta cuando el usuario accede a la ruta indicada.
# Funcion Tecnica: Actua como controlador es el patron MVC|modelo-vista-controlador|, gestionando la solicitud y determinando y determinando que respuesta devolver.
# Diccionario:
    # return | Instruccion python | Devuelve un valor como respuesta de la funcion.
    # render_template() |  Funcion Flask | Renderiza un archivo HTML desde la carpeta template.
    # 'privacidad.html' | Plantilla HTML   | Archivo que contiene el contenido de la pagina.
    return render_template('privacidad.html')

# ============================================================
# RUTA: TERMINOS Y CONDICIONES(LEGAL)
# ============================================================

""" 
Elemento: Decorador de enrutamiento en Flask
Comentario Tecnico: Asocia la URL '/terminos-y-condiciones' con la funcion inmediatamente
inferior en el archivo, permitiendo que el servidor responda a solicitudes HTTP
dirigidas a esa ruta especifica.

Funcion tecnica: Registrar en el sistema de enrutamiento de Flask una nueva ruta accesible
Mediante metodo GET (Por defecto), habilitando la visualizacion de
la pagina de TErminos y Condiciones.

Rol Arquitectonico: Punto de entrada (endpoint) dentro de la capa de presentacion web
(controller layer en patron MVC ligero de Flask).

Diccionario:
- @ | Simbo de decordado | Modifica o amplia el comportamiento de una funcion.
- app | Instancia Flask | Objeto principal de la aplicacion web.
- route() | Metodo | Registra una URK dentro del sistema de enrutamiento.
- '/terminos-y-condiciones' | Endpoint | Ruta publica accesible desde el navegado.
- GET | Metodo-HTTP-IMPLICITO | Tipo de solicitud permitida por defecto.
"""

@app.route('/terminos-y-condicioens')

# Elemetno: Funcion Controladora (endpoint Handler)
# Comentario Tecnico;: Maneja la vista HTML correspondiente al documento legal.
# Funcion Tecnica: Retornar la vista HTML correspondiente al documento legal.
# Rol Arquitectonico: Controlador dentro del patron MVC  de flask
# Diccionario:
    # - def: Palabra reservada para definir funciones.
    # - terminos: Nombre interno del endpoint.
    # - () : Indica que no recibe parametros.
    # - :: Inicia el bloque de codigo.
def terminos ():
    """ 
    Elemento: Instruccion de retorno de vista (renderizacion de plantilla)
    
    Comentario Tecnico: Invoca el motor de plantillas Jinja2 integrado en flask para generar
    dinamiecamente el HTML  basado en el archivo 'terminos.html'.
    
    Funcion Tecnica: Construir la respuesta HTTP tipo text/html que sera enviada al navegador del usuario.
    
    Rol Arquitectonico: CApa de vista (view Layer) dentro del patron MVC ligero implemetado en flask
    
    Diccionario: 
        - return | Palabra reservada | Devuelve un valor como respuesta de la funcion.
        - render_template() | Funcion Flask | Procesa y renderiza una plantilla HTML
        - 'terminos.html'   | Archivo de plantilla | Vista ubicada en el directorio templates/.
        - Jinja2 | Motor de plantillas | Sistema que permite insertar logica en HTML.
    """
    return render_template('terminos.html')

# =============================================================
# RUTAS TEMPORALES
# =============================================================

# "@app.route()": Decorador de Flask encargado de registrar una
#                 regla de enrutamiento (URL Rule) dentro del mapa
#                 de rutas de la aplicación.
# "'/ingreso'": Ruta o URL asociada al proceso de autenticación
#                 de usuarios dentro del sistema.
# "methods": Parámetro del decorador que define los métodos HTTP
#         permitidos para acceder a esta ruta.
# "GET": Método HTTP utilizado para solicitar y visualizar recursos
#     sin modificar información en el servidor. Generalmente se
#     emplea para mostrar el formulario de ingreso.
# "POST": Método HTTP utilizado para enviar datos al servidor con
#         el fin de procesarlos. Generalmente se utiliza para enviar
#         las credenciales capturadas en el formulario de ingreso.
# "['GET', 'POST']": Lista de métodos HTTP autorizados para esta ruta.
# La instrucción registra la URL '/ingreso' y configura la función
# asociada para atender solicitudes de visualización (GET) y
# procesamiento de credenciales (POST).
@app.route('/ingreso', methods={'GET', 'POST'}) 

# "def": Palabra reservada de Python utilizada para definir una función.
# "ingreso": Nombre o identificador de la función.
#         Cuando la función está asociada a un decorador @app.route(),
#         Flask utiliza este nombre como endpoint para referenciar
#         la ruta mediante la función url_for().
# "()": Lista de parámetros de la función.
#     En este caso está vacía porque la función no recibe
#     argumentos de forma directa.
# : (dos puntos): Indica el inicio del bloque de código que
#                 pertenece a la función.
# La instrucción declara una función denominada 'ingreso',
# encargada de procesar las solicitudes HTTP enviadas a la
# ruta asociada por el decorador @app.route().

def ingreso ():

    # Si ya existe una sesión activa, no tiene sentido mostrar
    # el formulario de nuevo — se redirige a la página principal.
    # "session": Objeto de Flask que administra los datos de sesión
    #          asociados al usuario actual entre diferentes solicitudes HTTP.
    # "get()"": Método que recupera el valor almacenado para una clave
    #        específica dentro de la sesión. Si la clave no existe,
    #        retorna None en lugar de generar una excepción.
    # "'cliente_id'"": Clave utilizada para almacenar el identificador
    #               único del usuario autenticado.
    # La instrucción verifica si existe un identificador de usuario
    # almacenado en la sesión activa. Si existe, significa que el
    # usuario ya inició sesión en el sistema.
    if session.get('cliente_id'):

        # redirect(): Función de Flask que genera una respuesta HTTP
        #             de redirección hacia otra ruta de la aplicación.
        # "url_for()": Función que localiza un endpoint registrado y
        #            construye dinámicamente su URL correspondiente.
        # "'inicio'": Nombre del endpoint asociado a la función inicio().
        # "return": Finaliza la ejecución de la función actual y devuelve
        #         la respuesta HTTP generada.
        # La instrucción redirige al usuario autenticado hacia la
        # página principal del sistema, evitando que acceda nuevamente
        # a la vista de ingreso.
        return redirect(url_for('inicio'))

    # "request": Objeto de Flask que encapsula la información de la
    #          solicitud HTTP enviada por el cliente al servidor.
    # "method": Atributo del objeto Request que identifica el método
    #         HTTP utilizado en la petición actual.
    # "GET": Método HTTP empleado para solicitar recursos o visualizar
    #      páginas sin enviar datos para procesamiento.
    # La instrucción verifica si la solicitud recibida corresponde
    # a una petición HTTP de tipo GET, lo que normalmente ocurre
    # cuando el usuario accede inicialmente a la URL de ingreso.
    if request.method =='GET':

        # "render_template()": Función de Flask que carga una plantilla
        #                    HTML desde el directorio templates,
        #                    procesa su contenido y genera la respuesta
        #                    que será enviada al navegador.
        # "'ingreso.html'": Nombre de la plantilla HTML que contiene
        #                 la interfaz de inicio de sesión.
        # "return": Finaliza la ejecución de la función actual y devuelve
        #         la respuesta HTTP generada por Flask.
        # La instrucción renderiza la vista de ingreso y la envía al
        # navegador para que el usuario pueda visualizar el formulario de autenticación.
        return render_template ('ingreso.html')

    # "request": Objeto de Flask que contiene la información de la
    #          solicitud HTTP enviada por el cliente.
    # "method": Atributo que indica el método HTTP utilizado en la petición.
    # "POST": Método HTTP empleado para enviar datos al servidor para su procesamiento.
    # La instrucción verifica si la solicitud recibida corresponde
    # a una petición POST, indicando que el usuario envió el
    # formulario de inicio de sesión.
    if request.method == 'POST':

        # "Usuario": Clase que encapsula los atributos y métodos
        #          relacionados con la gestión y validación de usuarios.
        # "Usuario()": Constructor de la clase que crea una nueva
        #            instancia de Usuario e inicializa sus atributos.
        # "usuario": Variable que almacena la referencia al objeto creado.
        # La instrucción instancia un objeto Usuario para almacenar
        # y procesar los datos recibidos desde el formulario.
        usuario = Usuario ()

        # "request.form": Colección que contiene los datos enviados
        #               desde un formulario HTML mediante POST.
        # "get()": Método que recupera el valor asociado a una clave.
        #        Si la clave no existe, retorna el valor por defecto.
        # "'correo_electronico'": Nombre del campo HTML que contiene
        #                       el correo ingresado por el usuario.
        # "''": Valor por defecto retornado si el campo no existe.
        # "strip()": Elimina espacios en blanco al inicio y al final.
        # "upper()": Convierte todos los caracteres alfabéticos a mayúsculas.
        # correo_electronico: Atributo del objeto Usuario destinado a
        #                   almacenar el correo electrónico.
        # La instrucción obtiene el correo enviado desde el formulario,
        # normaliza su formato y lo asigna al atributo correspondiente.
        usuario.correo_electronico = request.form.get(
            'correo_electronico','').strip() .upper()
        usuario.contrasena_plana = request.form.get('contrasena', '')

        # "usuario": Instancia de la clase Usuario que contiene los datos
        #          capturados desde el formulario de ingreso.
        # validar_campos_ingreso(): Método que verifica que los campos
        #                         obligatorios para la autenticación
        #                         (correo electrónico y contraseña)
        #                         contengan información válida.
        # "campos_ok": Variable booleana que recibe el resultado de la validación.
        #            - True  → los campos cumplen la validación.
        #            - False → existe al menos un campo inválido o vacío.
        # "mensaje_campos": Variable que recibe el mensaje retornado por
        #                 el método de validación.
        #                 - Contiene None cuando la validación es exitosa.
        #                 - Contiene un mensaje descriptivo cuando ocurre
        #                   un error de validación.
        # campos_ok, mensaje_campos: Utilizan asignación múltiple para
        #                          desempaquetar los valores retornados por el método.
        # La instrucción ejecuta la validación de los campos de ingreso
        # y almacena por separado el estado de la validación y el mensaje asociado al resultado.
        campos_ok, mensaje_campos = usuario.validar_campos_ingreso()

        # "not": Operador lógico que invierte el valor booleano de la expresión evaluada.
        # "campos_ok": Variable que contiene el resultado de la validación.
        # La instrucción verifica si la validación de los campos falló.
        if not campos_ok:

            # "flash()": Función de Flask que almacena mensajes temporales
            #          en la sesión para ser mostrados en la siguiente respuesta HTTP.
            # "mensaje_campos": Texto retornado por el método de validación
            #                 describiendo el error encontrado.
            # "'excepcion'": Categoría asociada al mensaje flash.
            # La instrucción registra una notificación de error para
            # informar al usuario sobre el problema detectado.
            flash(mensaje_campos, 'excepcion')

            # "redirect()": Genera una respuesta HTTP de redirección.
            # "url_for()": Construye dinámicamente la URL asociada a un
            #            endpoint registrado en Flask.
            # "'ingreso'": Endpoint correspondiente a la vista de inicio de sesión.
            # "return": Finaliza la ejecución de la función actual y
            #         devuelve la respuesta HTTP generada.
            # La instrucción redirige al usuario nuevamente al formulario
            # de ingreso para corregir la información suministrada.
            return redirect (url_for('ingreso'))

                # "usuario": Instancia de la clase Usuario que contiene los datos
        #          capturados desde el formulario de ingreso.
        # "validar_formato_correo()": Método que verifica que el valor
        #          almacenado en correo_electronico tenga un formato
        #          básico válido, comprobando la presencia del carácter '@'.
        # "formato_ok": Variable booleana que recibe el resultado de la validación.
        #            - True  → el correo cumple la validación.
        #            - False → el correo no cumple el formato requerido.
        # "mensaje_formato": Variable que recibe el mensaje retornado po el método.
        #                  - Contiene None cuando la validación es correcta.
        #                  - Contiene el mensaje de error cuando la
        #                    validación falla.
        # formato_ok, mensaje_formato: Utilizan asignación múltiple para
        #          desempaquetar los dos valores retornados por el método.
        # La instrucción ejecuta la validación del formato del correo y
        # almacena por separado el estado de la validación y el mensaje asociado.
        formato_ok, mensaje_formato = usuario.validar_formato_correo()

        # "not": Operador lógico de negación que invierte el valor
        # booleano de la expresión evaluada.
        # formato_ok: Variable que contiene el resultado de la validación.
        # La instrucción verifica si la validación del formato del correo resultó incorrecta.
        if not formato_ok:

            # "flash()": Función de Flask que almacena un mensaje temporal
            #    en la sesión para ser recuperado y mostrado en una respuesta posterior.
            # "mensaje_formato": Contiene el mensaje generado por el método
            #                  de validación cuando se detecta un error.
            # "'excepcion'": Categoría asignada al mensaje flash para que
            #              la plantilla pueda identificarlo y mostrarlo
            #              como una notificación de error.
            # La instrucción almacena temporalmente el mensaje de error
            # para que sea mostrado al usuario.
            flash(mensaje_formato, 'excepcion')

            # "redirect()": Función de Flask que genera una respuesta HTTP
            #             de redirección hacia otra ruta.
            # "url_for()": Función que obtiene dinámicamente la URL asociada
            #            al endpoint indicado.
            # 'ingreso': Endpoint correspondiente a la función ingreso().
            # return: Finaliza la ejecución de la función actual y devuelve
            #         la respuesta de redirección al navegador.
            # La instrucción redirige al usuario nuevamente al formulario
            # de ingreso para corregir el correo electrónico.
            return redirect (url_for ('ingreso'))

        # usuario: Instancia de la clase Usuario que contiene los datos
        #          del usuario capturados desde el formulario.
        # "validar_unicidad_correo()": Método que consulta la base de datos
        #          SQLite para determinar si el correo electrónico ya
        #          está registrado en la tabla usuarios.
        # existe: Variable booleana que recibe el resultado retornado por el método.
        #         - True  → el correo electrónico ya existe en la base de datos.
        #         - False → el correo electrónico no se encuentra registrado.
        # La instrucción ejecuta la validación de existencia del correo
        # y almacena el resultado en la variable "existe".
        existe= usuario.validar_unicidad_correo()

        # "not": Operador lógico de negación que invierte el valor booleano
        #      de la expresión evaluada.
        # existe: Variable que contiene el resultado de la consulta
        #         realizada por "validar_unicidad_correo()".
        # La instrucción verifica si el correo NO se encuentra registrado.
        # Si "existe" es False, "not existe" se evalúa como True y se
        # ejecuta el bloque condicional.
        if not existe:

            # flash(): Función de Flask que almacena temporalmente un
            #          mensaje en la sesión para que pueda ser recuperado
            #          y mostrado posteriormente en la interfaz.
            # mensaje: Texto que informa al usuario que el correo ingresado
            #          no se encuentra registrado.
            # "'excepcion'": Categoría asignada al mensaje flash para
            #              identificarlo como una notificación de error.
            # La instrucción almacena el mensaje de validación para mostrarlo al usuario.
            flash('El correo electronico no se encuentra registrado, por favor verifique el correo ingresado', 'excepcion')

            # redirect(): Función de Flask que genera una respuesta HTTP
            #             de redirección hacia otra ruta.
            # "url_for()": Función que obtiene dinámicamente la URL asociada
            #            al endpoint indicado.
            # "'ingreso'": Nombre del endpoint correspondiente a la función "ingreso()".
            # "return": Finaliza la ejecución de la función actual y devuelve
            #         la respuesta al navegador.
            # La instrucción redirige al usuario nuevamente a la ruta
            # de ingreso para que pueda verificar o corregir el correo.
            return redirect (url_for('ingreso'))

        # usuario: Instancia de la clase Usuario que contiene los datos
        #          ingresados por el usuario durante el inicio de sesión.
        # "validar_contrasena()": Método que consulta el hash de la contraseña
        #          almacenada en la base de datos y compara dicho hash con
        #          la contraseña ingresada utilizando "check_password_hash()".
        # coincide: Variable booleana que recibe el resultado retornado por el método.
        #          - True  → la contraseña ingresada coincide con el hash almacenado.
        #          - False → la contraseña ingresada no coincide o no se
        #                    pudo validar correctamente.
        # La instrucción ejecuta la validación de la contraseña y almacena
        # el resultado booleano para su posterior evaluación.
        coincide = usuario.validar_contrasena()

        # not: Operador lógico de negación que invierte el valor booleano
        #      de la expresión evaluada.
        # coincide: Variable que contiene el resultado de la validación de la contraseña.
        # La instrucción verifica si la contraseña NO coincide con el hash
        # almacenado en la base de datos. Si "coincide" es False, "not
        # coincide" se evalúa como True y se ejecuta el bloque condicional.
        if not coincide:

            # "flash()": Función de Flask que almacena temporalmente un
            #          mensaje en la sesión para que pueda ser recuperado
            #          y mostrado posteriormente en la plantilla.
            # mensaje: Texto que informa al usuario que la contraseña
            #          ingresada no es correcta.
            # "'excepcion'": Categoría asignada al mensaje flash para
            #              identificarlo como una notificación de error.
            # La instrucción almacena el mensaje que será mostrado al
            # usuario cuando la validación de la contraseña falle.
            flash('contraseña incorrecta, por favor verifique la contraseña ingresada', 'excepcion')

            # "redirect()": Función de Flask que genera una respuesta HTTP
            #             de redirección hacia otra ruta de la aplicación.
            # "url_for()": Función que construye dinámicamente la URL
            #            correspondiente al endpoint indicado.
            # "'ingreso'": Nombre del endpoint asociado a la función ingreso().
            # "return": Finaliza la ejecución de la función actual y devuelve
            #         la respuesta HTTP generada por la redirección.
            # La instrucción redirige al usuario nuevamente al formulario
            # de ingreso para que pueda volver a introducir sus credenciales.
            return redirect(url_for('ingreso'))

        # usuario: Instancia de la clase Usuario que contiene los datos
        #          utilizados durante el proceso de autenticación.
        # "verificar_estado_cuenta()": Método que consulta en la base de
        #          datos el estado de la cuenta asociada al correo
        #          electrónico del usuario.
        # activa: Variable booleana que se recibe el resultado retornado por el método.
        #         - True  → la cuenta se encuentra en estado "ACTIVO".
        #         - False → la cuenta no se encuentra activa o no pudo
        #           ser validada correctamente.
        # La instrucción ejecuta la consulta del estado de la cuenta y
        # almacena el resultado en la variable "activa".
        activa = usuario.verificar_estado_cuenta()

        # not: Operador lógico de negación que invierte el valor
        #      booleano de la expresión evaluada.
        # activa: Variable que contiene el resultado de la verificación
        #         del estado de la cuenta.
        # La instrucción verifica si la cuenta NO se encuentra activa.
        # Si "activa" es False, "not activa" se evalúa como True y se
        # ejecuta el bloque condicional.
        if not activa:

            # "flash()": Función de Flask que almacena temporalmente un
            #          mensaje en la sesión para que pueda ser recuperado
            #          y mostrado posteriormente en la interfaz.
            # "mensaje": Texto que informa al usuario que su cuenta se
            #           encuentra desactivada.
            # "'excepcion'": Categoría asignada al mensaje flash para
            #              identificarlo como una notificación de error.
            # La instrucción almacena temporalmente el mensaje que será
            # mostrado al usuario cuando la cuenta no esté activa.
            flash ('La cuenta se encuentra desactiva. Para más informacion, comuniquese con el area de soporte.' , 'excepcion')

            # "redirect()": Función de Flask que genera una respuesta HTTP
            #             de redirección hacia otra ruta de la aplicación.
            # "url_for()": Función que construye dinámicamente la URL
            #            correspondiente al endpoint indicado.
            # "'ingreso'": Nombre del endpoint asociado a la función ingreso().
            # "return": Finaliza la ejecución de la función actual y devuelve
            #         la respuesta HTTP generada por la redirección.
            # La instrucción redirige al usuario nuevamente al formulario
            # de ingreso para impedir que continúe con la autenticación.
            return redirect (url_for('ingreso'))

        # "usuario.cargar_perfil()": Ejecuta el método encargado de
        #  consultar en la base de datos la información del perfil del usuario.
        # El método carga en el objeto "usuario" los atributos:
        # - "id": identificador único del usuario.
        # - "nombre_completo": nombre registrado del usuario.
        # - "rol": rol asignado dentro del sistema.
        # La instrucción actualiza el objeto "usuario" con los datos
        # necesarios para crear posteriormente la sesión del usuario.
        usuario.cargar_perfil()

        # "session": Objeto de Flask utilizado para almacenar información
        #          asociada a la sesión del usuario entre diferentes solicitudes HTTP.
        # "['cliente_id']": Clave de sesión utilizada para almacenar el
        #                 identificador único del usuario autenticado.
        # "usuario.id": Valor del atributo "id" previamente cargado mediante
        #             el método "cargar_perfil()".
        # La instrucción almacena el identificador del usuario dentro de la sesión actual.
        session['cliente_id'] = usuario.id

        # "session": Objeto de Flask utilizado para almacenar información
        #          asociada a la sesión del usuario entre diferentes solicitudes HTTP.
        # "['cliente_id']": Clave de sesión utilizada para almacenar el
        #                 identificador único del usuario autenticado.
        # "usuario.id": Valor del atributo "id" previamente cargado mediante
        #             el método "cargar_perfil()".
        # La instrucción almacena el identificador del usuario dentro de la sesión actual.
        session['cliente_nombre'] = usuario.nombre_completo

        # "['rol']": Clave de sesión utilizada para almacenar el rol
        #          asignado al usuario autenticado.
        # "usuario.rol": Valor del atributo que contiene el rol del usuario,
        #              previamente cargado desde la base de datos.
        # La instrucción almacena el rol dentro de la sesión para que
        # pueda ser consultado posteriormente durante la navegación
        # y el control de acceso.
        session['rol'] = usuario.rol

        # "f-string": Cadena de texto formateada de Python que permite
        #          insertar valores de variables o expresiones dentro
        #          del texto utilizando llaves "{ }".
        # "flash()": Función de Flask que almacena temporalmente un mensaje
        #          en la sesión para que pueda ser recuperado y mostrado
        #          posteriormente en una plantilla.
        # "usuario.nombre_completo": Atributo del objeto Usuario que contiene
        #    el nombre completo recuperado previamente desde la base de datos.
        # "'exito'": Categoría asignada al mensaje flash para identificarlo
        #          como una notificación de operación exitosa.
        # La instrucción construye un mensaje de bienvenida utilizando el
        # nombre del usuario y lo almacena temporalmente en la sesión.
        flash(f'¡Bienvenido, {usuario.nombre_completo}!' , 'exito')

        # "redirect()": Función de Flask que genera una respuesta HTTP de
        #             redirección hacia otra ruta de la aplicación.
        # "url_for()": Función que localiza el endpoint especificado y
        #            construye dinámicamente su URL.
        # "'inicio'": Nombre del endpoint asociado a la función inicio().
        # "return": Finaliza la ejecución de la función actual y devuelve
        #         la respuesta HTTP generada por la redirección.
        # La instrucción redirige al usuario hacia la página principal
        # después de completar correctamente el proceso de autenticación.
        return redirect(url_for('inicio'))

# Elemento: "@app.route('/cerrar-sesion')"
# "@app.route()"": Decorador de Flask utilizado para registrar una
#               ruta dentro del sistema de enrutamiento de la aplicación.
# "'/cerrar-sesion'": Ruta o URL asociada al proceso de cierre de
#                   sesión del usuario autenticado.
# La instrucción vincula la URL "'/cerrar-sesion'" con la función
# "cerrar_sesion()", que será ejecutada cuando el servidor reciba
# una solicitud HTTP dirigida a esta ruta.
@app.route('/cerrar-sesion')

# Elemento: "@app.route('/cerrar-sesion')"
# "@app.route()"": Decorador de Flask utilizado para registrar una
#               ruta dentro del sistema de enrutamiento de la aplicación.
# "'/cerrar-sesion'": Ruta o URL asociada al proceso de cierre de
#                   sesión del usuario autenticado.
# La instrucción vincula la URL "'/cerrar-sesion'" con la función
# "cerrar_sesion()", que será ejecutada cuando el servidor reciba
# una solicitud HTTP dirigida a esta ruta.
def cerrar_sesion():

    # Elemento: "session"
    # Tipo: "SecureCookieSession" de Flask.
    # Función: Objeto utilizado para almacenar y recuperar datos
    #          asociados a la sesión del usuario entre solicitudes HTTP.
    # "clear()": Método utilizado para eliminar todos los elementos
    #          almacenados en el objeto session.
    # La instrucción elimina completamente los datos de la sesión
    # actual, incluyendo las claves "cliente_id", "cliente_nombre" y "rol".
    session.clear()

    # "redirect()": Función de Flask que genera una respuesta HTTP
    #             de redirección hacia otra ruta de la aplicación.
    # "url_for()": Función que localiza el endpoint especificado y
    #            construye dinámicamente su URL.
    # "'inicio'": Nombre del endpoint asociado a la función inicio().
    # "return": Finaliza la ejecución de la función y devuelve al
    #         navegador la respuesta HTTP generada por redirect().
    # La instrucción redirige al usuario hacia la página principal
    # después de eliminar los datos de su sesión.
    return redirect (url_for('inicio'))

# =================================================================================
# RUTAS - INCREMENTO 4: RECUPERAR CONTRASENA (CU-003)
# =================================================================================

def _limpiar_sesion_recuperacion():
    """
    Funcion auxiliar que elimina de la sesion las claves temporales utilizadas
    durante el flujo de recuperacion de contrasena (RNF02).
    """
    session.pop('rec_id_usuario', None)
    session.pop('rec_correo_mostrado', None)
    session.pop('rec_codigo_verificado', None)


# ---------------------------------------------------------------------------------
# ETAPA 1 (Pasos 1 al 10): Solicitar correo y enviar codigo por SMTP (RF01-RF07)
# ---------------------------------------------------------------------------------
@app.route('/recuperar', methods=['GET', 'POST'])
def recuperar():

    # Paso 2 (RF01 / S01RF01): Mostrar pantalla "Recuperar contrasena" con campo vacio
    if request.method == 'GET':
        return render_template('recuperar.html', correo_valor='')

    # Pasos 3 al 10: Procesar el correo escrito al presionar "Enviar"
    if request.method == 'POST':
        correo_escrito = request.form.get('correo_electronico', '').strip()

        recuperacion = RecuperacionContrasena()
        recuperacion.correo_electronico = correo_escrito

        # Paso 5 (RN03 / RF03): Validar que no este vacio y tenga formato texto@dominio.ext
        formato_ok, mensaje_formato = recuperacion.validar_formato_correo_recuperacion()
        if not formato_ok:
            # Paso 5.1 - 5.4: Mostrar "Ingresa un correo valido" y dejar foco en el campo
            flash(mensaje_formato, 'excepcion')
            return render_template('recuperar.html', correo_valor=correo_escrito)

        # Paso 6 (RN04 / RF04): Consultar en BD si existe un usuario con ese correo
        existe = recuperacion.buscar_usuario_por_correo()
        if not existe:
            # Paso 6.1 - 6.4: Mostrar "Este correo no esta registrado" y conservar texto escrito
            flash('Este correo no está registrado', 'excepcion')
            return render_template('recuperar.html', correo_valor=correo_escrito)

        # Pasos 7, 8, 9 y 10 (RF05, RF06, RF07):
        # Invalida codigos anteriores, genera codigo de 6 digitos, guarda en BD (+15 min)
        # y envia al correo mediante Servidor SMTP. Si falla SMTP, elimina el codigo (RNF07).
        enviado, mensaje_smtp = recuperacion.generar_y_enviar_codigo(correo_escrito)
        if not enviado:
            # Paso 10.1 - 10.4: Mostrar error de envio SMTP y regresar al paso 3
            flash(mensaje_smtp, 'excepcion')
            return render_template('recuperar.html', correo_valor=correo_escrito)

        # Guardamos en sesion el usuario en proceso de recuperacion para la Etapa 2
        session['rec_id_usuario'] = recuperacion.id_usuario
        session['rec_correo_mostrado'] = correo_escrito
        session['rec_codigo_verificado'] = False

        # Paso 11 (RF08): Abrir pantalla "Verificar codigo"
        return redirect(url_for('verificar_codigo'))


# ---------------------------------------------------------------------------------
# ETAPA 2 (Pasos 11 al 19): Verificar codigo de 6 digitos (RF08, RF10-RF13)
# ---------------------------------------------------------------------------------
@app.route('/recuperar/verificar', methods=['GET', 'POST'])
def verificar_codigo():

    # Si no hay un flujo de recuperacion iniciado, redirigir al paso 1
    if not session.get('rec_id_usuario'):
        return redirect(url_for('recuperar'))

    correo_mostrado = session.get('rec_correo_mostrado', '')

    # Paso 11 (RF08 / S08RF08): Mostrar pantalla "Verificar codigo"
    if request.method == 'GET':
        return render_template(
            'verificar_codigo.html',
            correo_destino=correo_mostrado,
            codigo_valor='',
            bloquear_verificar=False
        )

    # Pasos 12 al 19: Evaluar el codigo ingresado al presionar "Verificar"
    if request.method == 'POST':
        codigo_escrito = request.form.get('codigo', '').strip()

        recuperacion = RecuperacionContrasena()
        recuperacion.id_usuario = session.get('rec_id_usuario')
        recuperacion.codigo_ingresado = codigo_escrito

        resultado = recuperacion.verificar_codigo()

        if not resultado['exito']:
            flash(resultado['mensaje'], 'excepcion')
            valor_campo = '' if resultado['limpiar_campo'] else codigo_escrito
            return render_template(
                'verificar_codigo.html',
                correo_destino=correo_mostrado,
                codigo_valor=valor_campo,
                bloquear_verificar=resultado['bloquear_verificar']
            )

        # Paso 19: El codigo coincide -> autorizar paso a pantalla "Nueva contrasena"
        session['rec_codigo_verificado'] = True
        return redirect(url_for('nueva_contrasena'))


# ---------------------------------------------------------------------------------
# REENVIO DE CODIGO (Pasos 11.1-11.2, 16.4, 17.4, 18.4.4 — RN09 / RF09 / RNF09)
# ---------------------------------------------------------------------------------
@app.route('/recuperar/reenviar', methods=['POST'])
def reenviar_codigo():

    if not session.get('rec_id_usuario'):
        return redirect(url_for('recuperar'))

    recuperacion = RecuperacionContrasena()
    recuperacion.id_usuario = session.get('rec_id_usuario')
    correo_destino = session.get('rec_correo_mostrado', '')

    # Paso 11.2: Continua en el paso 7 usando el mismo correo
    enviado, mensaje_smtp = recuperacion.generar_y_enviar_codigo(correo_destino)

    if not enviado:
        flash(mensaje_smtp, 'excepcion')
    else:
        # Al terminar el paso 10, muestra "Te enviamos un nuevo codigo" y rehabilita "Verificar" (RNF09)
        flash('Te enviamos un nuevo código', 'exito')

    return redirect(url_for('verificar_codigo'))


# ---------------------------------------------------------------------------------
# ETAPA 3 (Pasos 20 al 31): Capturar, validar y guardar nueva contrasena (RF14-RF19)
# ---------------------------------------------------------------------------------
@app.route('/recuperar/nueva-contrasena', methods=['GET', 'POST'])
def nueva_contrasena():

    # Proteger la etapa: requiere haber verificado el codigo previamente
    if not session.get('rec_id_usuario') or not session.get('rec_codigo_verificado'):
        return redirect(url_for('recuperar'))

    # Paso 20 (RF14 / S14RF14): Mostrar campos "Nueva contrasena" y "Confirmar contrasena" vacios
    if request.method == 'GET':
        return render_template('nueva_contrasena.html')

    # Pasos 21 al 31: Procesar nueva contrasena al presionar "Guardar"
    if request.method == 'POST':
        recuperacion = RecuperacionContrasena()
        recuperacion.id_usuario = session.get('rec_id_usuario')
        recuperacion.nueva_contrasena = request.form.get('nueva_contrasena', '')
        recuperacion.confirmar_contrasena = request.form.get('confirmar_contrasena', '')

        # Pasos 24, 25 y 26 (RF15, RF16, RF17): Coincidencia, >= 8 caracteres y distinta a la actual
        valida, mensaje_error = recuperacion.validar_nueva_contrasena()
        if not valida:
            # Pasos 24.2-24.4 / 25.2-25.4 / 26.2-26.4: Mostrar error y limpiar ambos campos (RNF15)
            flash(mensaje_error, 'excepcion')
            return render_template('nueva_contrasena.html')

        # Pasos 27, 28 y 29 (RF18 / RNF18 / EXC01): Transaccion unica en BD
        actualizada = recuperacion.actualizar_contrasena_transaccion()
        if not actualizada:
            flash('Error al actualizar la contraseña. Por favor intente nuevamente', 'excepcion')
            return render_template('nueva_contrasena.html')

        # Limpiar estado temporal de recuperacion en sesion
        _limpiar_sesion_recuperacion()

        # Pasos 30 y 31 (RN19 / RF19 / S19RF19):
        # Mostrar "Contrasena actualizada correctamente" y abrir pantalla de inicio de sesion (CU-02)
        flash('Contraseña actualizada correctamente', 'exito')
        return redirect(url_for('ingreso'))


# ---------------------------------------------------------------------------------
# FLUJO TRANSVERSAL: CANCELAR (Pasos 2.1-2.5, 11.3, 20.1 — RN02 / RF02 / RNF02)
# ---------------------------------------------------------------------------------
@app.route('/recuperar/cancelar', methods=['GET', 'POST'])
def cancelar_recuperacion():

    # Paso 2.2: Si existe un usuario con codigo vigente en proceso, marcarlo como inactivo (activo = 0)
    id_usuario_proceso = session.get('rec_id_usuario')
    if id_usuario_proceso:
        recuperacion = RecuperacionContrasena()
        recuperacion.id_usuario = id_usuario_proceso
        recuperacion.invalidar_codigos_anteriores()

    # Paso 2.3: Descartar datos en pantalla y limpiar memoria de sesion (RNF02)
    _limpiar_sesion_recuperacion()

    # Paso 2.4 y 2.5: Abrir pantalla de inicio de sesion sin cambios en la contrasena
    return redirect(url_for('ingreso'))

#elemento: Condicional de ejecucion principal (Bollerplate)
#Comentario Tecnico: Evalua la variable especial '__name__' para determinar si el script se esta ejecutando como el programa principal o si esta siendo importado como un modulo.
#Funcion Tecnica: Actua como el interruptor de seguridad que autoriza el encendido del servidor Flask.
#DICCIONARIO: Punto de Entrada | Protege el codigo de ejecuciones accidentales en otros archivos | Es una convencion obligatoria para scripts profesionales en python.
if __name__== '__main__':

    #Elemento: Metodo de ejecucion de la instancia de la aplicacion flask.
    #Comentario Tecnico: Inicia el servidor web de desarrollo local en la direccion predeterminada (usualmente localhost:5000) con el modo de depuracion.
    #Funcion Tecnica: Poneal sistema en estado de "escucha" para recibir peticiones y reinicia el servidor automaticamente cada vez que guardas un cambio.
    #Diccionario: Arrancador de aplicacion | Permite probar la web en tiempo real y ver errores detallados en el navegador | El modo 'debug=True'debe ser desactivado estricatamente antes de desplegar la web a un servidor de produccion.
    app.run(debug=True)
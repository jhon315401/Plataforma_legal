# ======================================================
# Archivo: app.py
# Proyecto: Legalis
# Descripccion: Punto de entrada de la aplicacion flask.
# ======================================================

# Importa la clase Flask para crear la aplicacion web y la funcíon render_template para cargar y renderizar plantillas html con jinja2.
#Permite inicializar la app y mostrar vistas HTML dinamicas dentro de las rutas del proyecto
from flask import Flask,render_template # type:ignore

# Crea la instancia principal de la aplicacion flask, usando el nombre del módulo para ubivar recursos y plantillas correctamente.
#inicializa el servidorweb y configura el contexto de la aplicacion para manejar rutas, vistas y archivos estaticos.
app = Flask (__name__)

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

# ================================================================================
# ZONA DE ACESSO
# ================================================================================

@app.route('/registro')

def registro ():

    """
        Elemento: renderizar vista de la seccion"""

    return render_template('registro.html')

@app.route('/ingreso')

def ingreso ():

    """
        Elemento: renderizar vista de la seccion"""

    return render_template('base.html')

#==================================================================================

# =================================================================================
# RECUPERACION
# =================================================================================

@app.route('/recuperar')

def recuperar ():

    """
        Elemento: renderizar vista de la seccion"""

    return render_template('base.html')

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
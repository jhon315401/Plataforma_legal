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

#elemento: Condicional de ejecucion principal (Bollerplate)
#Comentario Tecnico: Evalua la variable especial '__name__' para determinar si el script se esta ejecutando como el programa principal o si esta siendo importado como un modulo.
#Funcion Tecnica: Actua como el interruptor de seguridad que autoriza el encendido del servidor Flask.
#DICCIONARIO: Punto de Entrada | Protege el codigo de ejecuciones accidentales en otros archivos | Es una convencion obligatoria para scripts profesionales en python.
if __name__== '__main__':

# Arranque del servidor de desarrollo de flask en modo depuración para mostrar errores detallados y recargar automáticamente los cambios.
#Ejecuta la aplicacion web localmente, permititiendo detectar fallos en tiempo real y actualizar sin reiniciar manualmente el servidor.
    app.run(debug=True)
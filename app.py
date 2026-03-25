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
#Garantiza que el servidor Flask se ejecute únicamente cuando este archivo sea el progrema principal, evitando que se inicie automaticamente si es importado desde otro módulo.
if __name__== '__main__':

# Arranque del servidor de desarrollo de flask en modo depuración para mostrar errores detallados y recargar automáticamente los cambios.
#Ejecuta la aplicacion web localmente, permititiendo detectar fallos en tiempo real y actualizar sin reiniciar manualmente el servidor.
    app.run(debug=True)
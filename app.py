#Importamos la herramienta Flask para habilitar funciones de servidor web
from flask import Flask,render_template

#Creamos la aplicacaion principal (instancia del motor web)
#'__name__'indica que el servidor se ejecutara desde este archivo
app = Flask (__name__)

#Definimos la ruta raiz o pagina o pagiana de inicio con el simbolo '/'
@app.route('/')
def inicio():
    #Esta funcion devuelve el mesnaje que el ciudadano vera en su navegaor
    return render_template('index.html')

# Bloque de seguridad para iniciar el servidor
if __name__== '__main__':
#Activamos el modo debug para redactar errores y refrescar cambios automaticamente
    app.run(debug=True)
# ======================================================
# Archivo: app.py
# Proyecto: Legalis
# Descripccion: Punto de entrada de la aplicacion flask.
# ======================================================

from flask import Flask,render_template

# Inicializacion de la aplicacion
app = Flask (__name__)

@app.route('/') #Defin una ruta web en flask y la asocia a una funcion que atendera las peticiones a esa URL.
def inicio():
    """Ruta principal del sistema Legalis.
    Temporalmete renderiza la plantilla base para auditar
    menú y footer antes de integrar la tienda."""

    return render_template('base.html')
if __name__== '__main__':
# Arranque del servidor en modo desarrollo
    app.run(debug=True)
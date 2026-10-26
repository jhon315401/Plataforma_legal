# ===========================================================
# ARCHIVO: auxiliares_controlador.py
# FUNCION: Funcionaes de apoyo del Controlador - verificacion
#           de sesion y de rol, reutilizables por cualquier 
#           ruta futura que exija autenticacion
# PROYECTO: PMV Plataforma Legal - SENA ADSO
# ===========================================================

# Importamos "session" para leer los datos de la sesion activa,
# y "redirect"/"url_for" para redirigir si la verificacion falla.

from flask import session, redirect, url_for

# Definimos la funcion "requiere_sesion"
# Verifica que exista una sesion activa (cliente_id)
# Si no existe, devuelve una redireccion a /ingreso
# Si existe, devuelve None ("todo en orden, continue").
def requiere_sesion():

    if not session.get('cliente_id'):
        return redirect(url_for('ingreso'))

    return None


# Definimos la funcion "requiere_rol"
# Primero reutiliza requiere_sesion(). Si esa verificacion ya
# falla, No hace flata seguir revisando el rol.
# Si hay sesion, compara el rol guardado contra el exigido.
def requiere_rol (rol_requerido):

    redireccion = requiere_sesion()
    if redireccion:
        return redireccion

    if session.get('rol') !=rol_requerido:
        return redirect(url_for('ingreso'))

    return None

# ===============================================================
# NOTA PARA EL APRENDIZ:
# Ninguan rutade CU-02 usa estas funciones todavia.
# Cuando un incremento futuro (ej. Gestionar catalogo)
# necesite proteger una ruta, se usara asi:
#
#
#   @app.route('/futura-ruta-protegida')
#   def futura_ruta():
#       redireccion = requiere_rol ('ADMINISTRADOR')
#       if redireccion:
#           return redireccion
#       ... resto de la logica de la ruta.
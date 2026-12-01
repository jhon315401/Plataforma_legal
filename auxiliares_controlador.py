# ═══════════════════════════════════════════════════════════
# ARCHIVO:    auxiliares_controlador.py
# FUNCIÓN:    Funciones de apoyo del Controlador — verificación
#             de sesión y de rol, reutilizables por cualquier
#             ruta que exija autenticación.
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.1 (Comentarios en lenguaje sencillo para aprendizaje)
# ═══════════════════════════════════════════════════════════
#
# ¿Qué hace este archivo?
# Tiene dos funciones que funcionan como "porteros" de las rutas protegidas:
#   - requiere_sesion: revisa que el usuario haya iniciado sesión.
#   - requiere_rol: revisa que, además, el usuario tenga el rol exigido (por ejemplo ADMINISTRADOR).
# Si el usuario no cumple, el portero lo manda a la pantalla de ingreso.
# Si cumple, devuelve None (nada), que significa "todo en orden, continúe".
#
# Palabras que se repiten en este archivo:
#   - sesión: memoria temporal de cada usuario que inició sesión.
#   - rol: tipo de usuario, como ADMINISTRADOR o CLIENTE; define lo que puede hacer.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - None: valor de Python que significa "nada" o "sin valor".
# ═══════════════════════════════════════════════════════════

# ───────────────────────────────────────────────────────────
# Elemento:           from flask import session, redirect, url_for  # type: ignore
# Comentario técnico: Trae tres herramientas de Flask, el programa que convierte este proyecto en una página web.
# Función técnica:    Leer los datos de la sesión y poder mandar al usuario a otra pantalla cuando no cumple.
# Rol arquitectónico: Dependencias de las dos funciones de seguridad de este archivo.
# Diccionario:
#   - from ... import ...: traer piezas específicas de otra herramienta.
#   - Flask: herramienta de Python para crear páginas web.
#   - session: memoria temporal de cada usuario que inició sesión.
#   - redirect: ordena al navegador ir a otra dirección.
#   - url_for: calcula la dirección de una función de ruta por su nombre.
#   - # type: ignore: nota para el editor de código: "no marques advertencias en esta línea".
#   - navegador: programa para ver páginas web, como Chrome.
# ───────────────────────────────────────────────────────────
from flask import session, redirect, url_for  # type: ignore


# ───────────────────────────────────────────────────────────
# Elemento:           Función requiere_sesion
# Comentario técnico: Revisa si hay un usuario con sesión iniciada.
# Función técnica:    Si no hay sesión, devuelve una redirección a la ruta de ingreso; si hay sesión, devuelve None.
# Rol arquitectónico: Primer "portero" de seguridad: solo comprueba que alguien haya ingresado, sin mirar su rol.
# Diccionario:
#   - def: palabra de Python que significa "definir una función".
#   - función: grupo de instrucciones con un nombre, que se ejecuta cuando se la llama.
#   - 'cliente_id': clave con la que se guarda en la sesión el número del usuario que ingresó.
#   - autenticación: comprobar que alguien es quien dice ser, por ejemplo con correo y contraseña.
# ───────────────────────────────────────────────────────────
def requiere_sesion():

    # ───────────────────────────────────────────────────────────
    # Elemento:           if not session.get('cliente_id'): return redirect(url_for('ingreso'))
    # Comentario técnico: Pregunta si NO existe el número de usuario en la sesión; si no existe, devuelve la orden de ir a /ingreso.
    # Función técnica:    Mandar a la pantalla de ingreso a quien todavía no inició sesión.
    # Rol arquitectónico: Caso "sin sesión" de la función.
    # Diccionario:
    #   - session.get('cliente_id'): lee el número del usuario de la sesión; si no hay sesión, devuelve None.
    #   - not: palabra que invierte una condición; "not None" es verdadero.
    #   - if: palabra que significa "si". Ejecuta lo de adentro solo si la condición es verdadera.
    #   - redirect(url_for('ingreso')): ordena al navegador ir a la ruta de la función ingreso.
    #   - return: termina la función y entrega un resultado a quien la llamó.
    # ───────────────────────────────────────────────────────────
    if not session.get('cliente_id'):
        return redirect(url_for('ingreso'))

    # ───────────────────────────────────────────────────────────
    # Elemento:           return None
    # Comentario técnico: Respuesta cuando sí hay sesión iniciada.
    # Función técnica:    Indicarle a quien llamó la función que todo está en orden y puede continuar.
    # Rol arquitectónico: Caso "con sesión" de la función.
    # Diccionario:
    #   - None: significa "nada"; aquí quiere decir "no hay ningún problema que reportar".
    # ───────────────────────────────────────────────────────────
    return None


# ───────────────────────────────────────────────────────────
# Elemento:           Función requiere_rol
# Comentario técnico: Revisa que haya sesión iniciada y que el rol del usuario sea el que se exige.
# Función técnica:    Si no hay sesión o el rol no coincide, devuelve una redirección a la ruta de ingreso; si todo está bien, devuelve None.
# Rol arquitectónico: Segundo "portero" de seguridad: los controladores como catalogo.py lo usan con 'ADMINISTRADOR'.
# Diccionario:
#   - parámetro rol_requerido: dato que la función recibe al ser llamada. Ejemplo: 'ADMINISTRADOR'.
#   - rol: tipo de usuario; define lo que puede hacer.
#   - Observación: un usuario CLIENTE con sesión que intente entrar a una ruta de ADMINISTRADOR también es enviado a /ingreso; como ya tiene sesión, esa ruta lo lleva a la página de inicio.
# ───────────────────────────────────────────────────────────
def requiere_rol(rol_requerido):

    # ───────────────────────────────────────────────────────────
    # Elemento:           redireccion = requiere_sesion() y if redireccion: return redireccion
    # Comentario técnico: Llama primero al portero de sesión; si este devolvió una redirección, la entrega de inmediato.
    # Función técnica:    No revisar el rol de alguien que ni siquiera inició sesión.
    # Rol arquitectónico: Paso 1: reutilización de requiere_sesion.
    # Diccionario:
    #   - redireccion: variable que guarda lo que devolvió requiere_sesion (una redirección o None).
    #   - if redireccion: un valor con contenido cuenta como "verdadero"; None cuenta como "falso".
    #   - reutilizar: usar una función ya hecha en vez de repetir sus instrucciones.
    # ───────────────────────────────────────────────────────────
    redireccion = requiere_sesion()
    if redireccion:
        return redireccion

    # ───────────────────────────────────────────────────────────
    # Elemento:           if session.get('rol') != rol_requerido: return redirect(url_for('ingreso'))
    # Comentario técnico: Compara el rol guardado en la sesión con el rol que se exige; si son distintos, devuelve la orden de ir a /ingreso.
    # Función técnica:    Impedir que un usuario sin el rol correcto use una ruta protegida.
    # Rol arquitectónico: Paso 2: revisión del rol.
    # Diccionario:
    #   - session.get('rol'): lee el rol del usuario de la sesión; se guardó al iniciar sesión.
    #   - !=: operador que pregunta "¿es distinto de?".
    #   - redirect(url_for('ingreso')): ordena al navegador ir a la ruta de la función ingreso.
    # ───────────────────────────────────────────────────────────
    if session.get('rol') != rol_requerido:
        return redirect(url_for('ingreso'))

    # ───────────────────────────────────────────────────────────
    # Elemento:           return None
    # Comentario técnico: Respuesta cuando hay sesión y el rol es el correcto.
    # Función técnica:    Indicarle a quien llamó la función que puede continuar.
    # Rol arquitectónico: Caso "todo en orden" de la función.
    # Diccionario:
    #   - None: significa "nada"; aquí quiere decir "no hay ningún problema que reportar".
    # ───────────────────────────────────────────────────────────
    return None


# ══════════════════════════════════════════════════════
# NOTA PARA EL APRENDIZ:
# Estas funciones ya se usan: controllers/catalogo.py llama a
# requiere_rol('ADMINISTRADOR') al inicio de sus cinco acciones
# (CU-04 Gestionar catálogo). Ninguna ruta del CU-02 las usa.
# Para proteger una ruta nueva, se usa así:
#
#   @app.route('/futura-ruta-protegida')
#   def futura_ruta():
#       redireccion = requiere_rol('ADMINISTRADOR')
#       if redireccion:
#           return redireccion
#       # ... resto de la lógica de la ruta
#
# Regla de oro: la revisión de seguridad va SIEMPRE como primera
# instrucción de la ruta, antes de leer o cambiar cualquier dato.
# ══════════════════════════════════════════════════════

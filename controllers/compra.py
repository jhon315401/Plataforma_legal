# ═══════════════════════════════════════════════════════════
# ARCHIVO:    controllers/compra.py
# FUNCIÓN:    Controlador del módulo Comprar Documento (Blueprint compra_bp)
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.0 (Incremento Comprar Documento — RN01 a RN22)
# ═══════════════════════════════════════════════════════════
#
# ¿Qué hace este archivo?
# Atiende la ruta /comprar-documento/<id_texto> (métodos GET y POST).
# Cumple el rol de Controlador dentro de la arquitectura MVC:
#   - Verifica en el servidor que el usuario tenga sesión activa y rol CLIENTE.
#   - Delega las consultas y el registro atómico a los Modelos Plantilla y Compra.
#   - Emite los mensajes literales exactos con flash(mensaje, categoria).
#   - Nunca escribe SQL directo ni valida reglas de negocio definitivas por su cuenta.
# ═══════════════════════════════════════════════════════════

# ───────────────────────────────────────────────────────────
# Elemento:           from flask import Blueprint, flash, make_response, redirect, render_template, request, session, url_for
# Comentario técnico: Importa las ocho herramientas de Flask necesarias para crear el grupo de rutas, leer peticiones, manejar sesión, mostrar avisos y responder al navegador.
# Función técnica:    Dar a este archivo el soporte web para recibir solicitudes GET/POST, emitir mensajes flash y aplicar el patrón Post-Redirect-Get.
# Rol arquitectónico: Dependencias del framework web en la capa Controlador.
# Diccionario:
#   - Blueprint: grupo de rutas definido en un archivo independiente que luego se registra en app.py.
#   - flash: guarda un mensaje temporal en la sesión para mostrarlo en la siguiente pantalla.
#   - make_response: envuelve una respuesta HTML para agregarle encabezados HTTP (como anti-caché).
#   - redirect: ordena al navegador abrir otra dirección web (código HTTP 302).
#   - render_template: combina una plantilla HTML de la carpeta templates con datos de Python.
#   - request: objeto con la información enviada por el navegador (método GET/POST y campos del formulario).
#   - session: memoria temporal del usuario autenticado almacenada de forma firmada en el servidor/cookie.
#   - url_for: construye la dirección web de una ruta a partir del nombre de su función.
# ───────────────────────────────────────────────────────────
from flask import (  # type: ignore
    Blueprint,
    flash,
    make_response,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

# ───────────────────────────────────────────────────────────
# Elemento:           from auxiliares_controlador import requiere_rol
# Comentario técnico: Trae la función de apoyo que comprueba si el usuario tiene sesión activa y el rol exigido.
# Función técnica:    Reutilizar la verificación oficial de rol CLIENTE definida para toda la plataforma (RN03, RNF03).
# Rol arquitectónico: Control de acceso centralizado de la capa Controlador.
# Diccionario:
#   - requiere_rol('CLIENTE'): función que devuelve None si el usuario es CLIENTE autenticado, o una redirección si no cumple.
# ───────────────────────────────────────────────────────────
from auxiliares_controlador import requiere_rol

# ───────────────────────────────────────────────────────────
# Elemento:           from logic.compra import Compra y from logic.plantilla import Plantilla
# Comentario técnico: Importa las dos clases del Modelo con las que colabora este Controlador: Compra y Plantilla.
# Función técnica:    Permitir consultar plantillas activas, verificar compras previas exitosas y registrar operaciones de compra en SQLite sin escribir SQL aquí.
# Rol arquitectónico: Comunicación unidireccional Controlador -> Modelo (arquitectura MVC).
# Diccionario:
#   - Compra: clase de logic/compra.py con las reglas de simulación y persistencia de la tabla compras.
#   - Plantilla: clase de logic/plantilla.py con las consultas sobre la tabla plantillas.
# ───────────────────────────────────────────────────────────
from logic.compra import Compra
from logic.plantilla import Plantilla


# ───────────────────────────────────────────────────────────
# Elemento:           compra_bp = Blueprint('compra', __name__)
# Comentario técnico: Crea el Blueprint llamado 'compra' y lo guarda en la variable compra_bp.
# Función técnica:    Agrupar la ruta de Comprar Documento para conectarla luego en app.py mediante app.register_blueprint(compra_bp).
# Rol arquitectónico: Contenedor modular de rutas del incremento Comprar Documento.
# Diccionario:
#   - __name__: variable especial de Python con el nombre del módulo actual; Flask la usa para ubicar recursos.
#   - 'compra': nombre interno del Blueprint; en url_for se referencia como 'compra.comprar_documento'.
# ───────────────────────────────────────────────────────────
compra_bp = Blueprint('compra', __name__)


# ==============================================================
# CONSTANTES DE MENSAJES LITERALES (MATRIZ DE REQUISITOS)
# ==============================================================

# ───────────────────────────────────────────────────────────
# Elemento:           Constantes MSJ_FP_01 y MSJ_FA_01 a MSJ_FA_12
# Comentario técnico: Cadenas de texto fijas en mayúsculas con los mensajes exactos exigidos por el Caso de Uso y la Matriz de Requisitos de Comprar Documento.
# Función técnica:    Centralizar todos los textos literales del flujo principal y de los flujos alternos para evitar errores de escritura y facilitar las pruebas.
# Rol arquitectónico: Contrato de retroalimentación entre el Controlador y la Vista (RN16, RN17, EXC01–EXC03).
# Diccionario:
#   - constante: variable escrita en MAYÚSCULAS cuyo valor no debe cambiar durante la ejecución.
#   - MSJ-FP: mensaje del flujo principal (camino exitoso).
#   - MSJ-FA: mensaje de un flujo alterno o de error controlado.
# ───────────────────────────────────────────────────────────
# >>> INICIO ADENDO INCREMENTO COMPRAR DOCUMENTO v5 — Mensaje literal MSJ-FP-01 actualizado (Matriz v5)
MSJ_FP_01 = '¡Compra realizada exitosamente!'
# <<< FIN ADENDO INCREMENTO COMPRAR DOCUMENTO v5
MSJ_FA_01 = 'La plantilla solicitada no existe'
MSJ_FA_02 = 'No fue posible verificar la disponibilidad de la plantilla. Intente nuevamente'
MSJ_FA_03 = 'La plantilla ya no está disponible'
MSJ_FA_04 = 'Ya adquirió esta plantilla'
MSJ_FA_05 = 'No fue posible completar la verificación. Intente nuevamente'
MSJ_FA_09 = 'No fue posible guardar la operación. Intente nuevamente'
MSJ_FA_11 = 'La compra no fue aprobada por fondos insuficientes. Puede intentarlo nuevamente'
MSJ_FA_12 = 'Ocurrió un error al procesar la compra. Intente nuevamente'


# ==============================================================
# FUNCIONES DE APOYO INTERNAS DEL CONTROLADOR
# ==============================================================

# ───────────────────────────────────────────────────────────
# Elemento:           def _convertir_id(id_texto)
# Comentario técnico: Función interna que revisa si el texto recibido de la URL contiene solo dígitos y representa un número entero mayor que cero.
# Función técnica:    Rechazar identificadores alterados, letras, cero o negativos antes de consultar la base de datos (RN05, RNF05).
# Rol arquitectónico: Saneamiento de entrada de ruta en la capa Controlador.
# Diccionario:
#   - guion bajo (_): convención de Python para indicar que una función es de uso interno del archivo.
#   - isdigit(): devuelve True únicamente si todos los caracteres del texto son dígitos del 0 al 9.
#   - int(): convierte un texto numérico en número entero.
# ───────────────────────────────────────────────────────────
def _convertir_id(id_texto):
    if not id_texto or not str(id_texto).isdigit():
        return None
    numero = int(id_texto)
    if numero <= 0:
        return None
    return numero


# ───────────────────────────────────────────────────────────
# Elemento:           def _formatear_precio(precio_entero)
# Comentario técnico: Formatea un número entero en pesos colombianos anteponiendo "$ " y usando punto como separador de miles.
# Función técnica:    Presentar el precio en el formato oficial "$ 25.000", idéntico al de Gestionar catálogo y Página de Documento (RN10, RNF10).
# Rol arquitectónico: Transformación de presentación en el Controlador antes de entregar datos a la Vista.
# Diccionario:
#   - f"$ {int(precio_entero):,}": f-string que inserta comas cada tres dígitos; luego .replace(',', '.') cambia las comas por puntos.
# ───────────────────────────────────────────────────────────
def _formatear_precio(precio_entero):
    return f"$ {int(precio_entero):,}".replace(',', '.')


# ───────────────────────────────────────────────────────────
# Elemento:           def _sin_cache(respuesta)
# Comentario técnico: Agrega encabezados HTTP anti-caché a la respuesta devuelta al navegador.
# Función técnica:    Evitar que el navegador muestre un resumen de compra guardado en memoria al usar el botón "Atrás" después de cerrar sesión o finalizar la compra (RN04, RNF04).
# Rol arquitectónico: Medida de seguridad de sesión en la capa Controlador.
# Diccionario:
#   - caché: memoria temporal del navegador donde guarda copias de páginas visitadas.
#   - no-store / no-cache: órdenes HTTP que prohíben al navegador guardar una copia de la página.
# ───────────────────────────────────────────────────────────
def _sin_cache(respuesta):
    respuesta.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    respuesta.headers['Pragma'] = 'no-cache'
    respuesta.headers['Expires'] = '0'
    return respuesta


# ───────────────────────────────────────────────────────────
# Elemento:           def _validar_acceso_cliente(plantilla_id)
# Comentario técnico: Comprueba primero si existe sesión activa (guardando plantilla_pendiente_compra si falta) y luego exige rol CLIENTE mediante requiere_rol('CLIENTE').
# Función técnica:    Cumplir RN02, RN03 y RN04 (pasos 3, 3.1, 3.2 y 3.3): redirigir al Visitante o sesión expirada a CU-02 conservando el ID, y rechazar al Administrador manteniendo el modo de revisión.
# Rol arquitectónico: Portero de autorización específico de Comprar Documento en el Controlador.
# Diccionario:
#   - plantilla_pendiente_compra: clave temporal en sesión para retornar al usuario a la misma Página de Documento después de iniciar sesión en CU-02.
#   - session.pop(clave, None): elimina una clave de la sesión sin producir error si no existía.
# ───────────────────────────────────────────────────────────
def _validar_acceso_cliente(plantilla_id):
    # Paso 3.1 y 3.3 (RN02, RN04): si no hay sesión activa o expiró, conservar ID y enviar a CU-02
    if not session.get('cliente_id'):
        if plantilla_id is not None:
            session['plantilla_pendiente_compra'] = plantilla_id
        return redirect(url_for('ingreso'))

    # Paso 3.2 (RN03, RNF03): exigir rol exactamente igual a CLIENTE desde la sesión del servidor
    if requiere_rol('CLIENTE') is not None:
        session.pop('plantilla_pendiente_compra', None)
        if plantilla_id is not None:
            return redirect(url_for('detalle_plantilla', id_texto=plantilla_id))
        return redirect(url_for('inicio'))

    return None


# ==============================================================
# RUTA PRINCIPAL: COMPRAR DOCUMENTO (GET Y POST)
# ==============================================================

# ───────────────────────────────────────────────────────────
# Elemento:           @compra_bp.route('/comprar-documento/<id_texto>', methods=['GET', 'POST']) y def comprar_documento(id_texto)
# Comentario técnico: Conecta la dirección /comprar-documento/<id_texto> con la función comprar_documento, atendiendo solicitudes GET (resumen) y POST (confirmación de simulación).
# Función técnica:    Orquestar los pasos 3 al 14 y flujos alternos 3.1 al 13.3 del Caso de Uso Comprar Documento.
# Rol arquitectónico: Función de ruta principal del incremento Comprar Documento en la capa Controlador.
# Diccionario:
#   - GET: solicitud usada para validar disponibilidad y mostrar la pantalla de resumen de compra.
#   - POST: solicitud usada para enviar el resultado elegido en la simulación y registrarlo en SQLite.
#   - Post-Redirect-Get: patrón web donde un POST exitoso siempre responde con una redirección para evitar reenvíos duplicados al recargar.
# ───────────────────────────────────────────────────────────
@compra_bp.route('/comprar-documento/<id_texto>', methods=['GET', 'POST'])
def comprar_documento(id_texto):
    # ───────────────────────────────────────────────────────────
    # Elemento:           plantilla_id = _convertir_id(id_texto) y redireccion = _validar_acceso_cliente(plantilla_id)
    # Comentario técnico: Valida primero el formato entero positivo del ID y ejecuta el control de sesión y rol en cada solicitud GET o POST.
    # Función técnica:    Garantizar que ninguna consulta ni escritura ocurra sin sesión vigente y rol CLIENTE (RN02, RN03, RN04).
    # Rol arquitectónico: Primera barrera obligatoria de seguridad de la ruta.
    # Diccionario:
    #   - redireccion: respuesta HTTP 302 devuelta cuando falta sesión o el rol no es CLIENTE; vale None si el acceso fue autorizado.
    # ───────────────────────────────────────────────────────────
    plantilla_id = _convertir_id(id_texto)
    redireccion = _validar_acceso_cliente(plantilla_id)
    if redireccion is not None:
        return redireccion

    # ───────────────────────────────────────────────────────────
    # Elemento:           if plantilla_id is None: flash(MSJ_FA_01, 'excepcion') y redirect(url_for('inicio'))
    # Comentario técnico: Si el identificador recibido en la URL no es un entero positivo válido, emite MSJ-FA-01 y redirige a la Página Principal.
    # Función técnica:    Rechazar identificadores manipulados antes de consultar SQLite (RN05, RNF05, pasos 5.1 y 11.1).
    # Rol arquitectónico: Protección de entrada en el Controlador.
    # Diccionario:
    #   - 'excepcion': categoría de mensaje flash que activa el estilo visual .mensaje-excepcion.
    # ───────────────────────────────────────────────────────────
    if plantilla_id is None:
        flash(MSJ_FA_01, 'excepcion')
        return redirect(url_for('inicio'))

    # ───────────────────────────────────────────────────────────
    # Elemento:           usuario_id = session.get('cliente_id')
    # Comentario técnico: Obtiene el identificador del cliente exclusivamente desde la sesión firmada del servidor.
    # Función técnica:    Impedir que un usuario suplante a otro enviando un identificador distinto por formulario o URL (RN07, RNF07).
    # Rol arquitectónico: Garantía de integridad de identidad en el Controlador.
    # Diccionario:
    #   - cliente_id: clave de sesión guardada al iniciar sesión en CU-02.
    # ───────────────────────────────────────────────────────────
    usuario_id = session.get('cliente_id')

    # ==========================================================
    # RAMA GET — PASOS 4 AL 9: VALIDAR DISPONIBILIDAD Y RESUMEN
    # ==========================================================
    if request.method == 'GET':
        # ───────────────────────────────────────────────────────────
        # Elemento:           exito_p, resultado_p = Plantilla.consultar_plantilla_por_id(plantilla_id)
        # Comentario técnico: Pide al Modelo Plantilla los datos públicos de la plantilla y verifica existencia y estado ACTIVO.
        # Función técnica:    Cumplir pasos 5, 5.1, 5.2, 6 y 6.1 (RN05, RN06) sin exponer nunca el campo archivo_word (RN10, RN19).
        # Rol arquitectónico: Delegación de consulta de disponibilidad del Controlador al Modelo Plantilla.
        # Diccionario:
        #   - exito_p: True si la plantilla existe y está ACTIVO; False si no existe, está INACTIVA o hubo error de BD.
        # ───────────────────────────────────────────────────────────
        exito_p, resultado_p = Plantilla.consultar_plantilla_por_id(plantilla_id)
        if not exito_p:
            if resultado_p == Plantilla.ERROR_BD:
                flash(MSJ_FA_02, 'excepcion')
                return redirect(url_for('detalle_plantilla', id_texto=plantilla_id))
            if resultado_p == 'INACTIVA':
                flash(MSJ_FA_03, 'excepcion')
                return redirect(url_for('inicio'))
            flash(MSJ_FA_01, 'excepcion')
            return redirect(url_for('inicio'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           ok_c, ya_adquirida = Compra.tiene_compra_exitosa(usuario_id, plantilla_id)
        # Comentario técnico: Consulta en el Modelo Compra si el cliente ya tiene una adquisición con resultado 'ÉXITO' para esta plantilla.
        # Función técnica:    Cumplir pasos 7, 7.1, 7.2 y 7.3 (RN07, RN08): bloquear compras exitosas duplicadas, permitir reintento si solo hubo NO APROBADO o EXCEPCIÓN, e informar error técnico sin avanzar.
        # Rol arquitectónico: Delegación de verificación de unicidad al Modelo Compra.
        # Diccionario:
        #   - ya_adquirida: True si ya existe una fila 'ÉXITO' para este cliente y plantilla; False en caso contrario.
        # ───────────────────────────────────────────────────────────
        ok_c, ya_adquirida = Compra.tiene_compra_exitosa(usuario_id, plantilla_id)
        if not ok_c:
            flash(MSJ_FA_05, 'excepcion')
            return redirect(url_for('detalle_plantilla', id_texto=plantilla_id))

        if ya_adquirida:
            flash(MSJ_FA_04, 'excepcion')
            return redirect(url_for('detalle_plantilla', id_texto=plantilla_id))

        # ───────────────────────────────────────────────────────────
        # Elemento:           resumen_plantilla y render_template('comprar_documento.html', ...)
        # Comentario técnico: Arma un diccionario únicamente con los cuatro datos oficiales del resumen (nombre, categoría, versión y precio formateado) y renderiza la vista sin caché.
        # Función técnica:    Presentar al Cliente Autenticado el resumen de compra cumpliendo RN09, RN10 y RN19 sin exponer el archivo Word.
        # Rol arquitectónico: Entrega controlada de datos del Controlador hacia la Vista (pasos 8 y 9).
        # Diccionario:
        #   - diccionario: estructura de Python con pares clave-valor que la plantilla Jinja2 lee con plantilla.nombre, plantilla.precio_formateado, etc.
        # ───────────────────────────────────────────────────────────
        resumen_plantilla = {
            'id': resultado_p['id'],
            'nombre': resultado_p['nombre'],
            'categoria': resultado_p['categoria'],
            'version': resultado_p['version'],
            'precio_formateado': _formatear_precio(resultado_p['precio']),
        }

        respuesta = make_response(
            render_template(
                'comprar_documento.html',
                plantilla=resumen_plantilla,
                resultados_permitidos=Compra.RESULTADOS_PERMITIDOS,
            )
        )
        return _sin_cache(respuesta)

    # ==========================================================
    # RAMA POST — PASOS 10 AL 14: REGISTRAR SIMULACIÓN Y REDIRIGIR
    # ==========================================================

    # ───────────────────────────────────────────────────────────
    # Elemento:           resultado = request.form.get('resultado_simulacion', '').strip()
    # Comentario técnico: Lee el valor elegido en el grupo de opciones de simulación y retira espacios sobrantes en los extremos.
    # Función técnica:    Capturar la selección del Cliente Autenticado (paso 10) para entregarla al Modelo sin confiar en el navegador.
    # Rol arquitectónico: Lectura de entrada POST en la capa Controlador.
    # Diccionario:
    #   - request.form.get('campo', ''): lee un campo del formulario POST; devuelve texto vacío si no llegó.
    #   - strip(): elimina espacios en blanco al principio y al final del texto.
    # ───────────────────────────────────────────────────────────
    resultado = request.form.get('resultado_simulacion', '').strip()

    # ───────────────────────────────────────────────────────────
    # Elemento:           ok_reg, codigo = Compra.registrar_compra(usuario_id, plantilla_id, resultado)
    # Comentario técnico: Delega al Modelo la validación del dominio (RN11), la revalidación de existencia y estado ACTIVO (RN12, RN13), el control de duplicados (RN15) y la inserción atómica (RN14, RN21).
    # Función técnica:    Ejecutar los pasos 11 y 12 dentro de una sola transacción SQLite segura.
    # Rol arquitectónico: Delegación de la operación de escritura del Controlador al Modelo.
    # Diccionario:
    #   - ok_reg: True si la fila quedó guardada en compras; False si alguna regla o error impidió el registro.
    #   - codigo: el resultado guardado ('ÉXITO', 'NO APROBADO' o 'EXCEPCIÓN DEL SISTEMA') o el código exacto del rechazo/error.
    # ───────────────────────────────────────────────────────────
    ok_reg, codigo = Compra.registrar_compra(usuario_id, plantilla_id, resultado)

    # ───────────────────────────────────────────────────────────
    # Elemento:           Bloque if not ok_reg (manejo de pasos 10.1, 11.1, 11.2, 11.3, 12.1 y 12.2)
    # Comentario técnico: Traduce cada código de rechazo o fallo devuelto por el Modelo en el mensaje literal oficial y la redirección exigida por la Matriz de Requisitos.
    # Función técnica:    Garantizar que ante manipulaciones, plantillas eliminadas/inactivas, duplicados concurrentes o fallos técnicos no se confirme ninguna adquisición.
    # Rol arquitectónico: Enrutamiento de flujos alternos y excepciones en el Controlador.
    # Diccionario:
    #   - flujo alterno: desviación controlada respecto al camino exitoso del caso de uso.
    # ───────────────────────────────────────────────────────────
    if not ok_reg:
        if codigo == Compra.RESULTADO_INVALIDO:
            # Paso 10.1 (RN11): rechazar solicitud manipulada sin registrar ninguna operación
            return redirect(url_for('compra.comprar_documento', id_texto=plantilla_id))
        if codigo == Compra.NO_EXISTE:
            # Paso 11.1 (RN12): plantilla eliminada antes de registrar
            flash(MSJ_FA_01, 'excepcion')
            return redirect(url_for('inicio'))
        if codigo == Compra.INACTIVA:
            # Paso 11.2 (RN13): plantilla desactivada concurrentemente antes de registrar
            flash(MSJ_FA_03, 'excepcion')
            return redirect(url_for('inicio'))
        if codigo == Compra.ERROR_BD_PLANTILLA:
            # Paso 11.3 (EXC01): error técnico al revalidar disponibilidad en plantillas
            flash(MSJ_FA_02, 'excepcion')
            return redirect(url_for('compra.comprar_documento', id_texto=plantilla_id))
        if codigo == Compra.YA_ADQUIRIDA:
            # Paso 12.2 (RN15): segunda adquisición exitosa bloqueada durante el registro
            flash(MSJ_FA_04, 'excepcion')
            return redirect(url_for('detalle_plantilla', id_texto=plantilla_id))
        # Paso 12.1 (EXC03): error técnico al guardar en la tabla compras
        flash(MSJ_FA_09, 'excepcion')
        return redirect(url_for('compra.comprar_documento', id_texto=plantilla_id))

    # >>> INICIO ADENDO INCREMENTO COMPRAR DOCUMENTO v5 — Cierre PRG hacia página «Resultado de compra» (Pasos 13–15, RN16–RN19)
    # ───────────────────────────────────────────────────────────
    # Elemento:           session['resultado_compra_reciente'] = {...} y return redirect(url_for('compra.resultado_compra'))
    # Comentario técnico: Guarda temporalmente en la sesión del servidor los datos de la operación recién persistida y redirige por HTTP 302 a /comprar-documento/resultado.
    # Función técnica:    Aplica el patrón Post-Redirect-Get (PRG) para que recargar la página no reenvíe el formulario POST ni intente duplicar la compra (RN16–RN18, RNF18).
    # Rol arquitectónico: Conecta el cierre del Paso 12 con la nueva vista «Resultado de compra» sin romper el módulo Mis compras.
    # Diccionario:
    #   - Post-Redirect-Get (PRG): patrón web donde un POST exitoso siempre responde con una redirección hacia un GET.
    #   - session: memoria temporal del servidor por usuario autenticado.
    # ───────────────────────────────────────────────────────────
    session['resultado_compra_reciente'] = {
        'compra_id': codigo['id'],
        'plantilla_id': plantilla_id,
        'nombre': codigo['nombre'],
        'categoria': codigo['categoria'],
        'version': codigo['version'],
        'precio_texto': _formatear_precio(codigo['precio']),
        'resultado': codigo['resultado'],
    }
    return redirect(url_for('compra.resultado_compra'))


# ───────────────────────────────────────────────────────────
# Elemento:           @compra_bp.route('/comprar-documento/resultado', methods=['GET']) y def resultado_compra()
# Comentario técnico: Ruta GET del Blueprint compra_bp que presenta la página «Resultado de compra» inmediatamente después del registro.
# Función técnica:    Revalida sesión activa y rol CLIENTE (Paso 3.3), consume la operación recién guardada en sesión (Paso 13.3), selecciona MSJ-FP-01 / MSJ-FA-11 / MSJ-FA-12 y renderiza resultado_compra.html con cabeceras anti-caché.
# Rol arquitectónico: Controlador de la Actividad 8 (Pasos 13–15, RN16–RN19) con salidas exclusivas a «Mis compras» (14.1) y «Página de Documento» (14.2).
# Diccionario:
#   - session.pop('resultado_compra_reciente', None): lee y elimina el dato de la sesión para evitar accesos fuera de contexto al recargar o entrar directo por URL (Paso 13.3).
#   - _sin_cache(): agrega cabeceras HTTP no-store para que el botón Atrás no muestre datos obsoletos.
# ───────────────────────────────────────────────────────────
@compra_bp.route('/comprar-documento/resultado', methods=['GET'])
def resultado_compra():
    redireccion = requiere_rol('CLIENTE')
    if redireccion is not None:
        return redireccion

    operacion = session.pop('resultado_compra_reciente', None)
    if not isinstance(operacion, dict) or not operacion.get('resultado'):
        # Paso 13.3: acceso directo sin operación recién registrada válida en sesión
        return redirect(url_for('inicio'))

    resultado_op = operacion['resultado']
    if resultado_op == Compra.RESULTADO_EXITO:
        mensaje_resultado = MSJ_FP_01
        tipo_mensaje = 'exito'
    elif resultado_op == Compra.RESULTADO_NO_APROBADO:
        mensaje_resultado = MSJ_FA_11
        tipo_mensaje = 'excepcion'
    else:
        mensaje_resultado = MSJ_FA_12
        tipo_mensaje = 'excepcion'

    respuesta = make_response(
        render_template(
            'resultado_compra.html',
            operacion=operacion,
            mensaje_resultado=mensaje_resultado,
            tipo_mensaje=tipo_mensaje,
        )
    )
    return _sin_cache(respuesta)
    # <<< FIN ADENDO INCREMENTO COMPRAR DOCUMENTO v5

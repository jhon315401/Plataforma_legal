# ═══════════════════════════════════════════════════════════
# ARCHIVO:    controllers/mis_compras.py
# FUNCIÓN:    Controlador modular (Blueprint) del Caso de Uso: Mis compras
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.0
# ═══════════════════════════════════════════════════════════
#
# ¿Qué hace este archivo?
# Atiende las solicitudes HTTP del módulo «Mis compras»:
#   1. GET /mis-compras                        -> consulta inicial y filtrado combinado.
#   2. GET /mis-compras/descargar/<id_texto>   -> descarga segura e ilimitada del archivo .docx.
# No contiene consultas SQL (delegadas a logic/compra.py) ni modifica otros módulos.
# ═══════════════════════════════════════════════════════════

# ───────────────────────────────────────────────────────────
# Elemento:           import os
# Comentario técnico: Importa el módulo estándar del sistema operativo para manipular nombres y rutas de archivos de forma segura.
# Función técnica:    Permite comprobar con os.path.isfile() si el archivo Word existe y extraer solo el nombre base con os.path.basename().
# Rol arquitectónico: Utilidad de verificación de archivos en la capa Controlador (el Modelo no toca el disco).
# Diccionario:
#   - os.path.basename(): extrae únicamente el nombre del archivo, evitando recorridos de carpetas (path traversal).
#   - os.path.isfile(): devuelve True solo si el archivo existe físicamente en disco.
# ───────────────────────────────────────────────────────────
import os

# ───────────────────────────────────────────────────────────
# Elemento:           from flask import Blueprint, flash, redirect, render_template, request, send_from_directory, session, url_for
# Comentario técnico: Trae las herramientas de Flask necesarias para crear el Blueprint, leer la sesión/filtros y enviar archivos descargables.
# Función técnica:    Construye las respuestas HTTP del módulo (vistas HTML, redirecciones, mensajes flash y descarga adjunta).
# Rol arquitectónico: Dependencias web de la capa Controlador.
# Diccionario:
#   - Blueprint: grupo de rutas definido en un archivo aparte que luego se registra en app.py.
#   - send_from_directory: envía un archivo de una carpeta controlada como adjunto descargable sin revelar rutas internas.
#   - flash(mensaje, categoria): guarda un aviso temporal que se muestra en la siguiente página.
# ───────────────────────────────────────────────────────────
from flask import (  # type: ignore
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    send_from_directory,
    session,
    url_for,
)

# ───────────────────────────────────────────────────────────
# Elemento:           from auxiliares_controlador import requiere_rol
# Comentario técnico: Importa el portero oficial de sesión y rol ya existente en el proyecto Legalis.
# Función técnica:    Verifica en el servidor que exista sesión activa y que el rol sea exactamente CLIENTE.
# Rol arquitectónico: Reutilización del control de acceso central del proyecto (RN02, RN03, RN04).
# Diccionario:
#   - requiere_rol('CLIENTE'): función de auxiliares_controlador.py que devuelve una redirección si no autoriza, o None si aprueba.
# ───────────────────────────────────────────────────────────
from auxiliares_controlador import requiere_rol

# ───────────────────────────────────────────────────────────
# Elemento:           from database.config import RUTA_WORD_PRIVADA
# Comentario técnico: Importa la ruta absoluta centralizada del almacenamiento privado de archivos Word (.docx).
# Función técnica:    Indica al Controlador dónde buscar el archivo .docx verificado sin repetir rutas fijas en el código (RN17, RNF17).
# Rol arquitectónico: Reutilización de la configuración global de almacenamiento privado fuera de static/.
# Diccionario:
#   - RUTA_WORD_PRIVADA: constante definida en database/config.py que apunta a almacen_privado/plantillas_word/.
#   - almacenamiento privado: carpeta fuera de static/ inaccesible directamente desde el navegador.
# ───────────────────────────────────────────────────────────
from database.config import RUTA_WORD_PRIVADA

# ───────────────────────────────────────────────────────────
# Elemento:           from logic.compra import Compra
# Comentario técnico: Importa la clase Compra de la capa Modelo.
# Función técnica:    Delegar la normalización de filtros, la consulta histórica en compras y la validación de titularidad/resultado.
# Rol arquitectónico: Conexión Controlador -> Modelo (arquitectura MVC).
# Diccionario:
#   - Compra: clase del archivo logic/compra.py encargada de las reglas y consultas SQL de compras.
# ───────────────────────────────────────────────────────────
from logic.compra import Compra

# ───────────────────────────────────────────────────────────
# Elemento:           mis_compras_bp = Blueprint('mis_compras', __name__)
# Comentario técnico: Crea el Blueprint del módulo bajo el nombre interno 'mis_compras'.
# Función técnica:    Agrupa las rutas de historial y descarga para conectarlas en app.py con app.register_blueprint(mis_compras_bp).
# Rol arquitectónico: Modularización del Controlador al nivel de catalogo_bp y compra_bp.
# Diccionario:
#   - endpoint con Blueprint: se referencia en url_for() como 'mis_compras.<nombre_funcion>'.
# ───────────────────────────────────────────────────────────
mis_compras_bp = Blueprint('mis_compras', __name__)


# ───────────────────────────────────────────────────────────
# Elemento:           def _validar_sesion_y_rol_cliente(es_accion_posterior=False)
# Comentario técnico: Función auxiliar interna que prepara el manejo de Alt 2.1, Alt 2.2 (MSJ-FA-01) y Alt 2.3 (MSJ-FA-02) y ejecuta requiere_rol('CLIENTE').
# Función técnica:    Conserva /mis-compras en sesión para visitantes en consulta inicial, avisa MSJ-FA-02 si la sesión expiró antes de filtrar/descargar, avisa MSJ-FA-01 si el rol es distinto de CLIENTE y delega siempre la autorización final a requiere_rol('CLIENTE').
# Rol arquitectónico: Validación independiente en cada solicitud HTTP del módulo sin alterar auxiliares_controlador.py (RN02–RN04, RNF02–RNF04).
# Diccionario:
#   - es_accion_posterior: True cuando la solicitud corresponde a filtrar o descargar; False en la consulta inicial.
#   - destino_mis_compras: clave temporal en sesión que lee ingreso() en app.py para retornar a /mis-compras (Alt 2.1).
#   - session.pop(clave, None): elimina una clave de la sesión si existe, sin generar error si no existe.
# ───────────────────────────────────────────────────────────
def _validar_sesion_y_rol_cliente(es_accion_posterior=False):
    if not session.get('cliente_id'):
        if es_accion_posterior:
            # Alt 2.3 (MSJ-FA-02): sesión expirada o cerrada antes de filtrar o descargar.
            flash('Su sesión ha expirado o fue cerrada. Inicie sesión nuevamente para continuar.', 'excepcion')
        else:
            # Alt 2.1: conserva el destino /mis-compras en sesión antes de ir a /ingreso (CU-02).
            session['destino_mis_compras'] = '/mis-compras'
    elif session.get('rol') != 'CLIENTE':
        # Alt 2.2 (MSJ-FA-01): rol ADMINISTRADOR u otro distinto de CLIENTE.
        session.pop('destino_mis_compras', None)
        flash('No tiene autorización para acceder a «Mis compras».', 'excepcion')

    redireccion = requiere_rol('CLIENTE')
    if redireccion is not None:
        return redireccion
    return None


# ───────────────────────────────────────────────────────────
# Elemento:           @mis_compras_bp.route('/mis-compras', methods=['GET']) y def ver_historial()
# Comentario técnico: Atiende la carga inicial del historial y la consulta filtrada al pulsar «Filtrar» o «Limpiar filtros».
# Función técnica:    Revalida sesión/rol en servidor, lee session['cliente_id'], consulta Compra.listar_por_cliente() y renderiza mis_compras.html dentro de base.html.
# Rol arquitectónico: Controlador de las Actividades 1, 2 y 3 (Pasos 1–12, Alt 2.1–2.3, Alt 4.1–4.2, Alt 10.1–12.1).
# Diccionario:
#   - request.args: parámetros enviados en la URL por un formulario GET (?nombre=...&categoria=...&resultado=...).
#   - es_busqueda: booleano que distingue la consulta inicial (Alt 4.1 / Alt 4.2) de una consulta filtrada (Alt 11.1 / Alt 11.2).
#   - render_template: combina una plantilla HTML de templates/ con variables de Python para enviarla al navegador.
# ───────────────────────────────────────────────────────────
@mis_compras_bp.route('/mis-compras', methods=['GET'])
def ver_historial():
    es_busqueda = any(k in request.args for k in ('nombre', 'categoria', 'resultado'))

    redireccion = _validar_sesion_y_rol_cliente(es_accion_posterior=es_busqueda)
    if redireccion is not None:
        return redireccion

    # Paso 3 (RN05): el identificador del cliente se obtiene exclusivamente desde la sesión del servidor.
    cliente_id = session['cliente_id']

    nombre = request.args.get('nombre', '')
    categoria = request.args.get('categoria', 'Todas')
    resultado = request.args.get('resultado', 'Todos')
    filtros = Compra.normalizar_filtros(nombre, categoria, resultado)

    # Pasos 4–6 y 11–12: consulta en la tabla compras a través del Modelo.
    ok, respuesta = Compra.listar_por_cliente(
        cliente_id,
        nombre=filtros['nombre'],
        categoria=filtros['categoria'],
        resultado=filtros['resultado'],
    )

    if not ok:
        if es_busqueda:
            # Alt 11.2 (MSJ-FA-06 / EXC01): texto literal conservado sin cambios.
            flash('No fue posible realizar la búsqueda. Intente nuevamente', 'excepcion')
        else:
            # Alt 4.2 (MSJ-FA-04 / EXC01): no presenta información incompleta como historial definitivo.
            flash('No fue posible consultar su historial de compras. Intente nuevamente', 'excepcion')

        return render_template(
            'mis_compras.html',
            compras=[],
            filtros=filtros,
            categorias=Compra.CATEGORIAS_VALIDAS,
            resultados=Compra.RESULTADOS_PERMITIDOS,
            error_consulta=True,
            es_busqueda=es_busqueda,
        )

    return render_template(
        'mis_compras.html',
        compras=respuesta,
        filtros=filtros,
        categorias=Compra.CATEGORIAS_VALIDAS,
        resultados=Compra.RESULTADOS_PERMITIDOS,
        error_consulta=False,
        es_busqueda=es_busqueda,
    )


# ───────────────────────────────────────────────────────────
# Elemento:           @mis_compras_bp.route('/mis-compras/descargar/<id_texto>', methods=['GET']) y def descargar_documento(id_texto)
# Comentario técnico: Atiende la descarga segura de un documento Word (.docx) de una adquisición exitosa del cliente autenticado.
# Función técnica:    Revalida sesión/rol (Alt 2.3), verifica ID/titularidad (Alt 14.1) y resultado ÉXITO (Alt 15.1) en el Modelo, comprueba el archivo en almacen_privado/plantillas_word/ (Alt 16.1–16.3) y lo envía como adjunto sin alterar la tabla compras (Alt 17.1, RN18–RN19).
# Rol arquitectónico: Controlador de la Actividad 4 (Pasos 13–19, RF14–RF19, EXC02, EXC03).
# Diccionario:
#   - id_texto: identificador de compra recibido como texto en la URL para validarlo sin excepciones de tipo.
#   - as_attachment=True: indica al navegador que descargue el archivo en lugar de intentar abrirlo en línea.
#   - try / except: estructura que atrapa errores inesperados para responder con un mensaje seguro sin exponer detalles técnicos.
# ───────────────────────────────────────────────────────────
@mis_compras_bp.route('/mis-compras/descargar/<id_texto>', methods=['GET'])
def descargar_documento(id_texto):
    redireccion = _validar_sesion_y_rol_cliente(es_accion_posterior=True)
    if redireccion is not None:
        return redireccion

    cliente_id = session['cliente_id']
    ok, datos = Compra.obtener_compra_para_descarga(id_texto, cliente_id)

    if not ok:
        if datos in (Compra.ID_INVALIDO, Compra.NO_AUTORIZADA):
            # Alt 14.1 (MSJ-FA-07): ID inválido, inexistente o perteneciente a otro usuario.
            flash('La solicitud de descarga fue rechazada porque la compra no es válida o no pertenece a su cuenta.', 'excepcion')
        elif datos == Compra.NO_EXITOSA:
            # Alt 15.1 (MSJ-FA-08): resultado distinto de ÉXITO (incluso mediante acceso directo por URL).
            flash('La descarga está habilitada únicamente para compras con resultado ÉXITO.', 'excepcion')
        else:
            # Alt 16.2 (MSJ-FA-10): error técnico al localizar o preparar el archivo sin detalles internos.
            flash('No fue posible preparar el documento para su descarga. Intente nuevamente', 'excepcion')
        return redirect(url_for('mis_compras.ver_historial'))

    try:
        nombre_archivo = os.path.basename(str(datos.get('archivo_word') or ''))
        ruta_archivo = os.path.join(RUTA_WORD_PRIVADA, nombre_archivo)
        if not nombre_archivo or not os.path.isfile(ruta_archivo):
            # Alt 16.1 (MSJ-FA-09 / EXC02): archivo inexistente en el almacenamiento privado.
            flash('El documento no está disponible para descarga. Comuníquese con soporte', 'excepcion')
            return redirect(url_for('mis_compras.ver_historial'))
    except Exception:
        # Alt 16.2 (MSJ-FA-10 / EXC02): error técnico al localizar o preparar sin exponer rutas internas.
        flash('No fue posible preparar el documento para su descarga. Intente nuevamente', 'excepcion')
        return redirect(url_for('mis_compras.ver_historial'))

    try:
        # Paso 17 (RN18): envía el .docx como adjunto descargable sin registrar nuevas compras ni limitar descargas.
        return send_from_directory(
            RUTA_WORD_PRIVADA,
            nombre_archivo,
            as_attachment=True,
        )
    except Exception:
        # Alt 17.1 (MSJ-FA-11 / EXC03): permite reintentar desde el mismo registro sin alterar la tabla compras.
        flash('No fue posible completar la descarga. Intente nuevamente', 'excepcion')
        return redirect(url_for('mis_compras.ver_historial'))

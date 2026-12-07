# >>> INICIO INCREMENTO CONSULTAR COMPRAS
# ═══════════════════════════════════════════════════════════
# ARCHIVO:    controllers/consulta_compras_admin.py
# FUNCIÓN:    Capa Controlador (Blueprint) del Caso de Uso: Consultar compras (Panel Administrador)
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.0 (Incremento Consultar compras — RN01 a RN19)
# ═══════════════════════════════════════════════════════════
#
# ¿Qué hace este archivo?
# Atiende las dos rutas exclusivas del Administrador en modo de solo lectura:
#   1. GET /admin/consultar-compras      -> carga inicial, filtrado combinado y limpieza de filtros.
#   2. GET /admin/consultar-compras/pdf  -> construcción en memoria y descarga del informe PDF general.
#
# Reglas estrictas de este archivo:
#   - Verifica sesión activa y rol ADMINISTRADOR en cada solicitud con requiere_rol('ADMINISTRADOR').
#   - Envía cabeceras HTTP de no caché en todas las respuestas (RN04, RNF04).
#   - Nunca escribe SQL directo (delega a ConsultaComprasAdmin en logic/consulta_compras_admin.py).
#   - Construye el PDF en memoria (io.BytesIO) sin crear archivos temporales en disco (RN16, RNF16).
# ═══════════════════════════════════════════════════════════

# ───────────────────────────────────────────────────────────
# Elemento:           import io y from datetime import datetime
# Comentario técnico: io ofrece flujos binarios en memoria RAM (BytesIO); datetime entrega la fecha y hora actual del servidor.
# Función técnica:    Cuando Python ejecuta estas importaciones, habilita armar el PDF en memoria sin tocar el disco y estampar la hora de generación (DD/MM/AAAA HH:MM).
# Rol arquitectónico: Cumple RN15 y RN16 (encabezado con fecha/hora y cero archivos temporales huérfanos en el servidor).
# Diccionario:        Herramientas estándar de Python para manejar archivos en memoria RAM y consultar la fecha actual.
# ───────────────────────────────────────────────────────────
import io
from datetime import datetime

# ───────────────────────────────────────────────────────────
# Elemento:           from flask import Blueprint, flash, make_response, render_template, request, send_file, session
# Comentario técnico: Trae las siete piezas de Flask necesarias para crear el Blueprint, emitir avisos flash, leer filtros/sesión y entregar HTML o PDF.
# Función técnica:    Permite construir respuestas HTTP con cabeceras anti-caché, leer parámetros GET y enviar el PDF como adjunto descargable.
# Rol arquitectónico: Dependencias web exclusivas de la capa Controlador (la capa Modelo nunca importa Flask).
# Diccionario:        Herramientas de Flask para enrutar peticiones web, gestionar sesiones y enviar respuestas al navegador.
# ───────────────────────────────────────────────────────────
from flask import (  # type: ignore
    Blueprint,
    flash,
    make_response,
    render_template,
    request,
    send_file,
    session,
)

# ───────────────────────────────────────────────────────────
# Elemento:           from auxiliares_controlador import requiere_rol
# Comentario técnico: Importa el verificador oficial de sesión y rol ya existente en auxiliares_controlador.py (se invoca como función dentro de cada ruta).
# Función técnica:    Comprueba en el servidor que exista session['cliente_id'] y que session['rol'] sea exactamente 'ADMINISTRADOR'.
# Rol arquitectónico: Reutiliza el control de acceso central del proyecto sin duplicar reglas ni alterar archivos cerrados (RN02–RN04, RNF03).
# Diccionario:        Portero de seguridad del servidor que impide el acceso a usuarios sin sesión o sin rol autorizado.
# ───────────────────────────────────────────────────────────
from auxiliares_controlador import requiere_rol

# ───────────────────────────────────────────────────────────
# Elemento:           from logic.consulta_compras_admin import ConsultaComprasAdmin
# Comentario técnico: Importa la clase de la capa Modelo encargada de las consultas SQL parametrizadas de solo lectura.
# Función técnica:    Conecta el Controlador con los métodos obtener_datos_panel(), obtener_datos_informe_pdf() y validar_resultado_filtro().
# Rol arquitectónico: Respeta la dirección obligatoria MVC (Controlador -> Modelo) sin incluir SQL en este archivo (RN19).
# Diccionario:        Enlace hacia la clase Modelo que consulta la base de datos SQLite para este panel.
# ───────────────────────────────────────────────────────────
from logic.consulta_compras_admin import ConsultaComprasAdmin


# ───────────────────────────────────────────────────────────
# Elemento:           consulta_compras_admin_bp = Blueprint('consulta_compras_admin', __name__)
# Comentario técnico: Blueprint(...) agrupa las rutas de este módulo bajo el nombre interno 'consulta_compras_admin' para registrarlas luego en app.py.
# Función técnica:    Cuando Flask registra este Blueprint, activa las rutas /admin/consultar-compras y /admin/consultar-compras/pdf.
# Rol arquitectónico: Mantiene el mismo patrón modular de catalogo_bp, compra_bp y mis_compras_bp dentro de controllers/.
# Diccionario:        Contenedor modular de Flask que agrupa rutas relacionadas en un archivo independiente.
# ───────────────────────────────────────────────────────────
consulta_compras_admin_bp = Blueprint('consulta_compras_admin', __name__)


# ───────────────────────────────────────────────────────────
# Elemento:           Constantes MSJ_FA_01 a MSJ_FA_08
# Comentario técnico: Cadenas de texto inmutables en mayúsculas con los mensajes literales oficiales de la Matriz de Requisitos (trato formal en «usted»).
# Función técnica:    Centraliza todos los textos de error y rechazo para emitirlos exactamente con flash(mensaje, 'excepcion').
# Rol arquitectónico: Garantiza trazabilidad literal con la Matriz de Requisitos y evita errores de redacción (RN18, RNF18).
# Diccionario:        Catálogo de mensajes oficiales que el sistema muestra al usuario cuando ocurre una restricción o fallo.
# ───────────────────────────────────────────────────────────
MSJ_FA_01 = 'Acceso denegado. Esta sección es exclusiva para usuarios con rol ADMINISTRADOR.'
MSJ_FA_02 = 'Su sesión ha expirado. Inicie sesión nuevamente para continuar.'
MSJ_FA_03 = 'No fue posible consultar las transacciones. Intente nuevamente o comuníquese con soporte'
MSJ_FA_05 = 'No fue posible realizar la búsqueda. Intente nuevamente'
MSJ_FA_07 = 'No fue posible generar el informe PDF. Intente nuevamente'
MSJ_FA_08 = 'No fue posible generar el informe PDF. Intente nuevamente'


# ───────────────────────────────────────────────────────────
# Elemento:           def _aplicar_no_cache(respuesta)
# Comentario técnico: Función auxiliar interna (prefijo _) que añade tres cabeceras HTTP (Cache-Control, Pragma y Expires) al objeto respuesta de Flask.
# Función técnica:    Cuando el navegador recibe estas cabeceras, queda prohibido guardar una copia local de la vista o del PDF en caché.
# Rol arquitectónico: Cumple RN04 y RNF04 evitando que pulsar «Atrás» tras cerrar sesión muestre datos confidenciales.
# Diccionario:        Instrucción HTTP que impide al navegador almacenar páginas confidenciales en memoria local.
# ───────────────────────────────────────────────────────────
def _aplicar_no_cache(respuesta):
    """Aplica cabeceras HTTP de no caché en cada respuesta del módulo (RN04, RNF04)."""
    respuesta.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    respuesta.headers['Pragma'] = 'no-cache'
    respuesta.headers['Expires'] = '0'
    return respuesta


# ───────────────────────────────────────────────────────────
# Elemento:           def _validar_sesion_y_rol_admin(es_accion_posterior=False)
# Comentario técnico: Función auxiliar que verifica en el servidor la sesión activa y el rol ADMINISTRADOR antes de ejecutar cualquier consulta o generar PDF.
# Función técnica:    Emite MSJ_FA_02 si la sesión expiró antes de filtrar/limpiar/exportar PDF (Alt 2.3), emite MSJ_FA_01 si el rol es distinto de ADMINISTRADOR (Alt 2.2) y delega la redirección oficial a requiere_rol('ADMINISTRADOR').
# Rol arquitectónico: Centraliza RN02, RN03 y RN04 en una sola verificación repetible en cada solicitud HTTP del módulo.
# Diccionario:        Barrera de seguridad que autoriza el paso únicamente a administradores con sesión vigente.
# ───────────────────────────────────────────────────────────
def _validar_sesion_y_rol_admin(es_accion_posterior=False):
    """Valida sesión activa y rol ADMINISTRADOR mediante requiere_rol('ADMINISTRADOR') (RN02–RN04)."""
    if not session.get('cliente_id'):
        if es_accion_posterior:
            flash(MSJ_FA_02, 'excepcion')
    elif session.get('rol') != 'ADMINISTRADOR':
        flash(MSJ_FA_01, 'excepcion')

    redireccion = requiere_rol('ADMINISTRADOR')
    if redireccion is not None:
        return _aplicar_no_cache(redireccion)
    return None


# ───────────────────────────────────────────────────────────
# Elemento:           def _escapar_texto_pdf(texto, max_chars=None)
# Comentario técnico: Función auxiliar que recorta textos largos al ancho de columna, convierte a codificación WinAnsi (cp1252) y escapa paréntesis y barras invertidas del formato PDF.
# Función técnica:    Cuando Python arma los comandos de texto PDF, garantiza que tildes, eñes y símbolos especiales se impriman correctamente sin romper la sintaxis del documento.
# Rol arquitectónico: Soporta la generación nativa de PDF en memoria sin librerías externas no aprobadas por el instructor (RN15, AGENTS.md).
# Diccionario:        Limpiador de texto que prepara cadenas en español para incrustarlas de forma segura en un archivo PDF.
# ───────────────────────────────────────────────────────────
def _escapar_texto_pdf(texto, max_chars=None):
    """Prepara una cadena en español para comandos de texto PDF 1.4 con codificación WinAnsi."""
    cadena = str(texto if texto is not None else '')
    if max_chars is not None and len(cadena) > max_chars:
        cadena = cadena[: max_chars - 3].rstrip() + '...'
    cadena = cadena.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)')
    return cadena.encode('cp1252', errors='replace')


# ───────────────────────────────────────────────────────────
# Elemento:           def _construir_pdf_en_memoria(indicadores, transacciones)
# Comentario técnico: Construye un archivo PDF 1.4 válido en orientación horizontal (792x612 pt) dentro de io.BytesIO(), con título, fecha/hora, 6 indicadores, tabla de 7 columnas paginada y encabezados repetibles.
# Función técnica:    Cuando Python ejecuta esta función, ensambla los objetos PDF (Catálogo, Páginas, Fuentes Helvetica/Bold con WinAnsiEncoding y flujos de dibujo) exclusivamente en RAM sin escribir en disco.
# Rol arquitectónico: Cumple RN15, RN16, RNF15 y RNF16 respetando la restricción de AGENTS.md de no instalar librerías externas sin aprobación escrita.
# Diccionario:        Generador nativo en memoria que arma el «Informe general de transacciones» en formato PDF listo para descargar.
# ───────────────────────────────────────────────────────────
def _construir_pdf_en_memoria(indicadores, transacciones):
    """Construye el «Informe general de transacciones» en memoria con encabezados repetibles (RN15, RN16)."""
    ancho_pagina = 792
    alto_pagina = 612
    margen_izq = 36
    margen_der = 36
    ancho_util = ancho_pagina - margen_izq - margen_der  # 720 pt

    # Anchos de las 7 columnas oficiales (suma exacta = 720 pt)
    anchos_col = [96, 146, 108, 134, 68, 84, 84]
    max_chars_col = [18, 29, 21, 26, 13, 17, 17]
    encabezados_col = [
        'Código trans.',
        'Nombre de la plantilla',
        'Nombre del comprador',
        'Correo electrónico',
        'Precio',
        'Fecha y hora',
        'Resultado',
    ]

    fecha_gen = datetime.now().strftime('%d/%m/%Y %H:%M')

    def _rect(x, y, w, h, fill_rgb=None, stroke_rgb=None, line_w=0.5):
        partes = [b'q\n']
        if stroke_rgb is not None:
            partes.append(f'{line_w} w {stroke_rgb[0]:.3f} {stroke_rgb[1]:.3f} {stroke_rgb[2]:.3f} RG\n'.encode('ascii'))
        if fill_rgb is not None:
            partes.append(f'{fill_rgb[0]:.3f} {fill_rgb[1]:.3f} {fill_rgb[2]:.3f} rg\n'.encode('ascii'))
        op = b'B' if (fill_rgb is not None and stroke_rgb is not None) else (b'f' if fill_rgb is not None else b'S')
        partes.append(f'{x:.2f} {y:.2f} {w:.2f} {h:.2f} re {op.decode()}\nQ\n'.encode('ascii'))
        return b''.join(partes)

    def _texto(x, y, contenido, fuente='F1', tam=8.5, rgb=(0.2, 0.2, 0.2), max_chars=None):
        txt = _escapar_texto_pdf(contenido, max_chars=max_chars)
        return (
            b'BT\n'
            + f'/{fuente} {tam:.1f} Tf\n'.encode('ascii')
            + f'{rgb[0]:.3f} {rgb[1]:.3f} {rgb[2]:.3f} rg\n'.encode('ascii')
            + f'1 0 0 1 {x:.2f} {y:.2f} Tm\n'.encode('ascii')
            + b'(' + txt + b') Tj\nET\n'
        )

    azul_inst = (0.122, 0.306, 0.475)      # #1F4E79
    gris_borde = (0.800, 0.800, 0.800)     # #CCCCCC
    gris_fila = (0.980, 0.980, 0.980)      # #FAFAFA
    gris_texto = (0.400, 0.400, 0.400)     # #666666
    texto_oscuro = (0.200, 0.200, 0.200)   # #333333
    blanco = (1.0, 1.0, 1.0)

    def _dibujar_encabezado_pagina(comandos, es_primera):
        # Franja institucional superior
        comandos.append(_rect(margen_izq, alto_pagina - 66, ancho_util, 34, fill_rgb=azul_inst))
        comandos.append(_texto(margen_izq + 12, alto_pagina - 48, 'Legalis — Informe general de transacciones', fuente='F2', tam=13, rgb=blanco))
        comandos.append(_texto(margen_izq + 12, alto_pagina - 60, f'Fecha y hora de generación: {fecha_gen}   |   Alcance: conjunto completo sin filtros', fuente='F1', tam=8, rgb=(0.90, 0.94, 0.98)))

        y_actual = alto_pagina - 84
        if es_primera:
            # Resumen de los 6 indicadores globales
            titulos_kpi = [
                'Total transacciones',
                'Compras ÉXITO',
                'No aprobadas',
                'Excepción sistema',
                'Valor acumulado ÉXITO',
                'Plantillas ACTIVO',
            ]
            valores_kpi = [
                str(indicadores['total_transacciones']),
                str(indicadores['total_exito']),
                str(indicadores['total_no_aprobado']),
                str(indicadores['total_excepcion']),
                indicadores['valor_acumulado_formateado'],
                str(indicadores['plantillas_activas']),
            ]
            ancho_kpi = ancho_util / 6.0
            for idx in range(6):
                xk = margen_izq + idx * ancho_kpi
                comandos.append(_rect(xk, y_actual - 18, ancho_kpi, 18, fill_rgb=azul_inst, stroke_rgb=gris_borde))
                comandos.append(_texto(xk + 6, y_actual - 12, titulos_kpi[idx], fuente='F2', tam=7.5, rgb=blanco, max_chars=22))
                comandos.append(_rect(xk, y_actual - 40, ancho_kpi, 22, fill_rgb=gris_fila, stroke_rgb=gris_borde))
                comandos.append(_texto(xk + 6, y_actual - 33, valores_kpi[idx], fuente='F2', tam=9.5, rgb=azul_inst, max_chars=20))
            y_actual -= 56
        return y_actual

    def _dibujar_encabezado_tabla(comandos, y_top):
        alto_hdr = 20
        x_cursor = margen_izq
        for idx, titulo_col in enumerate(encabezados_col):
            w_col = anchos_col[idx]
            comandos.append(_rect(x_cursor, y_top - alto_hdr, w_col, alto_hdr, fill_rgb=azul_inst, stroke_rgb=gris_borde))
            comandos.append(_texto(x_cursor + 4, y_top - 13, titulo_col, fuente='F2', tam=8, rgb=blanco, max_chars=max_chars_col[idx]))
            x_cursor += w_col
        return y_top - alto_hdr

    # Construcción de páginas con salto automático y encabezados repetibles
    streams_paginas = []
    if not transacciones:
        comandos = []
        y_pos = _dibujar_encabezado_pagina(comandos, es_primera=True)
        comandos.append(_rect(margen_izq, y_pos - 34, ancho_util, 30, fill_rgb=gris_fila, stroke_rgb=gris_borde))
        comandos.append(_texto(margen_izq + 12, y_pos - 23, 'No hay transacciones registradas para mostrar.', fuente='F1', tam=9.5, rgb=texto_oscuro))
        streams_paginas.append(comandos)
    else:
        alto_fila = 18
        y_limite_inferior = 48
        indice_fila = 0
        num_pagina = 0
        while indice_fila < len(transacciones):
            num_pagina += 1
            comandos = []
            y_pos = _dibujar_encabezado_pagina(comandos, es_primera=(num_pagina == 1))
            y_pos = _dibujar_encabezado_tabla(comandos, y_pos)

            fila_en_pagina = 0
            while indice_fila < len(transacciones) and (y_pos - alto_fila) >= y_limite_inferior:
                t = transacciones[indice_fila]
                fondo = blanco if (fila_en_pagina % 2 == 0) else gris_fila
                valores = [
                    t['codigo_transaccion'],
                    t['nombre_plantilla'],
                    t['nombre_comprador'],
                    t['correo_comprador'],
                    t['precio_pagado'],
                    t['fecha_hora'],
                    t['resultado'],
                ]
                x_cursor = margen_izq
                for c_idx, val in enumerate(valores):
                    w_col = anchos_col[c_idx]
                    comandos.append(_rect(x_cursor, y_pos - alto_fila, w_col, alto_fila, fill_rgb=fondo, stroke_rgb=gris_borde, line_w=0.4))
                    comandos.append(_texto(x_cursor + 4, y_pos - 12, val, fuente='F1', tam=7.5, rgb=texto_oscuro, max_chars=max_chars_col[c_idx]))
                    x_cursor += w_col
                y_pos -= alto_fila
                indice_fila += 1
                fila_en_pagina += 1

            streams_paginas.append(comandos)

    # Pie de página con numeración «Página X de Y» en todas las páginas
    total_paginas = len(streams_paginas)
    contenidos_finales = []
    for idx_pag, comandos in enumerate(streams_paginas, start=1):
        comandos.append(_texto(margen_izq, 22, 'PMV Plataforma Legalis — Informe general de transacciones (sin filtros)', fuente='F1', tam=8, rgb=gris_texto))
        comandos.append(_texto(ancho_pagina - margen_der - 78, 22, f'Página {idx_pag} de {total_paginas}', fuente='F1', tam=8, rgb=gris_texto))
        contenidos_finales.append(b''.join(comandos))

    # Ensamblaje de objetos PDF 1.4 en memoria (io.BytesIO)
    # 1: Catalog, 2: Pages, 3: Helvetica (WinAnsi), 4: Helvetica-Bold (WinAnsi)
    # Por cada página i: obj_page = 5 + 2*i, obj_stream = 6 + 2*i
    objetos = {}
    kids_refs = []
    for idx_pag, flujo in enumerate(contenidos_finales):
        id_pag = 5 + 2 * idx_pag
        id_stream = 6 + 2 * idx_pag
        kids_refs.append(f'{id_pag} 0 R')
        objetos[id_pag] = (
            f'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {ancho_pagina} {alto_pagina}] '
            f'/Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents {id_stream} 0 R >>'
        ).encode('ascii')
        objetos[id_stream] = (
            f'<< /Length {len(flujo)} >>\nstream\n'.encode('ascii') + flujo + b'\nendstream'
        )

    objetos[1] = b'<< /Type /Catalog /Pages 2 0 R >>'
    objetos[2] = f'<< /Type /Pages /Kids [ {" ".join(kids_refs)} ] /Count {total_paginas} >>'.encode('ascii')
    objetos[3] = b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>'
    objetos[4] = b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>'

    # ───────────────────────────────────────────────────────────
    # Elemento:           buffer = io.BytesIO()
    # Comentario técnico: io.BytesIO() crea un flujo de bytes en memoria RAM dentro de la biblioteca estándar de Python.
    # Función técnica:    Cuando Python escribe los objetos PDF y la tabla xref en buffer, prepara el archivo descargable completo sin tocar el disco duro.
    # Rol arquitectónico: Cumple RN16 y RNF16 eliminando cualquier riesgo de archivos temporales huérfanos en el servidor.
    # Diccionario:        Contenedor temporal en memoria RAM usado para armar y entregar un archivo descargable.
    # ───────────────────────────────────────────────────────────
    buffer = io.BytesIO()
    buffer.write(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n')

    total_objetos = 4 + 2 * total_paginas
    offsets = [0] * (total_objetos + 1)
    for obj_id in range(1, total_objetos + 1):
        offsets[obj_id] = buffer.tell()
        buffer.write(f'{obj_id} 0 obj\n'.encode('ascii'))
        buffer.write(objetos[obj_id])
        buffer.write(b'\nendobj\n')

    inicio_xref = buffer.tell()
    buffer.write(f'xref\n0 {total_objetos + 1}\n'.encode('ascii'))
    buffer.write(b'0000000000 65535 f \n')
    for obj_id in range(1, total_objetos + 1):
        buffer.write(f'{offsets[obj_id]:010d} 00000 n \n'.encode('ascii'))

    buffer.write(
        f'trailer\n<< /Size {total_objetos + 1} /Root 1 0 R >>\nstartxref\n{inicio_xref}\n%%EOF'.encode('ascii')
    )
    buffer.seek(0)
    return buffer


# ───────────────────────────────────────────────────────────
# Elemento:           @consulta_compras_admin_bp.route('/admin/consultar-compras', methods=['GET']) y def consultar_compras()
# Comentario técnico: Decorador que vincula la URL GET /admin/consultar-compras con la función del Controlador para carga inicial, filtrado y limpieza de filtros.
# Función técnica:    Cuando Flask recibe una petición GET, valida sesión/rol ADMINISTRADOR, lee ?q= y ?resultado=, delega en ConsultaComprasAdmin.obtener_datos_panel() y devuelve la vista con no caché.
# Rol arquitectónico: Controlador de las Actividades 1, 2 y 3 del Caso de Uso «Consultar compras» (Pasos 1–14, Alt 2.1–2.3, 3.1, 5.1–5.3, 10.1, 11.1).
# Diccionario:        Ruta principal del panel administrativo que muestra los 6 indicadores globales y el listado de transacciones.
# ───────────────────────────────────────────────────────────
@consulta_compras_admin_bp.route('/admin/consultar-compras', methods=['GET'])
def consultar_compras():
    """Carga inicial, filtrado combinado y limpieza de filtros del panel administrativo (Pasos 1–14)."""
    es_accion_filtro = any(k in request.args for k in ('q', 'resultado', 'limpiar'))
    redireccion = _validar_sesion_y_rol_admin(es_accion_posterior=es_accion_filtro)
    if redireccion is not None:
        return redireccion

    texto_recibido = request.args.get('q', '')
    resultado_recibido = request.args.get('resultado', 'Todos')
    hay_filtros = bool(ConsultaComprasAdmin.normalizar_texto_busqueda(texto_recibido)) or (
        resultado_recibido != 'Todos'
    )

    resultado_valido = ConsultaComprasAdmin.validar_resultado_filtro(resultado_recibido)
    resultado_mostrar = resultado_valido if resultado_valido else 'Todos'

    ok, datos = ConsultaComprasAdmin.obtener_datos_panel(
        texto_busqueda=texto_recibido,
        resultado=resultado_valido,
    )

    if not ok:
        mensaje = MSJ_FA_05 if hay_filtros else MSJ_FA_03
        flash(mensaje, 'excepcion')
        respuesta = make_response(render_template(
            'consultar_compras.html',
            error_carga=not hay_filtros,
            error_busqueda=hay_filtros,
            indicadores=None,
            transacciones=[],
            filtro_texto=texto_recibido,
            filtro_resultado=resultado_mostrar,
            hay_filtros=hay_filtros,
        ))
        return _aplicar_no_cache(respuesta)

    respuesta = make_response(render_template(
        'consultar_compras.html',
        error_carga=False,
        error_busqueda=False,
        indicadores=datos['indicadores'],
        transacciones=datos['transacciones'],
        filtro_texto=texto_recibido,
        filtro_resultado=resultado_mostrar,
        hay_filtros=hay_filtros,
    ))
    return _aplicar_no_cache(respuesta)


# ───────────────────────────────────────────────────────────
# Elemento:           @consulta_compras_admin_bp.route('/admin/consultar-compras/pdf', methods=['GET']) y def generar_informe_pdf()
# Comentario técnico: Ruta GET dedicada exclusivamente a construir y entregar el «Informe general de transacciones» en PDF como archivo adjunto descargable.
# Función técnica:    Cuando el Administrador pulsa «Generar informe PDF», revalida sesión/rol (Alt 2.3), consulta el conjunto completo sin filtros en el Modelo, arma el PDF en memoria y lo envía con send_file().
# Rol arquitectónico: Controlador de la Actividad 4 (Pasos 15–19, Alt 16.1, 17.1, 17.2, RN14–RN16) sin alterar la base de datos ni dejar archivos huérfanos.
# Diccionario:        Ruta de exportación que genera en memoria el informe PDF general completo y lo descarga al navegador.
# ───────────────────────────────────────────────────────────
@consulta_compras_admin_bp.route('/admin/consultar-compras/pdf', methods=['GET'])
def generar_informe_pdf():
    """Genera y entrega el informe PDF general completo ignorando filtros activos (Pasos 15–19)."""
    redireccion = _validar_sesion_y_rol_admin(es_accion_posterior=True)
    if redireccion is not None:
        return redireccion

    ok, datos = ConsultaComprasAdmin.obtener_datos_informe_pdf()
    if not ok:
        flash(MSJ_FA_07, 'excepcion')
        return _aplicar_no_cache(make_response(render_template(
            'consultar_compras.html',
            error_carga=True,
            error_busqueda=False,
            indicadores=None,
            transacciones=[],
            filtro_texto='',
            filtro_resultado='Todos',
            hay_filtros=False,
        )))

    try:
        buffer_pdf = _construir_pdf_en_memoria(datos['indicadores'], datos['transacciones'])
        respuesta = send_file(
            buffer_pdf,
            mimetype='application/pdf',
            as_attachment=True,
            download_name='informe_general_transacciones_legalis.pdf',
        )
        return _aplicar_no_cache(respuesta)
    except Exception:
        flash(MSJ_FA_08, 'excepcion')
        return _aplicar_no_cache(make_response(render_template(
            'consultar_compras.html',
            error_carga=False,
            error_busqueda=False,
            indicadores=datos['indicadores'],
            transacciones=datos['transacciones'],
            filtro_texto='',
            filtro_resultado='Todos',
            hay_filtros=False,
        )))
# <<< FIN INCREMENTO CONSULTAR COMPRAS

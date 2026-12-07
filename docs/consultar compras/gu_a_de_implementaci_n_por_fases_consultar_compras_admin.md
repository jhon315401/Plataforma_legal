# Guía de Implementación por Fases — Incremento: Consultar compras (Panel Administrador)

**Proyecto:** PMV — Plataforma Legalis (SENA — ADSO)  
**Caso de Uso:** Consultar compras (Módulo exclusivo para `ADMINISTRADOR` — Solo lectura y exportación PDF)  
**Artefactos de referencia verificados:** `Matriz_Requisitos_Consultar_Compras.docx` (`RN01`–`RN19`), `Caso_Uso_Consultar_Compras.docx`, `Diagrama_Actividades_Consultar_Compras.drawio.xml`, `Diagrama_Secuencia_Consultar_Compras.drawio.xml`, `Modelo_Conceptual_Consultar_Compras.drawio.xml`, `Diagrama_Logico_Consultar_Compras.drawio.xml`, `Diagrama_Clases_Consultar_Compras.drawio.xml`, `paleta_colores_y_estilos.md` y `mockup_consultar_compras_admin.html`.

---

## 1. Reglas Inviolables para Antigravity (Cero Alucinaciones)

1. **Cero cambios en la base de datos (`RN17`, `RN19`):**
   * **No modificar `database/schema.sql`** ni crear tablas o columnas nuevas.
   * Reutilizar en modo **estrictamente de solo lectura** (`SELECT` parametrizado con `?`) las tablas existentes `compras` (10 columnas), `usuarios` y `plantillas`, manteniendo `PRAGMA foreign_keys = ON` mediante `database/conexion.py`.
2. **Separación MVC estricta (Modelo → Controlador → Vista):**
   * **Modelo (`logic/consulta_compras_admin.py`):** clase `ConsultaComprasAdmin` sin atributos de instancia. Nunca importa Flask, `session`, `flash` ni genera HTML. Retorna tuplas `(True, datos)` o `(False, 'ERROR_BD')`.
   * **Controlador (`controllers/consulta_compras_admin.py`):** Blueprint protegido con `@requiere_rol('ADMINISTRADOR')` en **cada solicitud HTTP** (carga inicial, filtrar, limpiar filtros y generar PDF), envía cabeceras de no caché (`Cache-Control: no-store, no-cache, must-revalidate, max-age=0`), emite `flash(mensaje, categoria)` en ese orden exacto y genera el PDF **en memoria** (`io.BytesIO`) sin dejar archivos temporales huérfanos.
   * **Vista (`templates/consultar_compras.html` + `static/css/consultar_compras.css`):** hereda `base.html`, aplica la paleta oficial (`#1F4E79`, `#163A5C`, `#0066CC`, `#F5F5F7`, `#FAFAFA`) y el breakpoint único `@media (max-width: 768px)`.
3. **Confidencialidad y alcance (`RN17`, `RN18`):**
   * **Nunca** consultar ni exponer `usuarios.contrasena_hash`, `plantillas.archivo_word` ni rutas internas del servidor.
   * **No** incluir botones de crear, editar, eliminar ni descarga de archivos Word (`.docx`).
   * **Inmutabilidad histórica (`RN08`):** si un registro antiguo de `compras` tiene `NULL` en `codigo_transaccion`, `nombre_plantilla`, `precio_pagado` o `fecha_hora`, mostrar `'No registrado'` sin sustituirlo por datos vigentes de `plantillas`.
4. **Trazabilidad de inicio y fin del incremento (Marcas obligatorias):**
   * En **archivos nuevos** (`logic/consulta_compras_admin.py`, `controllers/consulta_compras_admin.py`, `templates/consultar_compras.html`, `static/css/consultar_compras.css`), delimitar el archivo completo con:
     * Python: `# >>> INICIO INCREMENTO CONSULTAR COMPRAS` ... `# <<< FIN INCREMENTO CONSULTAR COMPRAS`
     * HTML / Jinja2: `<!-- >>> INICIO INCREMENTO CONSULTAR COMPRAS -->` ... `<!-- <<< FIN INCREMENTO CONSULTAR COMPRAS -->`
     * CSS: `/* >>> INICIO INCREMENTO CONSULTAR COMPRAS */` ... `/* <<< FIN INCREMENTO CONSULTAR COMPRAS */`
   * En **archivos existentes** (`templates/base.html`, `app.py`), encapsular únicamente el bloque agregado con:
     * `# >>> INICIO ADENDO INCREMENTO CONSULTAR COMPRAS` ... `# <<< FIN ADENDO INCREMENTO CONSULTAR COMPRAS` (o su equivalente en comentarios HTML/Jinja2).

---

## 2. Mapa de Archivos Afectados (Dónde Empieza y Dónde Termina el Incremento)

| Fase | Archivo | Tipo | Responsabilidad exacta |
| :--- | :--- | :---: | :--- |
| **Fase 0** | `requirements.txt`, `app.py`, `auxiliares_controlador.py`, `database/conexion.py`, `templates/base.html` | Solo lectura | Diagnóstico previo (verificar librería PDF instalada, firma de `requiere_rol('ADMINISTRADOR')` y nombres de endpoints). |
| **Fase 1** | `logic/consulta_compras_admin.py` | **Nuevo** | **Inicio de la lógica del incremento.** Clase `ConsultaComprasAdmin`: normalización de filtros, formateo y consultas SQL parametrizadas de solo lectura. |
| **Fase 2** | `controllers/consulta_compras_admin.py` | **Nuevo** | Blueprint `consulta_compras_admin_bp`: rutas `/admin/consultar-compras` y `/admin/consultar-compras/pdf`, control de rol, no caché y construcción del PDF en memoria. |
| **Fase 3** | `templates/consultar_compras.html` | **Nuevo** | Plantilla Jinja2 heredada de `base.html`: 6 indicadores globales, barra de filtros, tabla de 7 columnas (`.tabla-responsive`) y botón «Generar informe PDF». |
| **Fase 3** | `static/css/consultar_compras.css` | **Nuevo** | Estilos específicos del panel administrativo siguiendo `paleta_colores_y_estilos.md` y el mockup verificado. |
| **Fase 4** | `templates/base.html` | **Adendo** | Enlace «Consultar compras» dentro del menú desplegable de cuenta, renderizado **únicamente** si `session.get('rol') == 'ADMINISTRADOR'`. |
| **Fase 4** | `app.py` | **Adendo** | **Fin de la integración del incremento.** Registro del Blueprint `consulta_compras_admin_bp`. |

---

## 3. Catálogo de Mensajes Literales Oficiales (Trato formal en «usted»)

| Código | Paso | Categoría Flash / UI | Mensaje literal exacto |
| :--- | :---: | :---: | :--- |
| `MSJ-FA-01` | `2.2` | `'excepcion'` | `Acceso denegado. Esta sección es exclusiva para usuarios con rol ADMINISTRADOR.` |
| `MSJ-FA-02` | `2.3` | `'excepcion'` | `Su sesión ha expirado. Inicie sesión nuevamente para continuar.` |
| `MSJ-FA-03` | `3.1` | `'excepcion'` | `No fue posible consultar las transacciones. Intente nuevamente o comuníquese con soporte` |
| `MSJ-FA-04` | `5.1` | Estado vacío UI | `No hay transacciones registradas para consultar` |
| `MSJ-FA-05` | `10.1` | `'excepcion'` | `No fue posible realizar la búsqueda. Intente nuevamente` |
| `MSJ-FA-06` | `11.1` | Estado vacío UI | `No se encontraron transacciones que coincidan con los criterios de búsqueda` |
| `MSJ-FA-07` | `16.1` | `'excepcion'` | `No fue posible generar el informe PDF. Intente nuevamente` |
| `MSJ-FA-08` | `17.1` | `'excepcion'` | `No fue posible generar el informe PDF. Intente nuevamente` |

---

## 4. Formato Obligatorio de Documentación en 5 Partes

Cada bloque clave de las fases siguientes sigue el estándar del proyecto:

| Campo | Qué responde |
| :--- | :--- |
| **Elemento** | ¿Cuál es la línea de código que se va a explicar? |
| **Comentario técnico** | ¿Qué significa cada palabra de esa línea? |
| **Función técnica** | ¿Qué hace la línea cuando el motor (Python, SQLite, Flask o el navegador) la ejecuta? |
| **Rol arquitectónico** | ¿Para qué sirve dentro del diseño completo del sistema MVC? |
| **Diccionario** | ¿Cómo se definiría en una frase corta, como en un diccionario? |

---

## 5. Implementación por Fases (Instrucciones para Antigravity)

### Fase 0 — Diagnóstico del Repositorio (Sin modificar archivos)

1. Verificar en `auxiliares_controlador.py` el comportamiento de `@requiere_rol('ADMINISTRADOR')` para confirmar que:
   * Si no hay sesión activa → redirige a `/ingreso` (`2.1`, `2.3`).
   * Si el rol no es `'ADMINISTRADOR'` → emite `flash` y redirige a `/` (`2.2`).
2. Verificar en `database/conexion.py` que `obtener_conexion()` activa `PRAGMA foreign_keys = ON` y retorna filas accesibles por nombre de columna (`sqlite3.Row`).
3. Verificar en `requirements.txt` si está instalada la librería `reportlab` (recomendada para tablas paginadas con `repeatRows=1` en `io.BytesIO`). Si no está instalada, agregar `reportlab` a `requirements.txt` antes de la Fase 2.

---

### Fase 1 — Capa Modelo (`logic/consulta_compras_admin.py`)

**Archivo:** `logic/consulta_compras_admin.py` *(nuevo)*  
**Objetivo:** Implementar `ConsultaComprasAdmin` con operaciones de solo lectura sobre `compras`, `usuarios` y `plantillas`, respetando `RN05`–`RN15` y `RN17`–`RN19`.

```python
# >>> INICIO INCREMENTO CONSULTAR COMPRAS
import sqlite3
from datetime import datetime
from database.conexion import obtener_conexion


class ConsultaComprasAdmin:
    """Capa Modelo de solo lectura para el panel administrativo «Consultar compras»."""

    RESULTADOS_PERMITIDOS = (
        'ÉXITO',
        'NO APROBADO',
        'EXCEPCIÓN DEL SISTEMA',
    )
    TEXTO_NO_REGISTRADO = 'No registrado'

    @classmethod
    def normalizar_texto_busqueda(cls, texto):
        """Elimina espacios al inicio y al final del texto de búsqueda (RN11)."""
        if not isinstance(texto, str):
            return ''
        return texto.strip()

    @classmethod
    def validar_resultado_filtro(cls, resultado):
        """Valida el resultado contra las 3 opciones oficiales; valores fuera de lista retornan None (Todos)."""
        if isinstance(resultado, str) and resultado in cls.RESULTADOS_PERMITIDOS:
            return resultado
        return None

    @classmethod
    def formatear_precio(cls, precio):
        """Formatea enteros a '$ XX.XXX' o retorna 'No registrado' si es NULL (RN06, RN07, RN08)."""
        if precio is None:
            return cls.TEXTO_NO_REGISTRADO
        try:
            entero = int(precio)
            return f"$ {entero:,}".replace(',', '.')
        except (ValueError, TypeError):
            return cls.TEXTO_NO_REGISTRADO

    @classmethod
    def formatear_fecha_hora(cls, fecha_hora):
        """Convierte 'YYYY-MM-DD HH:MM[:SS]' a 'DD/MM/AAAA HH:MM' o retorna 'No registrado' (RN07, RN08)."""
        if not fecha_hora:
            return cls.TEXTO_NO_REGISTRADO
        texto = str(fecha_hora).strip()
        for fmt in ('%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M', '%d/%m/%Y %H:%M'):
            try:
                return datetime.strptime(texto, fmt).strftime('%d/%m/%Y %H:%M')
            except ValueError:
                continue
        return texto

    @classmethod
    def formatear_campo_historico(cls, valor):
        """Retorna 'No registrado' si el dato histórico almacenado es NULL o vacío (RN08)."""
        if valor is None or str(valor).strip() == '':
            return cls.TEXTO_NO_REGISTRADO
        return str(valor)

    @classmethod
    def obtener_indicadores_generales(cls):
        """Calcula los 6 indicadores globales sobre el conjunto total de compras y plantillas activas (RN05, RN06)."""
        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                SELECT
                    COUNT(*) AS total_transacciones,
                    SUM(CASE WHEN resultado = 'ÉXITO' THEN 1 ELSE 0 END) AS total_exito,
                    SUM(CASE WHEN resultado = 'NO APROBADO' THEN 1 ELSE 0 END) AS total_no_aprobado,
                    SUM(CASE WHEN resultado = 'EXCEPCIÓN DEL SISTEMA' THEN 1 ELSE 0 END) AS total_excepcion,
                    COALESCE(SUM(CASE WHEN resultado = 'ÉXITO' THEN precio_pagado ELSE 0 END), 0) AS valor_acumulado
                FROM compras
            """)
            fila_c = cursor.fetchone()

            cursor.execute("SELECT COUNT(*) AS total_activas FROM plantillas WHERE estado = 'ACTIVO'")
            fila_p = cursor.fetchone()

            indicadores = {
                'total_transacciones': fila_c['total_transacciones'] or 0,
                'total_exito': fila_c['total_exito'] or 0,
                'total_no_aprobado': fila_c['total_no_aprobado'] or 0,
                'total_excepcion': fila_c['total_excepcion'] or 0,
                'valor_acumulado': fila_c['valor_acumulado'] or 0,
                'valor_acumulado_formateado': cls.formatear_precio(fila_c['valor_acumulado'] or 0),
                'plantillas_activas': fila_p['total_activas'] or 0,
            }
            return (True, indicadores)
        except sqlite3.Error:
            return (False, 'ERROR_BD')
        finally:
            if conexion:
                conexion.close()

    @classmethod
    def listar_transacciones(cls, texto_busqueda='', resultado=None):
        """Consulta compras JOIN usuarios con filtros combinados (SQLite LIKE) y orden descendente (RN07–RN11)."""
        texto = cls.normalizar_texto_busqueda(texto_busqueda)
        resultado_valido = cls.validar_resultado_filtro(resultado)

        condiciones = []
        parametros = []

        if texto:
            patron = f"%{texto}%"
            condiciones.append("(u.nombre_completo LIKE ? OR c.nombre_plantilla LIKE ?)")
            parametros.extend([patron, patron])

        if resultado_valido:
            condiciones.append("c.resultado = ?")
            parametros.append(resultado_valido)

        clausula_where = f"WHERE {' AND '.join(condiciones)}" if condiciones else ""

        sql = f"""
            SELECT
                c.id,
                c.codigo_transaccion,
                c.nombre_plantilla,
                u.nombre_completo AS nombre_comprador,
                u.correo_electronico AS correo_comprador,
                c.precio_pagado,
                c.fecha_hora,
                c.resultado
            FROM compras c
            INNER JOIN usuarios u ON c.usuario_id = u.id
            {clausula_where}
            ORDER BY (c.fecha_hora IS NULL) ASC, c.fecha_hora DESC, c.id DESC
        """

        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute(sql, tuple(parametros))
            filas_crudas = cursor.fetchall()

            transacciones = []
            for fila in filas_crudas:
                transacciones.append({
                    'id': fila['id'],
                    'codigo_transaccion': cls.formatear_campo_historico(fila['codigo_transaccion']),
                    'nombre_plantilla': cls.formatear_campo_historico(fila['nombre_plantilla']),
                    'nombre_comprador': fila['nombre_comprador'],
                    'correo_comprador': fila['correo_comprador'],
                    'precio_pagado': cls.formatear_precio(fila['precio_pagado']),
                    'fecha_hora': cls.formatear_fecha_hora(fila['fecha_hora']),
                    'resultado': fila['resultado'],
                })
            return (True, transacciones)
        except sqlite3.Error:
            return (False, 'ERROR_BD')
        finally:
            if conexion:
                conexion.close()

    @classmethod
    def obtener_datos_panel(cls, texto_busqueda='', resultado=None):
        """Retorna los 6 indicadores globales y el listado (filtrado o completo) para la vista (RN05–RN12)."""
        ok_ind, indicadores = cls.obtener_indicadores_generales()
        if not ok_ind:
            return (False, 'ERROR_BD')

        ok_list, transacciones = cls.listar_transacciones(texto_busqueda, resultado)
        if not ok_list:
            return (False, 'ERROR_BD')

        return (True, {
            'indicadores': indicadores,
            'transacciones': transacciones,
        })

    @classmethod
    def obtener_datos_informe_pdf(cls):
        """Consulta el conjunto completo sin filtros para el informe PDF general (RN14, RN15)."""
        return cls.obtener_datos_panel(texto_busqueda='', resultado=None)
# <<< FIN INCREMENTO CONSULTAR COMPRAS
```

#### Documentación en 5 partes — Fase 1 (`logic/consulta_compras_admin.py`)

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `COALESCE(SUM(CASE WHEN resultado = 'ÉXITO' THEN precio_pagado ELSE 0 END), 0)` |
| **Comentario técnico** | `COALESCE(..., 0)`: devuelve `0` si el resultado es `NULL`; `SUM(...)`: suma los valores; `CASE WHEN ... THEN ... ELSE 0 END`: suma únicamente `precio_pagado` de filas con `resultado = 'ÉXITO'`. |
| **Función técnica** | Cuando SQLite ejecuta la consulta, acumula el valor de las compras exitosas ignorando registros fallidos y campos históricos `NULL`, devolviendo `0` si la tabla está vacía. |
| **Rol arquitectónico** | Cumple `RN06` y `RNF06` garantizando métricas exactas y consistentes entre el panel web y el informe PDF. |
| **Diccionario** | Expresión SQL que calcula el total vendido solo sobre compras exitosas sin fallar ante valores vacíos. |

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `ORDER BY (c.fecha_hora IS NULL) ASC, c.fecha_hora DESC, c.id DESC` |
| **Comentario técnico** | `ORDER BY`: ordena las filas; `(c.fecha_hora IS NULL) ASC`: evalúa `0` para registros con fecha y `1` para registros `NULL`; `c.fecha_hora DESC`: más recientes primero; `c.id DESC`: desempate auxiliar descendente. |
| **Función técnica** | SQLite coloca primero todas las transacciones fechadas de la más reciente a la más antigua y ubica al final los registros antiguos sin fecha ordenados por `id` descendente. |
| **Rol arquitectónico** | Implementa `RN09` y `RNF09` (pasos `5` y `5.3`) sin inventar fechas ficticias. |
| **Diccionario** | Regla de ordenamiento que prioriza las compras más recientes y deja al final los registros sin fecha. |

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `condiciones.append("(u.nombre_completo LIKE ? OR c.nombre_plantilla LIKE ?)")` |
| **Comentario técnico** | `condiciones.append`: agrega un filtro a la cláusula `WHERE`; `u.nombre_completo` / `c.nombre_plantilla`: columnas de comprador y plantilla histórica; `LIKE ?`: búsqueda parcial parametrizada. |
| **Función técnica** | SQLite busca coincidencias parciales de forma segura contra inyección SQL, aplicando su comportamiento estándar (insensible a mayúsculas en letras sin tilde y sensible en letras con tilde). |
| **Rol arquitectónico** | Materializa `RN11` y `RNF11` en coherencia con `RN20` de `CU-04` y `RN12` de `Mis compras`. |
| **Diccionario** | Filtro seguro que busca un texto dentro del nombre del comprador o del nombre histórico de la plantilla. |

---

### Fase 2 — Capa Controlador (`controllers/consulta_compras_admin.py`)

**Archivo:** `controllers/consulta_compras_admin.py` *(nuevo)*  
**Objetivo:** Exponer las rutas del panel y la descarga del PDF en memoria, aplicando `@requiere_rol('ADMINISTRADOR')` y cabeceras de no caché en cada solicitud HTTP (`RN02`–`RN04`, `RN14`–`RN16`).

```python
# >>> INICIO INCREMENTO CONSULTAR COMPRAS
import io
from datetime import datetime
from flask import Blueprint, flash, make_response, render_template, request, send_file
from reportlab.lib import colors
from reportlab.lib.pagesizes import landscape, letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
from auxiliares_controlador import requiere_rol
from logic.consulta_compras_admin import ConsultaComprasAdmin

consulta_compras_admin_bp = Blueprint('consulta_compras_admin', __name__)


def _aplicar_no_cache(respuesta):
    """Aplica cabeceras HTTP de no caché en cada respuesta del módulo (RN04, RNF04)."""
    respuesta.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    respuesta.headers['Pragma'] = 'no-cache'
    respuesta.headers['Expires'] = '0'
    return respuesta


def _construir_pdf_en_memoria(indicadores, transacciones):
    """Construye el «Informe general de transacciones» en memoria con encabezados repetibles (RN15, RN16)."""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=landscape(letter),
        leftMargin=36,
        rightMargin=36,
        topMargin=36,
        bottomMargin=42,
    )
    estilos = getSampleStyleSheet()
    elementos = []

    fecha_gen = datetime.now().strftime('%d/%m/%Y %H:%M')
    elementos.append(Paragraph("<b>Legalis — Informe general de transacciones</b>", estilos['Title']))
    elementos.append(Paragraph(f"Fecha y hora de generación: {fecha_gen}", estilos['Normal']))
    elementos.append(Spacer(1, 12))

    # Resumen de los 6 indicadores globales
    datos_kpi = [
        ['Total transacciones', 'Compras ÉXITO', 'No aprobadas', 'Excepción sistema', 'Valor acumulado ÉXITO', 'Plantillas ACTIVO'],
        [
            str(indicadores['total_transacciones']),
            str(indicadores['total_exito']),
            str(indicadores['total_no_aprobado']),
            str(indicadores['total_excepcion']),
            indicadores['valor_acumulado_formateado'],
            str(indicadores['plantillas_activas']),
        ],
    ]
    tabla_kpi = Table(datos_kpi, colWidths=[115, 100, 100, 115, 145, 115])
    tabla_kpi.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1F4E79')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CCCCCC')),
        ('BACKGROUND', (0, 1), (-1, 1), colors.HexColor('#F9F9F9')),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
    ]))
    elementos.append(tabla_kpi)
    elementos.append(Spacer(1, 14))

    if not transacciones:
        # Paso 17.2: Informe sin transacciones registradas
        elementos.append(Paragraph("No hay transacciones registradas para mostrar.", estilos['Normal']))
    else:
        encabezados = [
            'Código de transacción',
            'Nombre de la plantilla',
            'Nombre del comprador',
            'Correo electrónico',
            'Precio pagado',
            'Fecha y hora',
            'Resultado',
        ]
        filas_pdf = [encabezados]
        for t in transacciones:
            filas_pdf.append([
                t['codigo_transaccion'],
                t['nombre_plantilla'],
                t['nombre_comprador'],
                t['correo_comprador'],
                t['precio_pagado'],
                t['fecha_hora'],
                t['resultado'],
            ])

        tabla_det = Table(filas_pdf, repeatRows=1, colWidths=[95, 145, 105, 130, 75, 85, 85])
        tabla_det.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1F4E79')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#CCCCCC')),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#FAFAFA')]),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ]))
        elementos.append(tabla_det)

    def _pie_pagina(canvas, doc_obj):
        canvas.saveState()
        canvas.setFont('Helvetica', 8)
        canvas.setFillColor(colors.HexColor('#666666'))
        canvas.drawString(36, 20, "PMV Plataforma Legalis — Informe general de transacciones (sin filtros)")
        canvas.drawRightString(landscape(letter)[0] - 36, 20, f"Página {doc_obj.page}")
        canvas.restoreState()

    doc.build(elementos, onFirstPage=_pie_pagina, onLaterPages=_pie_pagina)
    buffer.seek(0)
    return buffer


@consulta_compras_admin_bp.route('/admin/consultar-compras', methods=['GET'])
@requiere_rol('ADMINISTRADOR')
def consultar_compras():
    """Carga inicial, filtrado combinado y limpieza de filtros del panel administrativo (Pasos 1–14)."""
    texto_recibido = request.args.get('q', '')
    resultado_recibido = request.args.get('resultado', 'Todos')
    hay_filtros = bool(texto_recibido.strip()) or (resultado_recibido != 'Todos')

    resultado_valido = ConsultaComprasAdmin.validar_resultado_filtro(resultado_recibido)
    resultado_mostrar = resultado_valido if resultado_valido else 'Todos'

    ok, datos = ConsultaComprasAdmin.obtener_datos_panel(
        texto_busqueda=texto_recibido,
        resultado=resultado_valido,
    )

    if not ok:
        mensaje = (
            'No fue posible realizar la búsqueda. Intente nuevamente'
            if hay_filtros
            else 'No fue posible consultar las transacciones. Intente nuevamente o comuníquese con soporte'
        )
        flash(mensaje, 'excepcion')
        respuesta = make_response(render_template(
            'consultar_compras.html',
            error_carga=not hay_filtros,
            error_busqueda=hay_filtros,
            indicadores=None,
            transacciones=[],
            filtro_texto=texto_recibido,
            filtro_resultado=resultado_mostrar,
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


@consulta_compras_admin_bp.route('/admin/consultar-compras/pdf', methods=['GET'])
@requiere_rol('ADMINISTRADOR')
def generar_informe_pdf():
    """Genera y entrega el informe PDF general completo ignorando filtros activos (Pasos 15–19)."""
    ok, datos = ConsultaComprasAdmin.obtener_datos_informe_pdf()
    if not ok:
        flash('No fue posible generar el informe PDF. Intente nuevamente', 'excepcion')
        return _aplicar_no_cache(make_response(render_template(
            'consultar_compras.html',
            error_carga=True,
            error_busqueda=False,
            indicadores=None,
            transacciones=[],
            filtro_texto='',
            filtro_resultado='Todos',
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
        flash('No fue posible generar el informe PDF. Intente nuevamente', 'excepcion')
        return _aplicar_no_cache(make_response(render_template(
            'consultar_compras.html',
            error_carga=False,
            error_busqueda=False,
            indicadores=datos['indicadores'],
            transacciones=datos['transacciones'],
            filtro_texto='',
            filtro_resultado='Todos',
        )))
# <<< FIN INCREMENTO CONSULTAR COMPRAS
```

#### Documentación en 5 partes — Fase 2 (`controllers/consulta_compras_admin.py`)

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `@requiere_rol('ADMINISTRADOR')` |
| **Comentario técnico** | `@`: decorador de Python; `requiere_rol`: función protectora de `auxiliares_controlador.py`; `'ADMINISTRADOR'`: único rol autorizado. |
| **Función técnica** | Intercepta cada petición HTTP al panel y al PDF antes de consultar la base de datos; redirige a `/ingreso` si no hay sesión o a `/` si el rol no es `ADMINISTRADOR`. |
| **Rol arquitectónico** | Cumple `RN02`, `RN03`, `RN04` y `RNF03` asegurando control de acceso centralizado en el servidor. |
| **Diccionario** | Barrera de seguridad que autoriza el paso únicamente a administradores autenticados. |

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `respuesta.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'` |
| **Comentario técnico** | `respuesta.headers`: cabeceras HTTP de salida; `no-store, no-cache, must-revalidate, max-age=0`: directivas que prohíben al navegador almacenar copias en caché. |
| **Función técnica** | Obliga al navegador a solicitar nuevamente la vista al servidor si el usuario pulsa «Atrás» tras cerrar sesión. |
| **Rol arquitectónico** | Cumple `RN04` y `RNF04` evitando exposición de transacciones tras el cierre de sesión. |
| **Diccionario** | Instrucción HTTP que impide guardar páginas confidenciales en la memoria del navegador. |

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `buffer = io.BytesIO()` |
| **Comentario técnico** | `io.BytesIO()`: flujo binario en memoria RAM de la biblioteca estándar de Python. |
| **Función técnica** | Permite construir el documento PDF completo en memoria y enviarlo con `send_file()` sin escribir archivos en el disco del servidor. |
| **Rol arquitectónico** | Cumple `RN16` y `RNF16` eliminando cualquier riesgo de archivos temporales huérfanos. |
| **Diccionario** | Contenedor temporal en memoria RAM usado para armar y entregar un archivo descargable sin tocar el disco. |

---

### Fase 3 — Capa Vista y Estilos (`templates/consultar_compras.html` y `static/css/consultar_compras.css`)

**Archivos afectados:**
* `templates/consultar_compras.html` *(nuevo — hereda `base.html`, estructura exacta del mockup verificado)*
* `static/css/consultar_compras.css` *(nuevo — paleta `#1F4E79`, `#163A5C`, `#0066CC`, `#F5F5F7`, `#FAFAFA`, `.tabla-responsive` con `min-width: 1020px`, `.col-resultado` con `min-width: 195px` y `white-space: nowrap`, y `@media (max-width: 768px)`)*

#### Estructura clave de `templates/consultar_compras.html`

```html
<!-- >>> INICIO INCREMENTO CONSULTAR COMPRAS -->
{% extends "base.html" %}
{% block titulo_pestana %}Consultar compras — Legalis{% endblock %}

{% block estilos_adicionales %}
<link rel="stylesheet" href="{{ url_for('static', filename='css/registro.css') }}">
<link rel="stylesheet" href="{{ url_for('static', filename='css/consultar_compras.css') }}">
{% endblock %}

{% block contenido %}
<section class="contenedor-admin">
    <div class="tarjeta-panel">
        <div class="cabecera-panel-admin">
            <div>
                <h1>Consultar compras</h1>
                <p>Panel administrativo de solo lectura — supervisión general de transacciones y exportación de informe PDF.</p>
            </div>
            {% if not error_carga %}
            <div class="bloque-pdf-accion">
                <a href="{{ url_for('consulta_compras_admin.generar_informe_pdf') }}" class="btn-primario">
                    Generar informe PDF
                </a>
                <span class="nota-pdf-global">El informe incluye todas las transacciones registradas, sin aplicar los filtros activos del panel.</span>
            </div>
            {% endif %}
        </div>

        {% with mensajes = get_flashed_messages(with_categories=true) %}
            {% for categoria, mensaje in mensajes %}
                <div class="{{ 'mensaje-exito' if categoria == 'exito' else 'mensaje-exception' }}">{{ mensaje }}</div>
            {% endfor %}
        {% endwith %}

        {% if not error_carga and indicadores %}
        <!-- 6 Indicadores generales (totales globales) -->
        <div class="grid-kpis">
            <div class="kpi-card"><span>Total de transacciones registradas</span><strong>{{ indicadores.total_transacciones }}</strong></div>
            <div class="kpi-card kpi-exito"><span>Compras exitosas (ÉXITO)</span><strong>{{ indicadores.total_exito }}</strong></div>
            <div class="kpi-card kpi-alerta"><span>Transacciones no aprobadas (NO APROBADO)</span><strong>{{ indicadores.total_no_aprobado }}</strong></div>
            <div class="kpi-card kpi-error"><span>Excepciones del sistema (EXCEPCIÓN DEL SISTEMA)</span><strong>{{ indicadores.total_excepcion }}</strong></div>
            <div class="kpi-card kpi-valor"><span>Valor acumulado de compras exitosas</span><strong>{{ indicadores.valor_acumulado_formateado }}</strong></div>
            <div class="kpi-card"><span>Plantillas en estado ACTIVO</span><strong>{{ indicadores.plantillas_activas }}</strong></div>
        </div>

        <!-- Filtros combinados (Pasos 6–14) -->
        <form class="barra-filtros" method="GET" action="{{ url_for('consulta_compras_admin.consultar_compras') }}">
            <div class="campo-filtro">
                <label for="filtro-texto">Buscar por comprador o plantilla</label>
                <input type="text" id="filtro-texto" name="q" class="input-campo" value="{{ filtro_texto }}" placeholder="Ej: Laura Méndez o Derecho de petición">
            </div>
            <div class="campo-filtro">
                <label for="filtro-resultado">Resultado de la compra</label>
                <select id="filtro-resultado" name="resultado" class="select-campo">
                    <option value="Todos" {% if filtro_resultado == 'Todos' %}selected{% endif %}>Todos</option>
                    <option value="ÉXITO" {% if filtro_resultado == 'ÉXITO' %}selected{% endif %}>ÉXITO</option>
                    <option value="NO APROBADO" {% if filtro_resultado == 'NO APROBADO' %}selected{% endif %}>NO APROBADO</option>
                    <option value="EXCEPCIÓN DEL SISTEMA" {% if filtro_resultado == 'EXCEPCIÓN DEL SISTEMA' %}selected{% endif %}>EXCEPCIÓN DEL SISTEMA</option>
                </select>
            </div>
            <div class="acciones-filtro">
                <button type="submit" class="btn-primario">Filtrar</button>
                <a href="{{ url_for('consulta_compras_admin.consultar_compras') }}" class="btn-secundario">Limpiar filtros</a>
            </div>
        </form>

        <!-- Listado de 7 columnas exactas -->
        {% if transacciones %}
        <div class="tabla-responsive">
            <table class="tabla-transacciones">
                <thead>
                    <tr>
                        <th>Código de transacción</th>
                        <th>Nombre de la plantilla</th>
                        <th>Nombre del comprador</th>
                        <th>Correo electrónico del comprador</th>
                        <th>Precio pagado</th>
                        <th>Fecha y hora de la transacción</th>
                        <th class="col-resultado">Resultado de la compra</th>
                    </tr>
                </thead>
                <tbody>
                    {% for t in transacciones %}
                    <tr>
                        <td>{{ t.codigo_transaccion }}</td>
                        <td>{{ t.nombre_plantilla }}</td>
                        <td>{{ t.nombre_comprador }}</td>
                        <td>{{ t.correo_comprador }}</td>
                        <td>{{ t.precio_pagado }}</td>
                        <td>{{ t.fecha_hora }}</td>
                        <td class="col-resultado">{{ t.resultado }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
        {% elif not error_busqueda %}
        <div class="estado-vacio">
            <p>{{ 'No se encontraron transacciones que coincidan con los criterios de búsqueda' if hay_filtros else 'No hay transacciones registradas para consultar' }}</p>
        </div>
        {% endif %}
        {% endif %}
    </div>
</section>
{% endblock %}
<!-- <<< FIN INCREMENTO CONSULTAR COMPRAS -->
```

#### Documentación en 5 partes — Fase 3 (`templates/consultar_compras.html`)

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `{% if not error_carga and indicadores %}` |
| **Comentario técnico** | `{% if ... %}`: condicional Jinja2; `not error_carga`: verifica ausencia de error en consulta inicial; `and indicadores`: confirma que el Modelo entregó métricas reales. |
| **Función técnica** | Evita renderizar las tarjetas de indicadores y la tabla cuando la base de datos falla en la carga inicial (`Paso 3.1`). |
| **Rol arquitectónico** | Cumple `RN05` y `RNF05` impidiendo presentar indicadores parciales o falsos ceros ante fallos técnicos. |
| **Diccionario** | Condición de plantilla que oculta el tablero cuando ocurre un error al consultar la base de datos. |

---

### Fase 4 — Adendos Controlados (`templates/base.html` y `app.py`)

1. **Adendo en `templates/base.html`** *(dentro del menú desplegable de usuario, únicamente para `ADMINISTRADOR` — `RN01`, `RNF01`):*
```html
<!-- >>> INICIO ADENDO INCREMENTO CONSULTAR COMPRAS -->
{% if session.get('rol') == 'ADMINISTRADOR' %}
<a href="{{ url_for('consulta_compras_admin.consultar_compras') }}" class="enlace-menu-desplegable">Consultar compras</a>
{% endif %}
<!-- <<< FIN ADENDO INCREMENTO CONSULTAR COMPRAS -->
```

2. **Adendo en `app.py`** *(registro del Blueprint):*
```python
# >>> INICIO ADENDO INCREMENTO CONSULTAR COMPRAS
from controllers.consulta_compras_admin import consulta_compras_admin_bp
app.register_blueprint(consulta_compras_admin_bp)
# <<< FIN ADENDO INCREMENTO CONSULTAR COMPRAS
```

#### Documentación en 5 partes — Fase 4 (`templates/base.html` y `app.py`)

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `{% if session.get('rol') == 'ADMINISTRADOR' %}` |
| **Comentario técnico** | `session.get('rol')`: lee el rol guardado en la sesión del servidor; `== 'ADMINISTRADOR'`: compara coincidencia exacta. |
| **Función técnica** | Jinja2 solo incluye el enlace `<a>Consultar compras</a>` en el HTML enviado al navegador cuando el usuario autenticado es administrador. |
| **Rol arquitectónico** | Cumple `RN01` y `RNF01` (mínima exposición): para visitantes y clientes la opción no existe en el código fuente de la página. |
| **Diccionario** | Filtro de plantilla que solo dibuja el acceso administrativo cuando el usuario tiene rol de administrador. |

---

### Fase 5 — Lista de Verificación y Pruebas de Aceptación

* [ ] **Seguridad y acceso (`RN01`–`RN04`):** Visitante sin sesión redirige a `/ingreso` (`2.1`); Cliente autenticado no ve la opción en `base.html` y es rechazado con `MSJ-FA-01` al digitar la URL (`2.2`); sesión cerrada/expirada rechaza filtros y PDF con `MSJ-FA-02` (`2.3`); «Atrás» tras cerrar sesión no muestra caché.
* [ ] **Indicadores, listado y `NULL` (`RN05`–`RN09`):** 6 indicadores globales exactos (`$ 0` si no hay montos `ÉXITO`); tabla de 7 columnas en orden `(fecha_hora IS NULL) ASC, fecha_hora DESC, id DESC`; campos históricos `NULL` muestran `'No registrado'` sin leer `plantillas`; `0` compras muestra `MSJ-FA-04` con `plantillas_activas` real.
* [ ] **Filtros combinados (`RN10`–`RN13`):** `strip()` + SQLite `LIKE` (`Educación` ≠ `EDUCACIÓN`); resultado manipulado inválido se trata como «Todos»; los 6 indicadores globales permanecen intactos al filtrar; `0` coincidencias muestra `MSJ-FA-06` conservando los filtros; «Limpiar filtros» restablece el listado completo.
* [ ] **Informe PDF (`RN14`–`RN16`):** Ignora filtros activos del panel; incluye título, fecha/hora, 6 indicadores, tabla paginada con encabezados repetibles (`repeatRows=1`) y numeración de páginas; con `0` compras genera PDF con nota «No hay transacciones registradas para mostrar» (`17.2`); sin archivos temporales en disco.
* [ ] **Solo lectura y confidencialidad (`RN17`–`RN19`):** Cero cambios en `database/schema.sql`; ninguna consulta lee `contrasena_hash` ni `archivo_word`; sin descarga `.docx`; en `<= 768 px` (390 px) la tabla desplaza horizontalmente dentro de `.tabla-responsive` sin romper el diseño.
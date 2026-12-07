# >>> INICIO INCREMENTO CONSULTAR COMPRAS
# ═══════════════════════════════════════════════════════════
# ARCHIVO:    logic/consulta_compras_admin.py
# FUNCIÓN:    Capa Modelo (solo lectura) del Caso de Uso: Consultar compras (Panel Administrador)
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.0 (Incremento Consultar compras — RN05 a RN15, RN17 a RN19)
# ═══════════════════════════════════════════════════════════
#
# ¿Qué hace este archivo?
# Agrupa las consultas de solo lectura sobre las tablas existentes
# compras, usuarios y plantillas en SQLite para:
#   1. Normalizar y validar los criterios de filtro (RN10, RN11).
#   2. Formatear precios ($ XX.XXX / $ 0), fechas (DD/MM/AAAA HH:MM)
#      y campos históricos NULL como «No registrado» (RN06, RN07, RN08).
#   3. Calcular los 6 indicadores globales del conjunto total (RN05, RN06).
#   4. Listar y filtrar transacciones en orden descendente (RN07–RN12).
#   5. Preparar los datos completos sin filtros para el informe PDF (RN14, RN15).
#
# Reglas estrictas de este archivo:
#   - Nunca importa Flask, session ni flash, ni genera HTML.
#   - Nunca ejecuta INSERT, UPDATE ni DELETE (estrictamente solo lectura).
#   - Nunca consulta usuarios.contrasena_hash ni plantillas.archivo_word.
# ═══════════════════════════════════════════════════════════

# ───────────────────────────────────────────────────────────
# Elemento:           import sqlite3
# Comentario técnico: import trae un módulo estándar de Python; sqlite3 es la biblioteca oficial para manejar bases de datos SQLite y sus excepciones.
# Función técnica:    Cuando Python ejecuta esta línea, habilita el acceso a la clase sqlite3.Error para capturar fallos técnicos de base de datos sin detener el sistema.
# Rol arquitectónico: Permite que la capa Modelo capture errores de consulta y devuelva el código controlado (False, 'ERROR_BD') ocultando detalles internos (RN05, RN18).
# Diccionario:        Módulo nativo de Python para conectarse con bases de datos SQLite y controlar sus errores.
# ───────────────────────────────────────────────────────────
import sqlite3

# ───────────────────────────────────────────────────────────
# Elemento:           from datetime import datetime
# Comentario técnico: from datetime indica el módulo estándar de fechas y horas; import datetime trae la clase que permite leer y dar formato a fechas.
# Función técnica:    Cuando Python ejecuta esta línea, deja disponible datetime.strptime() y strftime() para convertir marcas de tiempo al formato DD/MM/AAAA HH:MM.
# Rol arquitectónico: Soporta la presentación uniforme de la columna «Fecha y hora de la transacción» en el panel web y en el informe PDF (RN07, RN15).
# Diccionario:        Herramienta estándar de Python para interpretar y formatear fechas y horas.
# ───────────────────────────────────────────────────────────
from datetime import datetime

# ───────────────────────────────────────────────────────────
# Elemento:           from database.conexion import obtener_conexion
# Comentario técnico: from database.conexion señala el archivo de conexión del proyecto; import obtener_conexion trae la función que abre SQLite configurada.
# Función técnica:    Cuando Python ejecuta esta línea, permite abrir conexiones a plataforma_legal.db con PRAGMA foreign_keys = ON y filas accesibles por nombre (sqlite3.Row).
# Rol arquitectónico: Reutiliza la capa de datos centralizada del proyecto sin duplicar rutas ni alterar el esquema existente (RN19).
# Diccionario:        Función central que entrega una conexión lista para consultar la base de datos SQLite.
# ───────────────────────────────────────────────────────────
from database.conexion import obtener_conexion


# ───────────────────────────────────────────────────────────
# Elemento:           class ConsultaComprasAdmin:
# Comentario técnico: class define un molde de programación orientada a objetos; ConsultaComprasAdmin es el nombre descriptivo en español de esta clase del Modelo.
# Función técnica:    Cuando Python lee esta definición, crea una clase sin atributos de instancia que agrupa constantes de dominio y métodos de clase (@classmethod) de solo lectura.
# Rol arquitectónico: Constituye el Modelo exclusivo del incremento «Consultar compras», desacoplado de las clases cerradas Usuario, Plantilla y Compra (RN19, RNF19).
# Diccionario:        Clase del Modelo que concentra las reglas de consulta y formateo del panel administrativo de compras.
# ───────────────────────────────────────────────────────────
class ConsultaComprasAdmin:
    """Capa Modelo de solo lectura para el panel administrativo «Consultar compras»."""

    # ───────────────────────────────────────────────────────────
    # Elemento:           RESULTADOS_PERMITIDOS = ('ÉXITO', 'NO APROBADO', 'EXCEPCIÓN DEL SISTEMA')
    # Comentario técnico: RESULTADOS_PERMITIDOS es una constante de clase escrita en mayúsculas; la tupla (...) almacena de forma inmutable los tres resultados oficiales.
    # Función técnica:    Cuando Python carga la clase, guarda esta tupla en memoria para validar el filtro recibido desde el navegador y poblar la lista cerrada.
    # Rol arquitectónico: Garantiza coherencia exacta con la tabla compras y bloquea valores manipulados en la URL (RN10, RN11, RNF11).
    # Diccionario:        Lista inmutable con los tres resultados válidos de una operación de compra en Legalis.
    # ───────────────────────────────────────────────────────────
    RESULTADOS_PERMITIDOS = (
        'ÉXITO',
        'NO APROBADO',
        'EXCEPCIÓN DEL SISTEMA',
    )

    # ───────────────────────────────────────────────────────────
    # Elemento:           TEXTO_NO_REGISTRADO = 'No registrado' y ERROR_BD = 'ERROR_BD'
    # Comentario técnico: Constantes de clase de tipo cadena (str) que centralizan el texto literal de campos NULL y el código interno de fallo de base de datos.
    # Función técnica:    Al cargarse la clase, evita repetir literales sueltos en múltiples métodos y asegura respuestas uniformes hacia el Controlador.
    # Rol arquitectónico: Materializa la inmutabilidad histórica ante NULL (RN08) y el contrato de retorno (False, 'ERROR_BD') del Modelo (RN05).
    # Diccionario:        Constantes de texto que definen la etiqueta oficial para datos vacíos y el código estándar de error de base de datos.
    # ───────────────────────────────────────────────────────────
    TEXTO_NO_REGISTRADO = 'No registrado'
    ERROR_BD = 'ERROR_BD'

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def normalizar_texto_busqueda(cls, texto)
    # Comentario técnico: @classmethod indica método de clase; def define la función; cls representa la clase; texto es la cadena enviada por el usuario.
    # Función técnica:    Cuando Python ejecuta este método, comprueba que texto sea una cadena y elimina los espacios accidentales al inicio y al final con strip().
    # Rol arquitectónico: Prepara el criterio de búsqueda antes de construir el patrón SQLite LIKE sin alterar letras ni tildes (RN11, RNF11).
    # Diccionario:        Método que limpia los espacios sobrantes de los extremos de un texto de búsqueda.
    # ───────────────────────────────────────────────────────────
    @classmethod
    def normalizar_texto_busqueda(cls, texto):
        """Elimina espacios al inicio y al final del texto de búsqueda (RN11)."""
        if not isinstance(texto, str):
            return ''
        return texto.strip()

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def validar_resultado_filtro(cls, resultado)
    # Comentario técnico: Método de clase que recibe el valor del selector «Resultado de la compra» y verifica su pertenencia a cls.RESULTADOS_PERMITIDOS.
    # Función técnica:    Cuando Python ejecuta la validación, devuelve el texto exacto si pertenece a las 3 opciones oficiales o None (equivale a «Todos») si es inválido.
    # Rol arquitectónico: Protege la consulta en el servidor contra parámetros manipulados en la dirección web (RN11, RNF11).
    # Diccionario:        Validador del servidor que acepta únicamente los tres resultados oficiales y convierte cualquier otro valor en «Todos».
    # ───────────────────────────────────────────────────────────
    @classmethod
    def validar_resultado_filtro(cls, resultado):
        """Valida el resultado contra las 3 opciones oficiales; valores fuera de lista retornan None (Todos)."""
        if isinstance(resultado, str) and resultado in cls.RESULTADOS_PERMITIDOS:
            return resultado
        return None

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def formatear_precio(cls, precio)
    # Comentario técnico: Método de clase que convierte un valor entero de pesos colombianos al formato '$ XX.XXX' usando f-string y reemplazo de coma por punto.
    # Función técnica:    Cuando Python ejecuta este método, retorna 'No registrado' si precio es None, o formatea el entero con separador de miles con punto (ejemplo: $ 25.000 o $ 0).
    # Rol arquitectónico: Asegura formato monetario institucional idéntico en indicadores, tabla web e informe PDF sin inventar precios en filas NULL (RN06, RN07, RN08).
    # Diccionario:        Formateador que presenta montos enteros con signo peso y puntos de miles, o «No registrado» si falta el dato.
    # ───────────────────────────────────────────────────────────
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

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def formatear_fecha_hora(cls, fecha_hora)
    # Comentario técnico: Método de clase que analiza cadenas de fecha almacenadas en SQLite y las convierte al estándar 'DD/MM/AAAA HH:MM'.
    # Función técnica:    Cuando Python ejecuta el bucle for, prueba los formatos esperados con datetime.strptime() y retorna la fecha formateada, o 'No registrado' si el campo es NULL.
    # Rol arquitectónico: Cumple el formato visual oficial de fecha/hora en el panel y en el PDF conservando la inmutabilidad ante valores NULL (RN07, RN08, RN15).
    # Diccionario:        Conversor de fechas que muestra día, mes, año y hora en formato legible o «No registrado» si el dato no existe.
    # ───────────────────────────────────────────────────────────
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

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def formatear_campo_historico(cls, valor)
    # Comentario técnico: Método de clase que evalúa si un campo histórico de compras (como codigo_transaccion o nombre_plantilla) es None o está vacío.
    # Función técnica:    Cuando Python ejecuta la comprobación, retorna 'No registrado' para valores nulos o vacíos, o el texto histórico tal como se guardó.
    # Rol arquitectónico: Garantiza que registros antiguos con NULL jamás se sustituyan con valores vigentes de la tabla plantillas (RN08, RNF08).
    # Diccionario:        Filtro de presentación que protege la historia original mostrando «No registrado» únicamente cuando el campo está vacío.
    # ───────────────────────────────────────────────────────────
    @classmethod
    def formatear_campo_historico(cls, valor):
        """Retorna 'No registrado' si el dato histórico almacenado es NULL o vacío (RN08)."""
        if valor is None or str(valor).strip() == '':
            return cls.TEXTO_NO_REGISTRADO
        return str(valor)

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def obtener_indicadores_generales(cls)
    # Comentario técnico: Método de clase que consulta SQLite para obtener los 6 indicadores globales: conteos por resultado, suma de precio_pagado en ÉXITO y plantillas ACTIVO.
    # Función técnica:    Cuando SQLite ejecuta COALESCE(SUM(CASE WHEN resultado = 'ÉXITO' THEN precio_pagado ELSE 0 END), 0) y COUNT(*) en plantillas WHERE estado = 'ACTIVO', calcula métricas exactas sobre el conjunto total sin filtros.
    # Rol arquitectónico: Entrega al Controlador métricas globales consistentes entre la carga inicial, el filtrado y el informe PDF (RN05, RN06, RNF06).
    # Diccionario:        Consulta de solo lectura que calcula los seis indicadores numéricos globales del panel administrativo.
    # ───────────────────────────────────────────────────────────
    @classmethod
    def obtener_indicadores_generales(cls):
        """Calcula los 6 indicadores globales sobre el conjunto total de compras y plantillas activas (RN05, RN06)."""
        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            # ───────────────────────────────────────────────────────────
            # Elemento:           COALESCE(SUM(CASE WHEN resultado = 'ÉXITO' THEN precio_pagado ELSE 0 END), 0)
            # Comentario técnico: COALESCE(..., 0) reemplaza NULL por 0; SUM(...) acumula montos; CASE WHEN filtra solo registros con resultado igual a 'ÉXITO'.
            # Función técnica:    Cuando SQLite ejecuta esta agregación, suma únicamente los precios pagados de compras exitosas ignorando NULL y devolviendo 0 si no hay montos.
            # Rol arquitectónico: Implementa exactamente la fórmula oficial del valor acumulado de compras exitosas en RN06 y RNF06.
            # Diccionario:        Expresión SQL que suma solo las ventas exitosas y garantiza un cero seguro cuando no hay valores.
            # ───────────────────────────────────────────────────────────
            cursor.execute("""
                SELECT
                    COUNT(*) AS total_transacciones,
                    COALESCE(SUM(CASE WHEN resultado = 'ÉXITO' THEN 1 ELSE 0 END), 0) AS total_exito,
                    COALESCE(SUM(CASE WHEN resultado = 'NO APROBADO' THEN 1 ELSE 0 END), 0) AS total_no_aprobado,
                    COALESCE(SUM(CASE WHEN resultado = 'EXCEPCIÓN DEL SISTEMA' THEN 1 ELSE 0 END), 0) AS total_excepcion,
                    COALESCE(SUM(CASE WHEN resultado = 'ÉXITO' THEN precio_pagado ELSE 0 END), 0) AS valor_acumulado
                FROM compras
            """)
            fila_c = cursor.fetchone()

            # ───────────────────────────────────────────────────────────
            # Elemento:           cursor.execute("SELECT COUNT(*) AS total_activas FROM plantillas WHERE estado = ?", ('ACTIVO',))
            # Comentario técnico: SELECT COUNT(*) cuenta filas; WHERE estado = ? usa parámetro seguro para filtrar únicamente plantillas activas sin leer archivo_word.
            # Función técnica:    Cuando SQLite ejecuta esta consulta, devuelve el conteo real de plantillas en estado ACTIVO incluso si la tabla compras está vacía.
            # Rol arquitectónico: Cumple RN05, RN06, RN18 y Paso 5.1 protegiendo el almacenamiento privado de documentos Word.
            # Diccionario:        Consulta SQL parametrizada que cuenta cuántas plantillas están activas en el catálogo.
            # ───────────────────────────────────────────────────────────
            cursor.execute(
                "SELECT COUNT(*) AS total_activas FROM plantillas WHERE estado = ?",
                ('ACTIVO',),
            )
            fila_p = cursor.fetchone()

            valor_acumulado = fila_c['valor_acumulado'] or 0
            indicadores = {
                'total_transacciones': fila_c['total_transacciones'] or 0,
                'total_exito': fila_c['total_exito'] or 0,
                'total_no_aprobado': fila_c['total_no_aprobado'] or 0,
                'total_excepcion': fila_c['total_excepcion'] or 0,
                'valor_acumulado': valor_acumulado,
                'valor_acumulado_formateado': cls.formatear_precio(valor_acumulado),
                'plantillas_activas': fila_p['total_activas'] or 0,
            }
            return (True, indicadores)
        except sqlite3.Error:
            return (False, cls.ERROR_BD)
        finally:
            if conexion:
                conexion.close()

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def listar_transacciones(cls, texto_busqueda='', resultado=None)
    # Comentario técnico: Método de clase que recibe el texto opcional y el resultado opcional, construye condiciones parametrizadas (?) y une compras con usuarios.
    # Función técnica:    Cuando SQLite ejecuta el SELECT con INNER JOIN usuarios, filtra por LIKE en comprador/plantilla y por resultado exacto, ordenando por fecha_hora DESC y NULL al final por compras.id DESC.
    # Rol arquitectónico: Materializa el listado de 7 columnas, la búsqueda combinada, la inmutabilidad histórica y la confidencialidad al omitir contrasena_hash y archivo_word (RN07–RN12, RN18).
    # Diccionario:        Consulta parametrizada de solo lectura que recupera, filtra, ordena y formatea las transacciones registradas.
    # ───────────────────────────────────────────────────────────
    @classmethod
    def listar_transacciones(cls, texto_busqueda='', resultado=None):
        """Consulta compras JOIN usuarios con filtros combinados (SQLite LIKE) y orden descendente (RN07–RN11)."""
        texto = cls.normalizar_texto_busqueda(texto_busqueda)
        resultado_valido = cls.validar_resultado_filtro(resultado)

        condiciones = []
        parametros = []

        # ───────────────────────────────────────────────────────────
        # Elemento:           condiciones.append("(u.nombre_completo LIKE ? OR c.nombre_plantilla LIKE ?)")
        # Comentario técnico: condiciones.append añade una condición SQL; LIKE ? busca coincidencia parcial mediante marcador parametrizado en comprador o plantilla histórica.
        # Función técnica:    Cuando SQLite ejecuta esta cláusula, encuentra registros cuyo comprador o plantilla contengan el texto digitado sin riesgo de inyección SQL.
        # Rol arquitectónico: Aplica el filtro de texto combinado con el comportamiento estándar de SQLite LIKE coherente con CU-04 y Mis compras (RN11, RNF11).
        # Diccionario:        Condición de búsqueda segura que compara un texto contra el nombre del comprador o de la plantilla.
        # ───────────────────────────────────────────────────────────
        if texto:
            patron = f"%{texto}%"
            condiciones.append("(u.nombre_completo LIKE ? OR c.nombre_plantilla LIKE ?)")
            parametros.extend([patron, patron])

        if resultado_valido:
            condiciones.append("c.resultado = ?")
            parametros.append(resultado_valido)

        clausula_where = f"WHERE {' AND '.join(condiciones)}" if condiciones else ""

        # ───────────────────────────────────────────────────────────
        # Elemento:           ORDER BY (c.fecha_hora IS NULL) ASC, c.fecha_hora DESC, c.id DESC
        # Comentario técnico: (c.fecha_hora IS NULL) ASC evalúa 0 para fechas válidas y 1 para NULL; c.fecha_hora DESC ordena de reciente a antigua; c.id DESC desempata registros sin fecha.
        # Función técnica:    Cuando SQLite ordena los resultados, muestra primero las compras fechadas más recientes y ubica al final las filas antiguas con fecha NULL ordenadas por id descendente.
        # Rol arquitectónico: Cumple exactamente RN09, RNF09 y Paso 5.3 tanto en la tabla web como en el informe PDF.
        # Diccionario:        Regla de ordenamiento que coloca lo más reciente arriba y los registros sin fecha al final.
        # ───────────────────────────────────────────────────────────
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
            return (False, cls.ERROR_BD)
        finally:
            if conexion:
                conexion.close()

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def obtener_datos_panel(cls, texto_busqueda='', resultado=None)
    # Comentario técnico: Método fachada que coordina obtener_indicadores_generales() y listar_transacciones() en una sola llamada desde el Controlador.
    # Función técnica:    Cuando Python ejecuta este método, detiene el proceso ante cualquier fallo de BD devolviendo (False, 'ERROR_BD') para impedir indicadores parciales o falsos ceros.
    # Rol arquitectónico: Simplifica el Controlador y garantiza atomicidad visual del panel administrativo (RN05, RN12, RNF05).
    # Diccionario:        Método integrador que entrega juntos los indicadores globales y el listado de transacciones.
    # ───────────────────────────────────────────────────────────
    @classmethod
    def obtener_datos_panel(cls, texto_busqueda='', resultado=None):
        """Retorna los 6 indicadores globales y el listado (filtrado o completo) para la vista (RN05–RN12)."""
        ok_ind, indicadores = cls.obtener_indicadores_generales()
        if not ok_ind:
            return (False, cls.ERROR_BD)

        ok_list, transacciones = cls.listar_transacciones(texto_busqueda, resultado)
        if not ok_list:
            return (False, cls.ERROR_BD)

        return (True, {
            'indicadores': indicadores,
            'transacciones': transacciones,
        })

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def obtener_datos_informe_pdf(cls)
    # Comentario técnico: Método de clase sin parámetros que invoca obtener_datos_panel() forzando texto vacío y resultado None.
    # Función técnica:    Cuando el Controlador solicita el informe PDF, obtiene siempre el conjunto completo de transacciones e indicadores ignorando cualquier filtro activo del panel.
    # Rol arquitectónico: Cumple explícitamente RN14 y RN15 garantizando que el PDF sea siempre un reporte general completo.
    # Diccionario:        Consulta sin filtros que prepara todos los datos necesarios para generar el informe PDF general.
    # ───────────────────────────────────────────────────────────
    @classmethod
    def obtener_datos_informe_pdf(cls):
        """Consulta el conjunto completo sin filtros para el informe PDF general (RN14, RN15)."""
        return cls.obtener_datos_panel(texto_busqueda='', resultado=None)
# <<< FIN INCREMENTO CONSULTAR COMPRAS

# ═══════════════════════════════════════════════════════════
# ARCHIVO:    compra.py
# FUNCIÓN:    Modelo de verificación de compra previa en la tabla compras (Página de Documento — Incremento 6)
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.0 (Solo lectura — RN11, RN12, RNF12)
# ═══════════════════════════════════════════════════════════

# ───────────────────────────────────────────────────────────
# Elemento:           import sqlite3
# Comentario técnico: Trae el módulo estándar de Python para capturar errores de SQLite al consultar la tabla compras.
# Función técnica:    Permitir atrapar fallos técnicos de base de datos sin exponer detalles internos al usuario (RN12, EXC03).
# Rol arquitectónico: Dependencia de persistencia de la capa Modelo (sin importar Flask).
# Diccionario:
#   - sqlite3: módulo estándar de Python para trabajar con bases de datos SQLite.
# ───────────────────────────────────────────────────────────
import sqlite3


# ───────────────────────────────────────────────────────────
# Elemento:           class Compra
# Comentario técnico: Define la clase del Modelo encargada de consultar si un cliente autenticado ya adquirió una plantilla específica.
# Función técnica:    Encapsular la verificación de compra previa de solo lectura sobre la tabla compras (RN12).
# Rol arquitectónico: Clase de la capa Modelo dentro de la arquitectura MVC de Legalis.
# Diccionario:
#   - class: palabra reservada de Python que define un molde de datos y comportamientos.
#   - solo lectura: consulta que únicamente lee datos (SELECT) y nunca inserta, modifica ni borra registros.
# ───────────────────────────────────────────────────────────
class Compra:

    # ───────────────────────────────────────────────────────────
    # Elemento:           Constantes YA_ADQUIRIDA, NO_ADQUIRIDA y ERROR_BD
    # Comentario técnico: Textos fijos en mayúsculas que representan los tres resultados posibles de verificar_compra_previa().
    # Función técnica:    Comunicar al Controlador si existe compra (paso 12.2), no existe compra (paso 12.3) o hubo error técnico (paso 12.1).
    # Rol arquitectónico: Contrato de códigos de respuesta entre Modelo y Controlador.
    # Diccionario:
    #   - constante: dato en MAYÚSCULAS que no cambia durante la ejecución del programa.
    # ───────────────────────────────────────────────────────────
    YA_ADQUIRIDA = "YA_ADQUIRIDA"
    NO_ADQUIRIDA = "NO_ADQUIRIDA"
    ERROR_BD = "ERROR_BD"

    # >>> INICIO ADENDO INCREMENTO COMPRAR DOCUMENTO — Constantes de dominio y respuesta (RN11–RN15)
    # ───────────────────────────────────────────────────────────
    # Elemento:           Constantes RESULTADO_EXITO, RESULTADO_NO_APROBADO, RESULTADO_EXCEPCION, RESULTADOS_PERMITIDOS y códigos de respuesta
    # Comentario técnico: Cadenas fijas en mayúsculas con los tres resultados oficiales de la simulación y los códigos de retorno del Modelo.
    # Función técnica:    Definir en el servidor el único dominio permitido de resultados (RN11, RNF11) y estandarizar las respuestas hacia el Controlador.
    # Rol arquitectónico: Contrato inmutable de la capa Modelo para el incremento Comprar Documento.
    # Diccionario:
    #   - RESULTADOS_PERMITIDOS: tupla cerrada e inmodificable con los únicos tres resultados válidos de una simulación de compra.
    #   - tupla: lista fija de valores entre paréntesis que no se puede cambiar mientras corre el programa.
    #   - ERROR_BD_PLANTILLA: código que distingue un fallo técnico al revalidar plantillas (paso 11.3) de un fallo al guardar en compras (paso 12.1).
    # ───────────────────────────────────────────────────────────
    RESULTADO_EXITO = "ÉXITO"
    RESULTADO_NO_APROBADO = "NO APROBADO"
    RESULTADO_EXCEPCION = "EXCEPCIÓN DEL SISTEMA"
    RESULTADOS_PERMITIDOS = (
        RESULTADO_EXITO,
        RESULTADO_NO_APROBADO,
        RESULTADO_EXCEPCION,
    )
    RESULTADO_INVALIDO = "RESULTADO_INVALIDO"
    NO_EXISTE = "NO_EXISTE"
    INACTIVA = "INACTIVA"
    ERROR_BD_PLANTILLA = "ERROR_BD_PLANTILLA"
    # <<< FIN ADENDO INCREMENTO COMPRAR DOCUMENTO

    # ───────────────────────────────────────────────────────────
    # Elemento:           @staticmethod def verificar_compra_previa(usuario_id, plantilla_id)
    # Comentario técnico: Método estático que ejecuta SELECT 1 FROM compras WHERE usuario_id = ? AND plantilla_id = ? AND resultado = 'ÉXITO' LIMIT 1 con parámetros seguros.
    # Función técnica:    Determinar si existe al menos una adquisición exitosa que relacione al Cliente Autenticado con la plantilla seleccionada, ignorando intentos previos NO APROBADO o EXCEPCIÓN DEL SISTEMA (RN07, RN08, RN11, RN12).
    # Rol arquitectónico: Operación de consulta parametrizada en la capa Modelo.
    # Diccionario:
    #   - usuario_id: identificador del usuario obtenido únicamente desde la sesión del servidor (RN07).
    #   - plantilla_id: identificador entero positivo de la plantilla tomado de la URL actual (RN05).
    #   - SELECT 1 ... LIMIT 1: consulta rápida que solo verifica si existe al menos una coincidencia.
    # ───────────────────────────────────────────────────────────
    @staticmethod
    def verificar_compra_previa(usuario_id, plantilla_id):
        from database.conexion import obtener_conexion
        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            # >>> INICIO ADENDO INCREMENTO COMPRAR DOCUMENTO — Filtrar solo resultado 'ÉXITO' (RN07, RN08)
            cursor.execute(
                "SELECT 1 FROM compras WHERE usuario_id = ? AND plantilla_id = ? AND resultado = ? LIMIT 1",
                (usuario_id, plantilla_id, Compra.RESULTADO_EXITO),
            )
            # <<< FIN ADENDO INCREMENTO COMPRAR DOCUMENTO
            fila = cursor.fetchone()

            if fila is not None:
                return True, Compra.YA_ADQUIRIDA

            return True, Compra.NO_ADQUIRIDA

        except sqlite3.Error as error_bd:
            print(f"# Error al verificar compra previa: {error_bd}")
            return False, Compra.ERROR_BD

        finally:
            if conexion:
                conexion.close()

    # >>> INICIO ADENDO INCREMENTO COMPRAR DOCUMENTO — Validación de simulación, verificación y registro atómico (RN07–RN15, RN21)
    # ───────────────────────────────────────────────────────────
    # Elemento:           @staticmethod def validar_resultado_simulacion(resultado)
    # Comentario técnico: Comprueba que el valor recibido sea una cadena de texto y pertenezca exactamente a RESULTADOS_PERMITIDOS.
    # Función técnica:    Rechazar en el servidor cualquier valor vacío o manipulado desde el navegador antes de consultar o escribir en la base de datos (RN11, RNF11, paso 10.1).
    # Rol arquitectónico: Validación definitiva de dominio en la capa Modelo.
    # Diccionario:
    #   - isinstance(resultado, str): comprueba que el dato recibido sea texto.
    #   - in: operador que verifica si un elemento pertenece a una tupla o lista.
    # ───────────────────────────────────────────────────────────
    @staticmethod
    def validar_resultado_simulacion(resultado):
        # ───────────────────────────────────────────────────────────
        # Elemento:           if not isinstance(resultado, str) or resultado not in Compra.RESULTADOS_PERMITIDOS
        # Comentario técnico: Comprueba primero que el valor sea texto (str) y luego que esté dentro de la tupla cerrada RESULTADOS_PERMITIDOS.
        # Función técnica:    Impedir que valores vacíos, nulos o manipulados en el navegador continúen hacia la base de datos (RN11, paso 10.1).
        # Rol arquitectónico: Filtro de seguridad de entrada en el Modelo antes de abrir cualquier conexión SQLite.
        # Diccionario:
        #   - not: invierte una condición lógica (verdadero pasa a falso y viceversa).
        #   - or: basta con que se cumpla una de las dos condiciones para entrar al bloque if.
        #   - isinstance(dato, str): pregunta si el dato es una cadena de texto.
        #   - return (False, Compra.RESULTADO_INVALIDO): avisa al Controlador que la selección fue rechazada.
        # ───────────────────────────────────────────────────────────
        if not isinstance(resultado, str) or resultado not in Compra.RESULTADOS_PERMITIDOS:
            return False, Compra.RESULTADO_INVALIDO

        # ───────────────────────────────────────────────────────────
        # Elemento:           return True, resultado
        # Comentario técnico: Devuelve verdadero junto con el resultado oficial confirmado.
        # Función técnica:    Indicar a quien llamó el método que la opción seleccionada pertenece al dominio permitido.
        # Rol arquitectónico: Salida válida de la validación de dominio.
        # Diccionario:
        #   - True: valor lógico verdadero; significa que la validación pasó sin errores.
        # ───────────────────────────────────────────────────────────
        return True, resultado

    # ───────────────────────────────────────────────────────────
    # Elemento:           @staticmethod def tiene_compra_exitosa(usuario_id, plantilla_id)
    # Comentario técnico: Reutiliza verificar_compra_previa() para responder con un booleano directo si el cliente ya tiene una compra con resultado 'ÉXITO'.
    # Función técnica:    Entregar al Controlador de Comprar Documento la tupla (True, True|False) o (False, ERROR_BD) cumpliendo RN07 y RN08.
    # Rol arquitectónico: Interfaz de consulta de compra exitosa en la capa Modelo.
    # Diccionario:
    #   - booleano: valor lógico verdadero (True) o falso (False).
    #   - tupla: par de valores devuelto por el Modelo para separar éxito técnico de resultado de negocio.
    # ───────────────────────────────────────────────────────────
    @staticmethod
    def tiene_compra_exitosa(usuario_id, plantilla_id):
        # ───────────────────────────────────────────────────────────
        # Elemento:           ok, codigo = Compra.verificar_compra_previa(usuario_id, plantilla_id)
        # Comentario técnico: Llama al método de consulta parametrizada sobre compras y desempaqueta el resultado en dos variables.
        # Función técnica:    Evitar duplicar la consulta SQL en dos métodos distintos del mismo Modelo.
        # Rol arquitectónico: Reutilización interna de lógica de persistencia.
        # Diccionario:
        #   - desempaquetar: guardar cada elemento de una tupla en su propia variable en una sola línea.
        #   - ok: True si SQLite respondió bien; False si ocurrió un error técnico.
        # ───────────────────────────────────────────────────────────
        ok, codigo = Compra.verificar_compra_previa(usuario_id, plantilla_id)

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not ok: return False, Compra.ERROR_BD
        # Comentario técnico: Si la consulta SQLite falló, devuelve inmediatamente falso y el código ERROR_BD.
        # Función técnica:    Permitir que el Controlador informe MSJ-FA-05 (EXC02) sin exponer detalles técnicos internos.
        # Rol arquitectónico: Manejo seguro de excepciones técnicas de base de datos.
        # Diccionario:
        #   - ERROR_BD: constante que representa un fallo técnico al consultar o escribir en SQLite.
        # ───────────────────────────────────────────────────────────
        if not ok:
            return False, Compra.ERROR_BD

        # ───────────────────────────────────────────────────────────
        # Elemento:           return True, (codigo == Compra.YA_ADQUIRIDA)
        # Comentario técnico: Compara el código devuelto contra YA_ADQUIRIDA y entrega ese resultado booleano.
        # Función técnica:    Responder True si ya existe una compra con resultado 'ÉXITO' y False si no existe o solo hay intentos previos no exitosos (RN08).
        # Rol arquitectónico: Salida normalizada para la toma de decisión en el Controlador (paso 7).
        # Diccionario:
        #   - ==: operador que compara si dos valores son exactamente iguales.
        # ───────────────────────────────────────────────────────────
        return True, (codigo == Compra.YA_ADQUIRIDA)

    # ───────────────────────────────────────────────────────────
    # Elemento:           @staticmethod def registrar_compra(usuario_id, plantilla_id, resultado)
    # Comentario técnico: Valida el resultado oficial, abre una transacción atómica (BEGIN IMMEDIATE), revalida existencia y estado ACTIVO en plantillas, bloquea duplicados 'ÉXITO' e inserta la fila en compras.
    # Función técnica:    Ejecutar los pasos 11 y 12 del caso de uso Comprar Documento de forma completa o revertir todo ante error técnico (RN11–RN15, RN21, RNF11–RNF15, RNF21).
    # Rol arquitectónico: Operación transaccional principal de escritura del incremento Comprar Documento en la capa Modelo.
    # Diccionario:
    #   - BEGIN IMMEDIATE: inicia una transacción reservando escritura en SQLite para evitar compras exitosas duplicadas ante solicitudes simultáneas (RNF15).
    #   - commit(): guarda de forma permanente la operación en la base de datos.
    #   - rollback(): deshace cualquier cambio parcial si ocurre un fallo técnico (RN21).
    # ───────────────────────────────────────────────────────────
    @staticmethod
    def registrar_compra(usuario_id, plantilla_id, resultado):
        # ───────────────────────────────────────────────────────────
        # Elemento:           valido, dato = Compra.validar_resultado_simulacion(resultado)
        # Comentario técnico: Revisa el resultado elegido antes de tocar SQLite; si no es válido, detiene el registro de inmediato.
        # Función técnica:    Cumplir RN11 y paso 10.1 rechazando cualquier manipulación del formulario en el servidor.
        # Rol arquitectónico: Primera barrera de validación del método de escritura.
        # Diccionario:
        #   - barrera de validación: comprobación temprana que detiene datos incorrectos antes de usar recursos de base de datos.
        # ───────────────────────────────────────────────────────────
        valido, dato = Compra.validar_resultado_simulacion(resultado)
        if not valido:
            return False, dato

        # ───────────────────────────────────────────────────────────
        # Elemento:           from database.conexion import obtener_conexion y variables conexion / en_consulta_plantilla
        # Comentario técnico: Importa la función de conexión y prepara dos variables de control: conexion (vacía al inicio) y en_consulta_plantilla (bandera booleana).
        # Función técnica:    Abrir la conexión segura con PRAGMA foreign_keys = ON y saber en qué paso ocurrió un error si SQLite falla.
        # Rol arquitectónico: Preparación de recursos antes del bloque transaccional try/except/finally.
        # Diccionario:
        #   - bandera (flag): variable booleana que recuerda en qué etapa del proceso se encuentra el programa.
        #   - None: valor de Python que indica "sin valor" hasta que se abra la conexión.
        # ───────────────────────────────────────────────────────────
        from database.conexion import obtener_conexion
        conexion = None
        en_consulta_plantilla = False
        try:
            # ───────────────────────────────────────────────────────────
            # Elemento:           conexion = obtener_conexion(), cursor = conexion.cursor() y cursor.execute("BEGIN IMMEDIATE")
            # Comentario técnico: Abre la conexión SQLite, crea un cursor para enviar sentencias SQL e inicia una transacción con bloqueo inmediato de escritura.
            # Función técnica:    Asegurar atomicidad (RN21) y evitar que dos solicitudes simultáneas del mismo cliente registren dos compras 'ÉXITO' (RNF15).
            # Rol arquitectónico: Inicio formal de la transacción atómica en la capa Modelo.
            # Diccionario:
            #   - cursor: objeto que ejecuta consultas SQL y lee las filas devueltas por SQLite.
            #   - transacción atómica: conjunto de operaciones que se confirman todas juntas o se revierten por completo.
            # ───────────────────────────────────────────────────────────
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute("BEGIN IMMEDIATE")

            # ───────────────────────────────────────────────────────────
            # Elemento:           SELECT estado FROM plantillas WHERE id = ? (Paso 11 — RN12, RN13)
            # Comentario técnico: Consulta en plantillas el estado actual usando un parámetro seguro (?) para evitar inyección SQL.
            # Función técnica:    Revalidar justo antes de guardar que la plantilla no haya sido eliminada ni desactivada mientras el cliente revisaba el resumen (pasos 11.1 y 11.2).
            # Rol arquitectónico: Control de concurrencia sobre la disponibilidad del catálogo (RNF12, RNF13).
            # Diccionario:
            #   - ?: marcador parametrizado que separa la orden SQL de los datos del usuario.
            #   - fetchone(): devuelve la primera fila encontrada o None si la plantilla no existe.
            # ───────────────────────────────────────────────────────────
            en_consulta_plantilla = True
            # >>> INICIO ADENDO INCREMENTO MIS COMPRAS — Lectura de fotografía histórica en plantillas (RN07, RN08)
            # ───────────────────────────────────────────────────────────
            # Elemento:           SELECT estado, nombre, categoria, version, precio FROM plantillas WHERE id = ?
            # Comentario técnico: Consulta en una sola sentencia el estado vigente y los datos históricos de la plantilla seleccionada.
            # Función técnica:    Revalidar existencia y estado ACTIVO (RN12, RN13) y capturar la fotografía exacta de nombre, categoría, versión y precio en el instante de la compra (RN07).
            # Rol arquitectónico: Garantiza inmutabilidad histórica al guardar en compras sin depender de futuras ediciones del catálogo.
            # Diccionario:
            #   - fotografía histórica: copia inmutable de los datos de la plantilla al momento exacto de la operación.
            # ───────────────────────────────────────────────────────────
            cursor.execute(
                "SELECT estado, nombre, categoria, version, precio FROM plantillas WHERE id = ?",
                (plantilla_id,),
            )
            # <<< FIN ADENDO INCREMENTO MIS COMPRAS
            fila_plantilla = cursor.fetchone()
            en_consulta_plantilla = False

            if fila_plantilla is None:
                conexion.rollback()
                return False, Compra.NO_EXISTE
            if fila_plantilla["estado"] != "ACTIVO":
                conexion.rollback()
                return False, Compra.INACTIVA

            # ───────────────────────────────────────────────────────────
            # Elemento:           SELECT 1 FROM compras WHERE usuario_id = ? AND plantilla_id = ? AND resultado = ? LIMIT 1 (Paso 12.2 — RN15)
            # Comentario técnico: Busca dentro de la misma transacción si ya existe una fila con resultado 'ÉXITO' para ese usuario y esa plantilla.
            # Función técnica:    Bloquear la generación de una segunda adquisición exitosa incluso bajo clics repetidos o solicitudes simultáneas (RNF15).
            # Rol arquitectónico: Regla de unicidad de compra exitosa protegida dentro de la transacción.
            # Diccionario:
            #   - concurrencia: situación en la que dos peticiones llegan al servidor casi al mismo tiempo.
            #   - LIMIT 1: indica a SQLite que se detenga apenas encuentre una coincidencia.
            # ───────────────────────────────────────────────────────────
            cursor.execute(
                "SELECT 1 FROM compras WHERE usuario_id = ? AND plantilla_id = ? AND resultado = ? LIMIT 1",
                (usuario_id, plantilla_id, Compra.RESULTADO_EXITO),
            )
            if cursor.fetchone() is not None:
                conexion.rollback()
                return False, Compra.YA_ADQUIRIDA

            # ───────────────────────────────────────────────────────────
            # Elemento:           INSERT INTO compras (usuario_id, plantilla_id, resultado) VALUES (?, ?, ?) y conexion.commit() (Paso 12 — RN14, RN21)
            # Comentario técnico: Inserta la nueva fila con los tres datos obligatorios y confirma permanentemente la transacción en disco.
            # Función técnica:    Persistir cualquiera de los tres resultados oficiales ('ÉXITO', 'NO APROBADO' o 'EXCEPCIÓN DEL SISTEMA') para su consulta en Mis compras (RN14, RN18, RN21).
            # Rol arquitectónico: Persistencia definitiva y durable de la operación de compra.
            # Diccionario:
            #   - INSERT INTO: orden SQL que agrega una fila nueva a una tabla.
            #   - commit(): guarda los cambios de forma permanente en el archivo plataforma_legal.db.
            # ───────────────────────────────────────────────────────────
            # >>> INICIO ADENDO INCREMENTO MIS COMPRAS — Persistencia de los 7 campos históricos (RN07, RN08)
            # ───────────────────────────────────────────────────────────
            # Elemento:           from datetime import datetime y import uuid
            # Comentario técnico: Importa módulos estándar de Python para capturar fecha/hora local exacta y generar un sufijo único de transacción.
            # Función técnica:    Construir fecha_hora ('YYYY-MM-DD HH:MM:SS') y codigo_transaccion ('LEG-YYYYMMDD-XXXXXX') sin librerías externas.
            # Rol arquitectónico: Generación en servidor de metadatos históricos inmutables al registrar cada compra.
            # Diccionario:
            #   - datetime.now(): obtiene la fecha y hora local del servidor en el instante del registro.
            #   - uuid.uuid4().hex[:6]: genera 6 caracteres hexadecimales aleatorios únicos para identificar la transacción.
            # ───────────────────────────────────────────────────────────
            from datetime import datetime
            import uuid

            ahora = datetime.now()
            fecha_hora_registro = ahora.strftime("%Y-%m-%d %H:%M:%S")
            codigo_tx = f"LEG-{ahora.strftime('%Y%m%d')}-{uuid.uuid4().hex[:6].upper()}"

            # ───────────────────────────────────────────────────────────
            # Elemento:           INSERT INTO compras (...) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            # Comentario técnico: Inserta la fila completa con usuario_id, plantilla_id, resultado y las 6 columnas históricas capturadas de la plantilla.
            # Función técnica:    Persistir la fotografía histórica exacta de la compra para su consulta y filtrado en Mis compras (RN07, RN08, RN14).
            # Rol arquitectónico: Persistencia atómica e inmutable en la tabla compras dentro de BEGIN IMMEDIATE.
            # Diccionario:
            #   - consulta parametrizada (?): envía los 9 valores de forma segura sin riesgo de inyección SQL.
            # ───────────────────────────────────────────────────────────
            cursor.execute(
                """
                INSERT INTO compras (
                    usuario_id,
                    plantilla_id,
                    codigo_transaccion,
                    nombre_plantilla,
                    categoria_plantilla,
                    version_plantilla,
                    precio_pagado,
                    fecha_hora,
                    resultado
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    usuario_id,
                    plantilla_id,
                    codigo_tx,
                    fila_plantilla["nombre"],
                    fila_plantilla["categoria"],
                    fila_plantilla["version"],
                    fila_plantilla["precio"],
                    fecha_hora_registro,
                    resultado,
                ),
            )
            # <<< FIN ADENDO INCREMENTO MIS COMPRAS
            # >>> INICIO ADENDO INCREMENTO COMPRAR DOCUMENTO v5 — Captura de cursor.lastrowid para Resultado de compra (RN16–RN18)
            # ───────────────────────────────────────────────────────────
            # Elemento:           id_compra = cursor.lastrowid y return True, {'id': id_compra, 'resultado': resultado}
            # Comentario técnico: Obtiene el identificador entero recién generado por AUTOINCREMENT, confirma la transacción y devuelve ambos datos en un diccionario.
            # Función técnica:    Permitir que controllers/compra.py muestre el número de registro (#id) y el resultado en la página «Resultado de compra» sin ejecutar otra consulta SQL.
            # Rol arquitectónico: Contrato de respuesta del Modelo Compra hacia el Controlador compra_bp (v5) conservando la persistencia histórica de Mis compras.
            # Diccionario:
            #   - cursor.lastrowid: número entero asignado automáticamente por SQLite al nuevo registro insertado.
            #   - diccionario: estructura clave-valor con 'id' y 'resultado'.
            # ───────────────────────────────────────────────────────────
            id_compra = cursor.lastrowid
            conexion.commit()
            return True, {
                "id": id_compra,
                "resultado": resultado,
                "nombre": fila_plantilla["nombre"],
                "categoria": fila_plantilla["categoria"],
                "version": fila_plantilla["version"],
                "precio": fila_plantilla["precio"],
            }
            # <<< FIN ADENDO INCREMENTO COMPRAR DOCUMENTO v5

        # ───────────────────────────────────────────────────────────
        # Elemento:           except sqlite3.Error as error_bd y finally: conexion.close()
        # Comentario técnico: Atrapa cualquier error técnico de SQLite, ejecuta rollback() para deshacer cambios parciales y cierra siempre la conexión en finally.
        # Función técnica:    Ocultar detalles técnicos al usuario final, evitar registros a medias (EXC01, EXC03, RN21) y no dejar conexiones abiertas.
        # Rol arquitectónico: Resiliencia y limpieza segura de recursos en la capa Modelo.
        # Diccionario:
        #   - rollback(): revierte cualquier operación pendiente de la transacción para dejar la tabla intacta.
        #   - finally: bloque que siempre se ejecuta al salir del try, haya o no ocurrido un error.
        # ───────────────────────────────────────────────────────────
        except sqlite3.Error as error_bd:
            if conexion:
                conexion.rollback()
            print(f"# Error al registrar compra: {error_bd}")
            if en_consulta_plantilla:
                return False, Compra.ERROR_BD_PLANTILLA
            return False, Compra.ERROR_BD

        finally:
            if conexion:
                conexion.close()
    # <<< FIN ADENDO INCREMENTO COMPRAR DOCUMENTO

    # >>> INICIO ADENDO INCREMENTO MIS COMPRAS — Constantes y métodos de solo lectura (RN06–RN08, RN12, RN15–RN17, RN19)
    # ───────────────────────────────────────────────────────────
    # Elemento:           CATEGORIAS_VALIDAS y VALOR_NO_REGISTRADO
    # Comentario técnico: Tupla inmutable con las 6 categorías oficiales y cadena fija de respaldo para columnas históricas en NULL.
    # Función técnica:    Definen en el servidor el dominio cerrado de categorías para filtros y el texto estándar «No registrado» cuando falte un dato histórico (RN07, RN10, RN12).
    # Rol arquitectónico: Constantes de dominio de la clase Compra (reutiliza RESULTADO_EXITO, RESULTADOS_PERMITIDOS y ERROR_BD ya declarados arriba).
    # Diccionario:
    #   - CATEGORIAS_VALIDAS: tupla fija con las seis categorías jurídicas oficiales de Legalis.
    #   - VALOR_NO_REGISTRADO: texto mostrado cuando una columna histórica tiene valor NULL en registros antiguos.
    #   - lista cerrada: conjunto fijo de opciones oficiales aceptadas por el servidor.
    # ───────────────────────────────────────────────────────────
    CATEGORIAS_VALIDAS = (
        'Salud',
        'Educación',
        'Laboral',
        'Pensión',
        'Derecho de petición',
        'Habeas data',
    )
    VALOR_NO_REGISTRADO = 'No registrado'

    # ───────────────────────────────────────────────────────────
    # Elemento:           Códigos de retorno ID_INVALIDO, NO_AUTORIZADA y NO_EXITOSA
    # Comentario técnico: Constantes de texto en mayúsculas que identifican el motivo exacto de rechazo al validar una descarga.
    # Función técnica:    Permiten que el Controlador seleccione el mensaje MSJ-FA correspondiente sin que el Modelo genere flash ni HTML (RN15, RN16).
    # Rol arquitectónico: Contrato de retorno entre Modelo y Controlador en la arquitectura MVC.
    # Diccionario:
    #   - ID_INVALIDO: el identificador de compra recibido no es un número entero positivo.
    #   - NO_AUTORIZADA: la compra no existe o no pertenece al cliente dueño de la sesión activa.
    #   - NO_EXITOSA: la compra existe y es del cliente, pero su resultado no es exactamente 'ÉXITO'.
    # ───────────────────────────────────────────────────────────
    ID_INVALIDO = 'ID_INVALIDO'
    NO_AUTORIZADA = 'NO_AUTORIZADA'
    NO_EXITOSA = 'NO_EXITOSA'

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def normalizar_filtros(cls, nombre='', categoria='Todas', resultado='Todos')
    # Comentario técnico: Método de clase que recorta espacios extremos del nombre y valida categoría y resultado contra sus listas oficiales.
    # Función técnica:    Aplica strip() al criterio de nombre y convierte cualquier categoría o resultado fuera de la lista oficial en «Todas» o «Todos» (RN12, RNF12).
    # Rol arquitectónico: Validación definitiva en servidor de los criterios de búsqueda antes de consultar SQLite.
    # Diccionario:
    #   - @classmethod: decorador que permite invocar el método directamente sobre la clase (Compra.normalizar_filtros) recibiendo cls.
    #   - strip(): método de cadena que elimina espacios en blanco al principio y al final.
    #   - diccionario: estructura clave-valor que agrupa los tres filtros ya limpios.
    # ───────────────────────────────────────────────────────────
    @classmethod
    def normalizar_filtros(cls, nombre='', categoria='Todas', resultado='Todos'):
        nombre_limpio = str(nombre or '').strip()
        categoria_valida = categoria if categoria in cls.CATEGORIAS_VALIDAS else 'Todas'
        resultado_valido = resultado if resultado in cls.RESULTADOS_PERMITIDOS else 'Todos'
        return {
            'nombre': nombre_limpio,
            'categoria': categoria_valida,
            'resultado': resultado_valido,
        }

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def formatear_registro_historico(cls, fila)
    # Comentario técnico: Método de clase que convierte una fila SQLite de la tabla compras en un diccionario listo para la Vista con los 7 campos históricos.
    # Función técnica:    Formatea versión como «Versión X.Y», precio como «$ XX.XXX», reemplaza cualquier campo histórico vacío o NULL por «No registrado» y calcula puede_descargar (RN07, RN13).
    # Rol arquitectónico: Garantiza inmutabilidad histórica sin consultar datos vigentes de la tabla plantillas.
    # Diccionario:
    #   - fila: registro devuelto por SQLite accesible por nombre de columna gracias a sqlite3.Row.
    #   - puede_descargar: valor booleano que es True únicamente cuando resultado es exactamente 'ÉXITO'.
    #   - NULL: ausencia de valor en una columna de la base de datos (None en Python).
    # ───────────────────────────────────────────────────────────
    @classmethod
    def formatear_registro_historico(cls, fila):
        version_raw = fila['version_plantilla']
        if version_raw is None or str(version_raw).strip() == '':
            version_fmt = cls.VALOR_NO_REGISTRADO
        elif str(version_raw).startswith('Versión '):
            version_fmt = str(version_raw)
        else:
            version_fmt = f'Versión {version_raw}'

        precio_raw = fila['precio_pagado']
        if precio_raw is None:
            precio_fmt = cls.VALOR_NO_REGISTRADO
        else:
            precio_fmt = f'$ {int(precio_raw):,}'.replace(',', '.')

        codigo_raw = fila['codigo_transaccion']
        nombre_raw = fila['nombre_plantilla']
        categoria_raw = fila['categoria_plantilla']
        fecha_raw = fila['fecha_hora']
        resultado_raw = fila['resultado']

        return {
            'id': fila['id'],
            'codigo_transaccion': codigo_raw if codigo_raw else cls.VALOR_NO_REGISTRADO,
            'nombre_plantilla': nombre_raw if nombre_raw else cls.VALOR_NO_REGISTRADO,
            'categoria_plantilla': categoria_raw if categoria_raw else cls.VALOR_NO_REGISTRADO,
            'version_plantilla': version_fmt,
            'precio_pagado': precio_fmt,
            'fecha_hora': fecha_raw if fecha_raw else cls.VALOR_NO_REGISTRADO,
            'resultado': resultado_raw if resultado_raw else cls.VALOR_NO_REGISTRADO,
            'puede_descargar': (resultado_raw == cls.RESULTADO_EXITO),
        }

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def listar_por_cliente(cls, usuario_id, nombre='', categoria='Todas', resultado='Todos')
    # Comentario técnico: Método de clase de solo lectura que consulta en SQLite las compras del cliente aplicando filtros combinados (AND) y orden descendente.
    # Función técnica:    Restringe siempre por usuario_id = ?, filtra nombre_plantilla con LIKE ?, categoría y resultado por igualdad exacta, y ordena por (fecha_hora IS NULL) ASC, fecha_hora DESC, id DESC (RN05–RN08, RN12).
    # Rol arquitectónico: Consulta principal del historial y la búsqueda filtrada de Mis compras en la capa Modelo.
    # Diccionario:
    #   - consulta parametrizada (?): sentencia SQL que separa la estructura de los valores para prevenir inyección SQL.
    #   - LIKE: operador SQL que busca coincidencias parciales de texto usando comodines (%).
    #   - (fecha_hora IS NULL) ASC: coloca primero los registros con fecha (0) y al final los registros sin fecha (1), desempatando por id DESC.
    # ───────────────────────────────────────────────────────────
    @classmethod
    def listar_por_cliente(cls, usuario_id, nombre='', categoria='Todas', resultado='Todos'):
        from database.conexion import obtener_conexion

        filtros = cls.normalizar_filtros(nombre, categoria, resultado)
        condiciones = ['usuario_id = ?']
        parametros = [usuario_id]

        if filtros['nombre']:
            condiciones.append('nombre_plantilla LIKE ?')
            parametros.append(f"%{filtros['nombre']}%")

        if filtros['categoria'] != 'Todas':
            condiciones.append('categoria_plantilla = ?')
            parametros.append(filtros['categoria'])

        if filtros['resultado'] != 'Todos':
            condiciones.append('resultado = ?')
            parametros.append(filtros['resultado'])

        clausula_where = ' AND '.join(condiciones)
        consulta = f'''
            SELECT id, codigo_transaccion, nombre_plantilla, categoria_plantilla,
                   version_plantilla, precio_pagado, fecha_hora, resultado
            FROM compras
            WHERE {clausula_where}
            ORDER BY (fecha_hora IS NULL) ASC, fecha_hora DESC, id DESC
        '''

        conexion = None
        try:
            conexion = obtener_conexion()
            filas = conexion.execute(consulta, parametros).fetchall()
            registros = [cls.formatear_registro_historico(fila) for fila in filas]
            return True, registros
        except Exception as error_bd:
            print(f"# Error al listar compras del cliente: {error_bd}")
            return False, cls.ERROR_BD
        finally:
            if conexion is not None:
                conexion.close()

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def validar_id_compra(cls, id_compra)
    # Comentario técnico: Método de clase que comprueba si el identificador recibido corresponde a un número entero estrictamente mayor que cero.
    # Función técnica:    Rechaza cadenas vacías, textos no numéricos, valores negativos o cero antes de abrir una conexión a SQLite (RN15).
    # Rol arquitectónico: Primera barrera de validación de entrada para solicitudes de descarga.
    # Diccionario:
    #   - isdigit(): verifica que todos los caracteres de una cadena sean dígitos del 0 al 9.
    #   - entero positivo: número entero mayor que cero (1, 2, 3...).
    # ───────────────────────────────────────────────────────────
    @classmethod
    def validar_id_compra(cls, id_compra):
        texto = str(id_compra or '').strip()
        if not texto.isdigit():
            return False, cls.ID_INVALIDO
        valor = int(texto)
        if valor <= 0:
            return False, cls.ID_INVALIDO
        return True, valor

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def obtener_compra_para_descarga(cls, id_compra, usuario_id)
    # Comentario técnico: Método de clase de solo lectura que valida ID, titularidad (usuario_id), resultado exacto 'ÉXITO' y obtiene plantillas.archivo_word mediante INNER JOIN.
    # Función técnica:    Autoriza o rechaza la descarga sin exigir que plantillas.estado sea 'ACTIVO' (RN15–RN17) y entrega solo los metadatos necesarios sin tocar archivos físicos.
    # Rol arquitectónico: Control de autorización y prevención de acceso indebido a compras ajenas (IDOR) en la capa Modelo.
    # Diccionario:
    #   - INNER JOIN: une cada fila de compras con su plantilla asociada usando compras.plantilla_id = plantillas.id.
    #   - titularidad: verificación de que el registro pertenece al cliente autenticado en la sesión.
    #   - archivo_word: nombre único del archivo .docx guardado en el almacén privado.
    # ───────────────────────────────────────────────────────────
    @classmethod
    def obtener_compra_para_descarga(cls, id_compra, usuario_id):
        es_valido, id_entero = cls.validar_id_compra(id_compra)
        if not es_valido:
            return False, cls.ID_INVALIDO

        from database.conexion import obtener_conexion

        consulta = '''
            SELECT c.id, c.usuario_id, c.resultado, c.nombre_plantilla, p.archivo_word
            FROM compras c
            INNER JOIN plantillas p ON p.id = c.plantilla_id
            WHERE c.id = ? AND c.usuario_id = ?
        '''

        conexion = None
        try:
            conexion = obtener_conexion()
            fila = conexion.execute(consulta, (id_entero, usuario_id)).fetchone()
            if fila is None:
                return False, cls.NO_AUTORIZADA
            if fila['resultado'] != cls.RESULTADO_EXITO:
                return False, cls.NO_EXITOSA
            return True, {
                'id': fila['id'],
                'nombre_plantilla': fila['nombre_plantilla'],
                'archivo_word': fila['archivo_word'],
            }
        except Exception as error_bd:
            print(f"# Error al consultar compra para descarga: {error_bd}")
            return False, cls.ERROR_BD
        finally:
            if conexion is not None:
                conexion.close()
    # <<< FIN ADENDO INCREMENTO MIS COMPRAS

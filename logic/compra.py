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

    # ───────────────────────────────────────────────────────────
    # Elemento:           @staticmethod def verificar_compra_previa(usuario_id, plantilla_id)
    # Comentario técnico: Método estático que ejecuta SELECT 1 FROM compras WHERE usuario_id = ? AND plantilla_id = ? LIMIT 1 con parámetros seguros.
    # Función técnica:    Determinar si existe al menos un registro que relacione al Cliente Autenticado con la plantilla seleccionada, sin registrar compras ni alterar la BD (RN11, RN12, RNF12).
    # Rol arquitectónico: Operación de consulta parametrizada en la capa Modelo.
    # Diccionario:
    #   - usuario_id: identificador del usuario obtenido únicamente desde la sesión del servidor (RN11).
    #   - plantilla_id: identificador entero positivo de la plantilla tomado de la URL actual (RN11).
    #   - SELECT 1 ... LIMIT 1: consulta rápida que solo verifica si existe al menos una coincidencia.
    # ───────────────────────────────────────────────────────────
    @staticmethod
    def verificar_compra_previa(usuario_id, plantilla_id):
        from database.conexion import obtener_conexion
        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute(
                "SELECT 1 FROM compras WHERE usuario_id = ? AND plantilla_id = ? LIMIT 1",
                (usuario_id, plantilla_id),
            )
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

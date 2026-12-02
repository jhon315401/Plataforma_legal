# ==========================================================
# ARCHIVO:      recuperacion.py
# FUNCION:      Modelo y logica de negocio para Recuperar
#               Contrasena (CU-003) con integracion SMTP
# PROYECTO:     PMV Plataforma Legal - SENA ADSO
# VERSION:      1.0 (Incremento 4)
# ==========================================================

# Importamos sqlite3 para ejecutar consultas y transacciones en la base de datos.
import sqlite3

# Importamos re para validar expresiones regulares (formato de correo y 6 digitos).
import re

# Importamos secrets para generar codigos aleatorios de 6 digitos criptograficamente seguros (RNF06).
import secrets

# Importamos datetime y timedelta para calcular fechas de creacion y expiracion (+15 minutos) en servidor (RNF12).
from datetime import datetime, timedelta

# Importamos smtplib y EmailMessage para el envio real del correo a traves del Servidor SMTP (RF07).
import smtplib
from email.message import EmailMessage

# Importamos las funciones de hash de Werkzeug para comparar y cifrar la nueva contrasena (RNF17 / RNF18).
from werkzeug.security import generate_password_hash, check_password_hash


class RecuperacionContrasena:
    """
    Clase de logica de negocio que encapsula todas las reglas de negocio (RN01-RN19)
    y requisitos funcionales (RF01-RF19) del Caso de Uso CU-003: Recuperar contrasena.
    """

    # ───────────────────────────────────────────────────────────
    # Elemento:           def __init__(self)
    # Comentario técnico: Método constructor que inicializa los cinco atributos del objeto RecuperacionContrasena con valores vacíos.
    # Función técnica:    Preparar en memoria los datos del proceso de recuperación (id_usuario, correo_electronico, codigo_ingresado, nueva_contrasena y confirmar_contrasena).
    # Rol arquitectónico: Inicializador de la clase Modelo para el caso de uso CU-003.
    # Diccionario:
    #   - __init__: método especial de Python que se ejecuta al crear un objeto de la clase.
    #   - self: referencia al objeto actual que se está creando o usando.
    #   - None: valor que representa ausencia de dato inicial.
    # ───────────────────────────────────────────────────────────
    def __init__(self):
        # Atributos del usuario y del proceso de recuperacion
        self.id_usuario = None
        self.correo_electronico = ""
        self.codigo_ingresado = ""
        self.nueva_contrasena = ""
        self.confirmar_contrasena = ""

    # ==========================================================
    # SECCION 1: VALIDACION DE CORREO Y EXISTENCIA (RF03, RF04)
    # ==========================================================

    # ───────────────────────────────────────────────────────────
    # Elemento:           def validar_formato_correo_recuperacion(self)
    # Comentario técnico: Limpia espacios extremos del correo y comprueba con una expresión regular que tenga estructura texto@dominio.ext.
    # Función técnica:    Validar en el servidor que el correo escrito no esté vacío y tenga formato válido (RN03, RF03).
    # Rol arquitectónico: Validación de entrada de la Etapa 1 en la capa Modelo.
    # Diccionario:
    #   - strip(): quita espacios sobrantes al inicio y al final del texto.
    #   - re.match(): compara un texto contra un patrón de expresión regular.
    #   - (bool, mensaje): tupla que devuelve True/False y el aviso de error si aplica.
    # ───────────────────────────────────────────────────────────
    def validar_formato_correo_recuperacion(self):
        """
        Paso 5 (RN03 / RF03): Verifica que el campo 'Correo registrado' no este vacio
        y cumpla el formato estandar (texto@dominio.ext).
        Retorna: (bool, mensaje_error)
        """
        correo_limpio = self.correo_electronico.strip()

        if len(correo_limpio) == 0:
            return False, "Ingresa un correo válido"

        patron = r"^[^\s@]+@[^\s@]+\.[^\s@]+$"
        if not re.match(patron, correo_limpio):
            return False, "Ingresa un correo válido"

        return True, None

    # ───────────────────────────────────────────────────────────
    # Elemento:           def buscar_usuario_por_correo(self)
    # Comentario técnico: Consulta la tabla usuarios comparando el correo en mayúsculas mediante SQL parametrizado (?) y carga id_usuario si existe.
    # Función técnica:    Confirmar en la base de datos que el correo pertenece a un usuario registrado (RN04, RF04).
    # Rol arquitectónico: Consulta de lectura del Modelo contra SQLite.
    # Diccionario:
    #   - UPPER(): función SQL que convierte un texto a mayúsculas para comparar sin distinguir caso.
    #   - fetchone(): devuelve la primera fila encontrada o None si no hay coincidencia.
    #   - finally: bloque que cierra la conexión siempre, haya o no error.
    # ───────────────────────────────────────────────────────────
    def buscar_usuario_por_correo(self):
        """
        Paso 6 (RN04 / RF04): Consulta en la base de datos si existe un usuario
        registrado con el correo electronico ingresado (sin distinguir mayusculas/minusculas).
        Si existe, carga self.id_usuario y el correo normalizado.
        Retorna: True si existe, False en caso contrario.
        """
        from database.conexion import obtener_conexion

        conexion = obtener_conexion()
        existe = False

        try:
            cursor = conexion.cursor()
            cursor.execute(
                'SELECT id, correo_electronico FROM usuarios WHERE UPPER(correo_electronico) = UPPER(?)',
                (self.correo_electronico.strip(),)
            )
            resultado = cursor.fetchone()

            if resultado:
                self.id_usuario = resultado['id']
                self.correo_electronico = resultado['correo_electronico']
                existe = True

        except sqlite3.Error as error_db:
            print(f'# Error al buscar usuario por correo en recuperacion: {error_db}')

        finally:
            conexion.close()

        return existe

    # ==========================================================
    # SECCION 2: GESTION DE CODIGOS Y ENVIO SMTP (RF02, RF05-RF07)
    # ==========================================================

    # ───────────────────────────────────────────────────────────
    # Elemento:           def invalidar_codigos_anteriores(self)
    # Comentario técnico: Ejecuta un UPDATE parametrizado que pone activo = 0 en los códigos vigentes del usuario en codigo_recuperacion.
    # Función técnica:    Garantizar que nunca existan dos códigos de recuperación activos al mismo tiempo para un mismo usuario (RN02, RN05, RF02, RF05).
    # Rol arquitectónico: Regla de integridad y seguridad de códigos en la capa Modelo.
    # Diccionario:
    #   - UPDATE: orden SQL que modifica filas existentes de una tabla.
    #   - commit(): guarda de forma permanente los cambios en la base de datos.
    # ───────────────────────────────────────────────────────────
    def invalidar_codigos_anteriores(self):
        """
        Paso 7 (RN05 / RF05 / RNF05) y Paso 2.2 (RN02 / RF02 / RNF02):
        Marca como inactivos (activo = 0) todos los codigos de recuperacion
        anteriores del usuario para garantizar que nunca coexistan dos codigos activos.
        """
        if not self.id_usuario:
            return False

        from database.conexion import obtener_conexion

        conexion = obtener_conexion()
        exito = False

        try:
            cursor = conexion.cursor()
            cursor.execute(
                'UPDATE codigo_recuperacion SET activo = 0 WHERE id_usuario = ? AND activo = 1',
                (self.id_usuario,)
            )
            conexion.commit()
            exito = True

        except sqlite3.Error as error_db:
            print(f'# Error al invalidar codigos anteriores: {error_db}')

        finally:
            conexion.close()

        return exito

    # ───────────────────────────────────────────────────────────
    # Elemento:           def generar_y_enviar_codigo(self, correo_destino)
    # Comentario técnico: Invalida códigos previos, genera un código seguro de 6 dígitos con secrets, lo guarda con 15 minutos de vigencia y solicita su envío por SMTP.
    # Función técnica:    Orquestar la emisión del código de verificación y borrar el registro si falla el envío SMTP para no dejar códigos huérfanos (RN05–RN07, RF05–RF07, RNF07).
    # Rol arquitectónico: Operación principal de generación y envío en la capa Modelo.
    # Diccionario:
    #   - secrets.randbelow(): genera números aleatorios seguros para códigos de verificación.
    #   - timedelta(minutes=15): suma 15 minutos a la fecha y hora actuales del servidor.
    #   - SMTP: protocolo estándar para enviar correos electrónicos desde el servidor.
    # ───────────────────────────────────────────────────────────
    def generar_y_enviar_codigo(self, correo_destino):
        """
        Pasos 7, 8, 9 y 10 (RN05, RN06, RN07 / RF05, RF06, RF07 / RNF05, RNF06, RNF07):
        1. Invalida codigos anteriores del usuario (activo = 0).
        2. Genera un codigo aleatorio seguro de 6 digitos.
        3. Guarda el codigo en la tabla codigo_recuperacion con vigencia de 15 minutos,
           usado = 0, intentos_fallidos = 0 y activo = 1.
        4. Solicita al Servidor SMTP el envio del correo («include» Enviar codigo por correo).
        5. Si el envio SMTP falla (Paso 10.1), elimina el codigo recien creado (Paso 10.2 - RNF07)
           para evitar codigos huerfanos.
        Retorna: (bool, mensaje_error)
        """
        from database.conexion import obtener_conexion

        # Paso 7: Invalidar codigos previos del usuario
        self.invalidar_codigos_anteriores()

        # Paso 8: Generar codigo aleatorio criptograficamente seguro de 6 digitos (000000 - 999999)
        codigo_generado = f"{secrets.randbelow(1000000):06d}"

        # Calcular fecha de creacion y fecha de expiracion (+15 minutos) en servidor
        ahora = datetime.now()
        expiracion = ahora + timedelta(minutes=15)
        fecha_creacion_str = ahora.strftime('%Y-%m-%d %H:%M:%S')
        fecha_expiracion_str = expiracion.strftime('%Y-%m-%d %H:%M:%S')

        conexion = obtener_conexion()
        id_codigo_creado = None

        try:
            cursor = conexion.cursor()

            # Paso 9: Guardar el codigo en la base de datos
            cursor.execute(
                '''
                INSERT INTO codigo_recuperacion
                (id_usuario, codigo, fecha_creacion, fecha_expiracion, usado, intentos_fallidos, activo)
                VALUES (?, ?, ?, ?, 0, 0, 1)
                ''',
                (self.id_usuario, codigo_generado, fecha_creacion_str, fecha_expiracion_str)
            )
            id_codigo_creado = cursor.lastrowid
            conexion.commit()

        except sqlite3.Error as error_db:
            print(f'# Error al guardar codigo de recuperacion: {error_db}')
            conexion.close()
            return False, "No se pudo enviar el correo. Verifica tu conexión e intenta de nuevo"

        conexion.close()

        # Paso 10: Solicitar al Servidor SMTP el envio del correo con el codigo
        enviado = self._enviar_correo_smtp(correo_destino, codigo_generado)

        if not enviado:
            # Flujo alterno 10.1 - 10.2 (RNF07 Atomicidad):
            # Eliminar el codigo generado en el paso 9 si falla el servidor SMTP
            if id_codigo_creado is not None:
                self._eliminar_codigo_por_id(id_codigo_creado)

            return False, "No se pudo enviar el correo. Verifica tu conexión e intenta de nuevo"

        return True, None

    # ───────────────────────────────────────────────────────────
    # Elemento:           def _eliminar_codigo_por_id(self, id_codigo)
    # Comentario técnico: Función interna que borra el registro recién insertado en codigo_recuperacion usando su id.
    # Función técnica:    Ejecutar la compensación del paso 10.2 (RNF07) cuando el servidor SMTP rechaza el envío del correo.
    # Rol arquitectónico: Limpieza de registros huérfanos en la capa Modelo.
    # Diccionario:
    #   - guion bajo (_): convención de Python que indica método de uso interno de la clase.
    #   - DELETE FROM ... WHERE id = ?: borra únicamente la fila cuyo id coincide.
    # ───────────────────────────────────────────────────────────
    def _eliminar_codigo_por_id(self, id_codigo):
        """
        Paso 10.2 (RNF07): Elimina fisicamente el registro del codigo recien creado
        cuando el Servidor SMTP rechaza el envio o falla la conexion.
        """
        from database.conexion import obtener_conexion

        conexion = obtener_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute('DELETE FROM codigo_recuperacion WHERE id = ?', (id_codigo,))
            conexion.commit()
        except sqlite3.Error as error_db:
            print(f'# Error al eliminar codigo huerfano: {error_db}')
        finally:
            conexion.close()

    # ───────────────────────────────────────────────────────────
    # Elemento:           def _enviar_correo_smtp(self, correo_destino, codigo)
    # Comentario técnico: Construye un objeto EmailMessage con el código de 6 dígitos, abre conexión TLS con smtplib.SMTP usando database/config.py y envía el mensaje.
    # Función técnica:    Comunicar la aplicación con el actor secundario Servidor SMTP para entregar el código al usuario (RN07, RF07).
    # Rol arquitectónico: Integración externa de correo encapsulada en la capa Modelo.
    # Diccionario:
    #   - EmailMessage: clase estándar de Python para armar asunto, remitente, destinatario y cuerpo de un correo.
    #   - starttls(): activa el cifrado de la conexión antes de enviar credenciales.
    # ───────────────────────────────────────────────────────────
    def _enviar_correo_smtp(self, correo_destino, codigo):
        """
        Caso de Uso incluido: «include» Enviar codigo por correo (Paso 10 / RN07 / RF07).
        Conecta con el Servidor SMTP configurado en database/config.py y envia el codigo
        de verificacion de 6 digitos al correo del usuario.
        """
        from database.config import SMTP_SERVIDOR, SMTP_PUERTO, SMTP_CORREO, SMTP_CONTRASENA

        try:
            mensaje = EmailMessage()
            mensaje['Subject'] = 'Código de recuperación de contraseña - Legalis'
            mensaje['From'] = f'Legalis Soporte <{SMTP_CORREO}>'
            mensaje['To'] = correo_destino

            cuerpo_texto = (
                f"Hola,\n\n"
                f"Has solicitado restablecer tu contraseña en la Plataforma Legalis.\n\n"
                f"Tu código de verificación de 6 dígitos es: {codigo}\n\n"
                f"Este código tiene una vigencia de 15 minutos.\n"
                f"Si no solicitaste este cambio, puedes ignorar este correo.\n\n"
                f"Atentamente,\n"
                f"Equipo de Soporte - Plataforma Legalis"
            )
            mensaje.set_content(cuerpo_texto)

            # Quitamos espacios de la contrasena de aplicacion para la autenticacion SMTP
            contrasena_limpia = SMTP_CONTRASENA.replace(' ', '')

            with smtplib.SMTP(SMTP_SERVIDOR, SMTP_PUERTO, timeout=15) as servidor:
                servidor.ehlo()
                servidor.starttls()
                servidor.ehlo()
                servidor.login(SMTP_CORREO, contrasena_limpia)
                servidor.send_message(mensaje)

            return True

        except Exception as error_smtp:
            print(f'# Error SMTP al enviar codigo de recuperacion: {error_smtp}')
            return False

    # ==========================================================
    # SECCION 3: VERIFICACION DE CODIGO E INTENTOS (RF10-RF13)
    # ==========================================================

    # ───────────────────────────────────────────────────────────
    # Elemento:           def verificar_codigo(self)
    # Comentario técnico: Comprueba formato de 6 dígitos, busca el último código del usuario, valida que no esté usado ni inactivo ni expirado y controla el límite de 3 intentos fallidos.
    # Función técnica:    Autorizar o rechazar el paso a la Etapa 3 (nueva contraseña) devolviendo un diccionario con estado, mensaje y bandera de bloqueo (RN10–RN13, RF10–RF13).
    # Rol arquitectónico: Motor de verificación de códigos de la Etapa 2 en la capa Modelo.
    # Diccionario:
    #   - intentos_fallidos: contador en BD que bloquea el código al llegar a 3 errores.
    #   - fecha_expiracion: marca de tiempo límite (+15 min) verificada con la hora del servidor.
    # ───────────────────────────────────────────────────────────
    def verificar_codigo(self):
        """
        Pasos 14 al 19 (RN10-RN13 / RF10-RF13 / RNF10-RNF13):
        Evalua el codigo digitado por el usuario:
        - Paso 14: Verifica que tenga exactamente 6 digitos numericos (sin descontar intentos si falla).
        - Paso 15: Busca el codigo del usuario en la base de datos.
        - Paso 16: Comprueba que el codigo no este marcado como 'usado'.
        - Paso 17: Comprueba que la fecha/hora actual sea anterior a la fecha de expiracion (15 min).
        - Paso 18: Compara el codigo escrito con el guardado y controla hasta 3 intentos fallidos.
        Retorna un diccionario con:
            {'exito': bool, 'mensaje': str|None, 'bloquear_verificar': bool, 'limpiar_campo': bool}
        """
        from database.conexion import obtener_conexion

        codigo_limpio = self.codigo_ingresado.strip()

        # Paso 14 (RN10 / RF10 / RNF10): Exactamente 6 digitos numericos
        if not re.match(r"^\d{6}$", codigo_limpio):
            return {
                'exito': False,
                'mensaje': "Ingresa el código de 6 dígitos",
                'bloquear_verificar': False,
                'limpiar_campo': False
            }

        conexion = obtener_conexion()

        try:
            cursor = conexion.cursor()

            # Paso 15: Buscar el ultimo codigo generado para el usuario
            cursor.execute(
                '''
                SELECT id, codigo, fecha_expiracion, usado, intentos_fallidos, activo
                FROM codigo_recuperacion
                WHERE id_usuario = ?
                ORDER BY id DESC
                LIMIT 1
                ''',
                (self.id_usuario,)
            )
            registro = cursor.fetchone()

            if not registro:
                return {
                    'exito': False,
                    'mensaje': "El código ha expirado. Solicita uno nuevo",
                    'bloquear_verificar': True,
                    'limpiar_campo': True
                }

            # Paso 16 (RN11 / RF11 / RNF11): Comprobar que no este marcado como "usado"
            if registro['usado'] == 1:
                return {
                    'exito': False,
                    'mensaje': "Este código ya fue utilizado. Solicita uno nuevo",
                    'bloquear_verificar': True,
                    'limpiar_campo': True
                }

            # Si el codigo ya fue inactivado por superar 3 intentos fallidos previamente
            if registro['activo'] == 0 and registro['intentos_fallidos'] >= 3:
                return {
                    'exito': False,
                    'mensaje': "Demasiados intentos fallidos. Solicita un nuevo código",
                    'bloquear_verificar': True,
                    'limpiar_campo': True
                }

            # Si el codigo esta inactivo por otra razon
            if registro['activo'] == 0:
                return {
                    'exito': False,
                    'mensaje': "El código ha expirado. Solicita uno nuevo",
                    'bloquear_verificar': True,
                    'limpiar_campo': True
                }

            # Paso 17 (RN12 / RF12 / RNF12): Comprobar vigencia temporal en el servidor (< 15 min)
            ahora = datetime.now()
            fecha_exp = datetime.strptime(registro['fecha_expiracion'], '%Y-%m-%d %H:%M:%S')

            if ahora >= fecha_exp:
                return {
                    'exito': False,
                    'mensaje': "El código ha expirado. Solicita uno nuevo",
                    'bloquear_verificar': True,
                    'limpiar_campo': True
                }

            # Paso 18 (RN13 / RF13 / RNF13): Comparar el codigo escrito con el guardado en BD
            if codigo_limpio != registro['codigo']:
                # Paso 18.2: Sumar 1 a los intentos fallidos
                nuevos_intentos = registro['intentos_fallidos'] + 1

                if nuevos_intentos < 3:
                    # Paso 18.3: Menor a 3 intentos
                    cursor.execute(
                        'UPDATE codigo_recuperacion SET intentos_fallidos = ? WHERE id = ?',
                        (nuevos_intentos, registro['id'])
                    )
                    conexion.commit()
                    restantes = 3 - nuevos_intentos
                    return {
                        'exito': False,
                        'mensaje': f"Código incorrecto. Te quedan {restantes} intentos",
                        'bloquear_verificar': False,
                        'limpiar_campo': True
                    }
                else:
                    # Paso 18.4: Llega a 3 intentos -> marca activo = 0 y deshabilita "Verificar"
                    cursor.execute(
                        'UPDATE codigo_recuperacion SET intentos_fallidos = ?, activo = 0 WHERE id = ?',
                        (nuevos_intentos, registro['id'])
                    )
                    conexion.commit()
                    return {
                        'exito': False,
                        'mensaje': "Demasiados intentos fallidos. Solicita un nuevo código",
                        'bloquear_verificar': True,
                        'limpiar_campo': True
                    }

            # Paso 19: El codigo coincide y esta vigente
            return {
                'exito': True,
                'mensaje': None,
                'bloquear_verificar': False,
                'limpiar_campo': False
            }

        except sqlite3.Error as error_db:
            print(f'# Error al verificar codigo en BD: {error_db}')
            return {
                'exito': False,
                'mensaje': "Error al verificar el código. Intente nuevamente",
                'bloquear_verificar': False,
                'limpiar_campo': False
            }

        finally:
            conexion.close()

    # ==========================================================
    # SECCION 4: VALIDACION Y ACTUALIZACION DE CONTRASENA (RF15-RF18)
    # ==========================================================

    # ───────────────────────────────────────────────────────────
    # Elemento:           def validar_nueva_contrasena(self)
    # Comentario técnico: Comprueba igualdad entre nueva y confirmación, longitud mínima de 8 caracteres y diferencia frente al hash guardado en usuarios.
    # Función técnica:    Aplicar las reglas RN15, RN16 y RN17 antes de permitir el cambio de contraseña en la base de datos.
    # Rol arquitectónico: Validación de seguridad de la Etapa 3 en la capa Modelo.
    # Diccionario:
    #   - check_password_hash(): función de Werkzeug que compara una contraseña plana contra su hash cifrado.
    #   - hash: representación cifrada irreversible de la contraseña guardada en SQLite.
    # ───────────────────────────────────────────────────────────
    def validar_nueva_contrasena(self):
        """
        Pasos 24, 25 y 26 (RN15, RN16, RN17 / RF15, RF16, RF17 / RNF15, RNF16, RNF17):
        - Paso 24: Verifica que 'Nueva contrasena' y 'Confirmar contrasena' sean identicas.
        - Paso 25: Verifica que la nueva contrasena tenga minimo 8 caracteres.
        - Paso 26: Compara la nueva contrasena con el hash actual en la base de datos.
        Retorna: (bool, mensaje_error)
        """
        from database.conexion import obtener_conexion

        # Paso 24 (RN15 / RF15): Coincidencia exacta entre ambos campos
        if self.nueva_contrasena != self.confirmar_contrasena:
            return False, "Las contraseñas no coinciden"

        # Paso 25 (RN16 / RF16 / RNF16): Longitud minima de 8 caracteres
        if len(self.nueva_contrasena) < 8:
            return False, "La contraseña debe tener mínimo 8 caracteres"

        # Paso 26 (RN17 / RF17 / RNF17): Distinta a la contrasena actual (comparando contra el hash)
        conexion = obtener_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(
                'SELECT contrasena_hash FROM usuarios WHERE id = ?',
                (self.id_usuario,)
            )
            resultado = cursor.fetchone()

            if resultado and check_password_hash(resultado['contrasena_hash'], self.nueva_contrasena):
                return False, "La nueva contraseña debe ser distinta a la actual"

        except sqlite3.Error as error_db:
            print(f'# Error al comparar contrasena actual: {error_db}')
            return False, "Error al validar la contraseña en la base de datos"

        finally:
            conexion.close()

        return True, None

    # ───────────────────────────────────────────────────────────
    # Elemento:           def actualizar_contrasena_transaccion(self)
    # Comentario técnico: Cifra la nueva contraseña con generate_password_hash, actualiza usuarios y marca el código como usado = 1 y activo = 0 dentro de una misma transacción.
    # Función técnica:    Confirmar ambos cambios juntos con commit() o revertirlos con rollback() si ocurre cualquier error de SQLite (RN18, RF18, RNF18, EXC01).
    # Rol arquitectónico: Operación atómica de escritura final del CU-003 en la capa Modelo.
    # Diccionario:
    #   - generate_password_hash(): genera un hash seguro de la nueva contraseña.
    #   - rollback(): deshace los cambios pendientes si falla alguna instrucción de la transacción.
    # ───────────────────────────────────────────────────────────
    def actualizar_contrasena_transaccion(self):
        """
        Pasos 27, 28 y 29 (RN18 / RF18 / RNF18 / EXC01):
        En una transaccion unica:
        1. Cifra la nueva contrasena con generate_password_hash.
        2. Reemplaza la contrasena anterior del usuario en la tabla 'usuarios'.
        3. Marca el codigo activo del usuario como usado = 1 y activo = 0 en 'codigo_recuperacion'.
        Si ocurre algun fallo en la base de datos, ejecuta rollback para mantener atomicidad.
        Retorna: True si la transaccion se completo con exito, False si fallo.
        """
        from database.conexion import obtener_conexion

        # Paso 27: Cifrar la nueva contrasena
        nuevo_hash = generate_password_hash(self.nueva_contrasena)

        conexion = obtener_conexion()
        exito = False

        try:
            cursor = conexion.cursor()

            # Paso 28: Reemplazar la contrasena anterior por la nueva en la tabla usuarios
            cursor.execute(
                'UPDATE usuarios SET contrasena_hash = ? WHERE id = ?',
                (nuevo_hash, self.id_usuario)
            )

            # Paso 29: Marcar el codigo vigente como usado = 1 (verdadero) y activo = 0 (falso)
            cursor.execute(
                '''
                UPDATE codigo_recuperacion
                SET usado = 1, activo = 0
                WHERE id_usuario = ? AND activo = 1
                ''',
                (self.id_usuario,)
            )

            # Confirmar ambos cambios en una sola transaccion atomica (RNF18)
            conexion.commit()
            exito = True

        except sqlite3.Error as error_db:
            # EXC01: Revertir cambios si ocurre cualquier fallo en la base de datos
            conexion.rollback()
            print(f'# Error en transaccion de actualizacion de contrasena (EXC01): {error_db}')

        finally:
            conexion.close()

        return exito

# ==========================================================
# ARCHIVO:      usuario.py
# FUNCION:      Modelo de Usuario con validacion y persistencia
# PROYECTO:     PMV Plataforma Legal - SENA ADSO
# VERSION:      2.1
# ==========================================================
#
#Importamos la libreria "sqlite3" para poder trabajar
#Con base de datos SQLite desde python.
# Esta libreria permite:
    # - Crear conexiones con archivos .db
    # - Ejecutar consultas SQL
    # - Insertar, modificar y consultar datos
    # - Manejar errores relacionados con la base de datos
import sqlite3

# Importamos las funcionaes "generate_password_hash" y "check_password_hash"
# desde el modulo de seguridad de Werkzeug.
# "generate_password_hash" convierte una contraseña en un hash seguro.
# "check_password_hash" compara una contraseña en texto plano.
# contrar un hash ya guardado, sin necesidad de revertir el cifrado.
from werkzeug.security import generate_password_hash, check_password_hash


# Definimos la clase "Usuario".
# Una clase funciona como un molde o plantilla
# Para crear objetos con caracteristicas y comportamientos similares.
# En este caso la clase "Usuario" representa
# la informacion y funcionalidades de un usuario del sistema.
class Usuario:

    # Definimos el metodo especial "__init__"
    # Este método se ejectura automaticamente
    # Cada vez que se crea un nuevo objeto de la clase
    # Su funcion principal es inicializar los atributos del usuario.
    # ───────────────────────────────────────────────────────────
    # Elemento:           def __init__(self)
    # Comentario técnico: Método constructor que inicializa los atributos del objeto Usuario (id, nombre_completo, correo_electronico, contraseñas, aceptación de términos y rol).
    # Función técnica:    Crear en memoria un usuario con valores iniciales seguros antes de validar, registrar o autenticar (CU-01, CU-02).
    # Rol arquitectónico: Inicializador de la clase Modelo Usuario.
    # Diccionario:
    #   - __init__: método especial que corre automáticamente al crear Usuario().
    #   - self: referencia al objeto Usuario actual.
    # ───────────────────────────────────────────────────────────
    def __init__(self):

        # "self" representa el objeto actual que se está creando.
        # Guardamos el nombre completo del usuario.
        # inicialmente se asigna un cadena vacia.
        self.nombre_completo = ""

        # Guardamos el identificador único del usuario.
        # inicaliza en None porque este valor no lo asigna
        # el aprendiz- lo genera automaticamente. la base de datos
        # (AUTOINCREMENT) y solo se conoce después de una consulta.
        self.id = None

        # Guardamos el correo electronico del usuario.
        # Este dato normalmente se utilizara para identificar al usuario en el sistema
        self.correo_electronico = ""

        # Variable utilizada para confirmar
        # que el correo fue escrito correctamente.
        # El usuario debera ingresar nuevamente el correo
        # y luego ambos valores seran comparados.
        self.confirmar_correo = ""

        # Almacenamos temporalmente la constraseña
        # Escrita por el usuario.
        # Se llama "plana" por que aun no ha sido cifrada
        # o convertidad en un hash de seguridad.
        # Despues será transformada en una version segura
        # antes de guardarse en la base de datos.
        self.contrasena_plana = ""

        #  Variable utilizada para confirmar
        # La contraseña ingresada por el usuario.
        # Esto ayuda a reducir errores de escritura durante el registro
        self.confirmar_contrasena =""

        # Guardamos el rol del usuario dentro del sistema.
        # El rol define los permisos y funciones
        # que tendrá el usuario, por ejemplo: ADMINISTRADOR, CLIENTE O EMPLEADO.
        self.rol = ""

        # Variable booleana que indica si el usuario
        # aceptó los terminos y condiciones.
        # "False" significa que aun no los ha aceptado.
        # Mas adelante cambiara a "True" cuando el usuario
        # marque la opcíon correspondiente.
        self.aceptacion_terminos = False

    # __ SECCION 2: VALIDACIONES DE INTEGRIDAD _________________________

    # Explicacion: Verificamos que los datos cumplan las reglas del negocio.

    # Definimos el método "validar_obligatoriedad".
    # Este método verifica que todos los campos
    # obligatorios del formultario hayan sido completados
    # si algun dato falta, la funcion devuelve:
        # - false → indicando que la validacion fallo.
        # - Un mensaje de aleta explicando el problema.
    # ───────────────────────────────────────────────────────────
    # Elemento:           def validar_obligatoriedad (self)
    # Comentario técnico: Comprueba que todos los campos requeridos del formulario de registro tengan contenido y que los términos hayan sido aceptados.
    # Función técnica:    Rechazar registros incompletos antes de consultar o escribir en la base de datos (CU-01).
    # Rol arquitectónico: Regla de obligatoriedad en la capa Modelo.
    # Diccionario:
    #   - obligatoriedad: exigencia de que ningún campo requerido quede vacío.
    #   - bool: devuelve True si todos los datos están completos o False si falta alguno.
    # ───────────────────────────────────────────────────────────
    def validar_obligatoriedad (self):

        # ".strip()" elimina espacios vacios al inicio y al final del texto.
        # Luego "len (...)" cuenta la cantidad de caracteres restantes.
            # Si el resultado es 0, significa que el usuario
            # no escribia nungun nombre valido.
        if len(self.nombre_completo.strip()) == 0:

            #Retornamos
                # - False → indicando que la validacion fallo.
                # - Un mensaje explicando el error encontrado
            return False, "[Alerta] bloqueado: El nombre completo es obligatorio"

        # Verificamos que el correo electronico no este vacio.
        if len(self.correo_electronico.strip()) == 0:

            # Mostramos una alerta si el usuario no ingresó el correo electronico.
            return False, "[ALERTA] Bloquedado: El correo electronico es obligatorio"

        # Verificamos que la contrseañ no este vacia.
        if len(self.confirmar_correo.strip()) == 0 :

            # Mostramos un mensaje indicando que debe confirmar el correo electronico
            return False, "[ALERTA] Bloqueado: Debe confirmar el correo electronico"

        # Verificamos que la contrseña no este vacia.
        if len( self.contrasena_plana.strip()) == 0:

            # Mostramos una alerta indicando que la contraseña es obligatoria
            return False, "[ALERTA] Bloqueado: La constraseña es obligatoria"

        # Verificamos que el usuario haya confirmado la contraseña.
        if len(self.confirmar_contrasena.strip()) == 0:

            # Mostramos una alerta si no se confirmo la contrasela
            return False, "[ALERTA] Bloqueado: Debe confirmar la contraseña"

        # Verificamos si el usuario aceptó
        # los terminos y condiciones.
        # "not" significa "no".
        # Entonces :
            # - Si el valor es False → entra en la condicion.
            # - Si es True → continua normalmente.
        if not self.aceptacion_terminos:

            # Mostramos un mensaje indicando
            # que debe aceptar los terminos antes de continuar
            return False, "[ALERTA] Bloqueado: Debe aceptar los terminos y condiciones."

        # Si todas la validaciones fueron correctas,
        # devolvemos:
            # - True → Indicando que todo esta valido
            # - None → porque no existe ningun mensaje de error.
        return True, None

    # Definimos el metodo "validar_formato_correo"
    # Su funcion es verificar que el correo electronico
    # tenga un formato basico valido
    # En este caso, comprobamos que el texto contenga el simbolo "@"
    # ───────────────────────────────────────────────────────────
    # Elemento:           def validar_formato_correo(self)
    # Comentario técnico: Revisa que el correo electrónico ingresado incluya el símbolo "@".
    # Función técnica:    Verificar el formato básico del correo electrónico en el registro de clientes (CU-01).
    # Rol arquitectónico: Validación de formato en la capa Modelo.
    # Diccionario:
    #   - @ (arroba): carácter obligatorio que separa el usuario del dominio en un correo electrónico.
    # ───────────────────────────────────────────────────────────
    def validar_formato_correo(self):

        # Promero verificamos que el campo
        # "correo_electronico" tenga algun contenido.
        # Luego comprobamos que el simbolo "@"
        # Este presente dentro del correo
            # "not in" significa: "no se encuentra dentro de".
        if self.correo_electronico and '@' not in self.correo_electronico:

            #si el correo no contiene "@", devolvemos:
                # - False → indicando que la validacion fallo
                # - Un mensaje esplicando el erro
            return False, "[ALERTA]Bloqueado: Ingrse un correo electronico valido"

        # Si el correo cumple la validacion, devolvemos:
            # - True → indicando que el formato es valido.
            # - None → porque no existe ningun error.
        return True, None

    #definamos el metodo "validar_coincidencia".
    # Su funcion es comprobar que los datos
    # Ingresados dos veces por el usuario sean exactamente iguales.
    # Esto ayuda a evitar errores de escritura
    # en el correo electronico y la contraseña.
    # ───────────────────────────────────────────────────────────
    # Elemento:           def validar_coincidencia(self)
    # Comentario técnico: Compara el correo principal con su confirmación y la contraseña principal con su confirmación.
    # Función técnica:    Evitar errores de digitación exigiendo coincidencia exacta en ambos pares de campos (CU-01).
    # Rol arquitectónico: Regla de consistencia de entrada en la capa Modelo.
    # Diccionario:
    #   - coincidencia: igualdad exacta carácter por carácter entre dos campos.
    # ───────────────────────────────────────────────────────────
    def validar_coincidencia(self):

        #comparamos el correo principal
        # con el correo de confirmacion
        # "!-" significa "diferente de".
            # Si ambos textos no coinciden, la validacion falla.
        if self.correo_electronico != self.confirmar_correo:

            # Retornamos:
                # - False → Indicando que ocurrio un error
                # - Un mensaje informando que los correos electronicos no coinciden.
            return False, "[ALERTA] Bloqueado: Los correos electronicos no coinciden"

        # Comparamos la contraseña original
        # con la contraseña de confirmacion
        # si los texto son diferentes,
        # significa que el usuario cometío un error al escribirlas.
        if self.contrasena_plana != self.confirmar_contrasena:

            # Mostramos un mensaje indicando que las contraseñas no coinciden.
            return False, "[ALERTA] Bloqueado: Las contraseña no coinciden."

        # Si ambas comparaciones fueron correctas
        # devolvemos:
            # - True → indicando que los datos coinciden.
            # - None → porque no existe ningun error.
        return True, None

    # Definimos el metodo "validar_long_contraseña".
    # Su objetivo es verificar que la contraseña
    # tenga una longituda minima segura.
    # Esto ayuda a mejorar la seguridad del sistema,
    # evitando contraseñas demasiado cortas y faciles de adivinar.
    # ───────────────────────────────────────────────────────────
    # Elemento:           def validar_long_contrasena(self)
    # Comentario técnico: Mide la cantidad de caracteres de self.contrasena_plana y comprueba que sea al menos 8.
    # Función técnica:    Exigir una longitud mínima segura de 8 caracteres para la contraseña del cliente (CU-01).
    # Rol arquitectónico: Regla de seguridad de contraseñas en la capa Modelo.
    # Diccionario:
    #   - len(): función de Python que cuenta la cantidad de caracteres de un texto.
    # ───────────────────────────────────────────────────────────
    def validar_long_contrasena(self):

        #"len()" cuenta la cantidad de caracteres
        # que tiene la contraseña ingresada.
        # si la longitud es menor a 8, la validacion falla.
        if len(self.contrasena_plana) < 8 :

            # Retornamos:
                # - False → indicando que la contraseña no cumple
                #   el requisito minimo de seguridad.
                # - Un mensaje explicando el problema encontrado.
            return False, "[ALERTA] Bloqueado: La contraseña debe tener al menos 8 caracteres"

        # si la contraseña tiene 8 o mas caracteres
        # devolvemos:
            # - True → indicando que la validacion fue exitosa.
            # - None → porque no existe ningun error.
        return True, None

    # -- SECCION 3: INTERACCION CON BASE DE DATOS ----------------------------

    # Definimos el metodo "validar_unicidad_correo".
    # Su funcion es verificar si el correo electronico
    # ya se encuentra registrado en la base de datos.
    # Esto evita que existan usuarios duplicados con el mismo correo.
    # ───────────────────────────────────────────────────────────
    # Elemento:           def validar_unicidad_correo(self)
    # Comentario técnico: Consulta la tabla usuarios con SQL parametrizado (?) para saber si el correo ya existe registrado.
    # Función técnica:    Devolver True si el correo ya existe en la base de datos y False si está libre (CU-01, CU-02).
    # Rol arquitectónico: Verificación de unicidad en la capa Modelo contra SQLite.
    # Diccionario:
    #   - unicidad: regla que impide registrar dos usuarios con el mismo correo electrónico.
    #   - SQL parametrizado (?): consulta segura que separa el valor de la instrucción SQL.
    # ───────────────────────────────────────────────────────────
    def validar_unicidad_correo(self) :

        # Importamos la funcion "obtener_conexion"
        # desde el modulo de conexion.
        # Esta funcion se encarga de crear 
        # la conexion con la base de datos SQLite.
        # La importacion se realiza dentro del método
        # para evitar problemas de importacion circular.
        from database.conexion import obtener_conexion

        # Creamos una conexion activa con la base de datos.
        conexion = obtener_conexion()

        # Inicializamos la variable "existe" en False
        # Esto significa que, por defecto,
        # Asumimos que el correo No esta registrado.
        # Más adelante cambiara a True
        # si encontramos el correo en la base de datos.
        existe = False

        # inciamos un bloque "try"
        # para ejecutar operaciones de base de datos
        # y poder manejar posibles errores.
        try:

            # Creamos un cursor.
            # El cursor es el objeto que permite.
            # Ejecutar instrucciones SQL dentro de la base de datos.
            # Si la conexion es el puente que te une a la base de datos, el cursor es el
            # vehiculo que viaja por ese puente para llevar y traer la informacion.
            cursor = conexion.cursor()

            # Ejecutamos una consulta SQL
            # para buscar un usuario con el mismo correo electronico.
            # "SELECT id" busca unicamente el identificador del usuario.
            # El signo "?" funciona como un marcador de posicion dentro de la consulata SQL.
            # En lugar de escribir directamente el valor del correo
            # dentro del texto SQL, lo enviamos por seprarado
            # como un parametro seguro.
            # Python reemplaza automaticamente el "?"
            # por el valor de "self.correo_electronico" al ejecutra la consulta.
            # Esto es importante porque:
                # - Evita errores de escritura en consultas SQL.
                # - Protege la base de datos contra ataques de inyeccion SQL.
            cursor.execute('SELECT id FROM usuarios WHERE correo_electronico = ?', (self.correo_electronico,))

            # " fetchone ()" obtiene el primer resultado encontrado de la consulta SQL.
            # Si no existe ningun registro, el resultado sera None.
            resultado = cursor.fetchone()

            # Verificamos si la consulta encontró
            # algun usuario con ese correo.
            # Si "resultado" contiene informacion,
            # significa que el correo ya existe.
            if resultado:

                #Cambiamos la variable "existe" a True
                # Para inficar que el correo ya esta registrado.
                existe = True

        # Capturamos cualquier error relacionado
        # Con SQLite para evitar que el programa falle.
        except sqlite3.Error as error_db:

            # Mostratmos un mensaje de error en consola
            # si ocurre un problema durante la consulta SQL.
            # La "f" antes de las comillas indica que estamos usando una f-string
            # (cadena formateada de Python).
            # Esto permite insertar variables directamente
            # dentro del texto usando llaves ( ).
            # En este caso:
                # "{error_db}" será reemplazado automaticamente por el detalle real del error ocurrido.
                # Ejemplo: Error al identificar correo: no such table: usuarios
            print(f'# Error al verificar correo: {error_db}')

        # El bloque "finally" se ejecuta siempre, exista o no un error.
        # Aqui cerramos la conexion con la base de datos para liberar recursos del sistema.
        finally:

            # Cerramos la conexion activa con la base de datos.
            conexion.close ()

        # Devolvemos el valor de la variable "existe"
            # - True  → el correo ya esta registrado.
            # - False → el correo todavia no existe.
        return existe

    # Definamos el metodo "registrar_usuario".
    # Su funcion es guardar un nuevo usuario en la base de datos SQLite.
    # Aqui tambien se aplican medidas de seguridad, como el cifrado de la contraseña
    # ───────────────────────────────────────────────────────────
    # Elemento:           def registrar_usuario(self)
    # Comentario técnico: Genera el hash seguro de la contraseña con Werkzeug e inserta el nuevo usuario en la tabla usuarios mediante INSERT parametrizado.
    # Función técnica:    Guardar al cliente (o administrador inicial) de forma permanente en SQLite devolviendo True si tuvo éxito o False si falló (CU-01).
    # Rol arquitectónico: Operación de escritura principal de usuarios en la capa Modelo.
    # Diccionario:
    #   - hash: versión cifrada e irreversible de la contraseña que se almacena en lugar del texto plano.
    #   - INSERT INTO: orden SQL que agrega una fila nueva en una tabla.
    # ───────────────────────────────────────────────────────────
    def registrar_usuario(self):

        # Importamos la funcion "obtener_conexion"
        # para crear la conexion con la base de datos.
        # La importacion se hace dentro del metodo para evitar importacion circulares.
        from database.conexion import obtener_conexion

        # Convertimos la constraseña escrita por el usuario en una hash_seguro.
        # Un hash es una version cifrada e irreversible de la contraseña original
        # Esto protege la informacion del usuario, ya que nunca se guarda la contraseña real
        # En la base de datos.
        hash_seguro = generate_password_hash(self.contrasena_plana)

        # Convertimos el valor de aceptacion de terminos
        # a 1 (verdadero) para almacenarlo en SQLite.
        # En muchas vases de datos:
            # - 1 representa True
            # - 0 representa False
        self.aceptacion_terminos = 1

        # Creamos una conexion activa con la base de datos.
        conexion = obtener_conexion()

        # Inicializamos la variable "Exito" en False.
        # Esto significa que, inicialmente, asumimos que el registro aun no fue exitoso.
        # Mas adelante cambiara a True si el usuario se guarda correctamente.
        exito = False

        # iniciamos un bloque "try" para manejar posibles errores
        # durante el proceso de insercion.
        try:

            # Creamos un cursor para ejecutar instrucciones SQL.
            cursor = conexion.cursor()

            # "cursor.execute ()" se utiliza para enviar
            # instrucciones SQL a la base de dtaos.
            # En este caso estamos ejecutando una consulta
            # de tipo "INSERT INTO", cuya funcion es agregar un nuevo registro en la tabla "usuarios"

            # Escribimos la instruccion SQL entre comillas triples (''' ''').
            # Las comillas triples permiten escribir consultas largas.
            # en varias lineas para que el codigo sea mas organizado y facil de leer.

            # "VALUES" indica los datos seran almacenados en cada columna de la tabal.
            # Los signos "?" funcionan como marcadores de posicion.
            # Python reemplazara automaticamente cada "?" por los valores enviados mas abajo
            # El valor 'ACTIVO' esta escrito directamente,
            # por lo que todos los usuarios nuevos
            # se registraran inicialmente con ese estado.
            
            # Aqui enviamos la informacion real que reemplazara cada marcador "?"
            # El orden de los datos debe coincidir exactamente
            # con el orden de las columnas y los signos "?"

            # Relacion entre cada "?" y los datos enviados:
                # Primer  ? → self.nombre_completo
                # segundo ? → selg.correo_electronico
                # Tercer  ? → hash_seguro
                # Cuarto  ? → self.rol
                # Quinto  ? → self.aceptacion_terminos
            # Esto permite inserttar los datos de manera segura
            # y organizada en la base de datos.
            cursor.execute ('''
                INSERT INTO usuarios (nombre_completo, correo_electronico,
                contrasena_hash, rol, estado, aceptacion_terminos)
                VALUES (?,?,?,?, 'ACTIVO', ?)''',
                (self.nombre_completo, self.correo_electronico, hash_seguro, self.rol , self.aceptacion_terminos))

            # Guardamos premanetemente los cambios
            # Realizados en la base de datos.
            # Sin "commit()", el nueo usuario no quedaria almacendao.
            conexion.commit ()

            #indicamos que el registro del usuario fue exitoso.
            exito = True

        # Capturamos cualquier error relacionado con SQLite durante el proceso de insercion.
        except sqlite3.Error as error_db:

            # Mostramos en consola el detalle del error ocurrido.
            # La f-string permite insertar automaticamente
            # El contenido de la variable "error_db" dentro del mensaje.
            print(f'# Error al insertar usuario: {error_db}')

        #El bloque "finally" se ejecuta siempre, ocurra o no un error.
        # Aqui cerramos la conexion para liberar recursos.
        finally:

            # Cerramos la conexion activa con la base de datos.
            conexion.close ()

        # Devolvemos el valor de la variable "exito"
            # - True → el usuario fue registrado correctamente.
            # - False → ocurrio un error durante el registro.
        return exito

    # Definimos el método "validar_campos_ingreso".
    # Su función es verificar que el Cliente haya escrito
    # tanto el Correo electrónico como la Contraseña
    # antes de continuar con el proceso de inicio de sesión. ESTUDIAR
    # ───────────────────────────────────────────────────────────
    # Elemento:           def validar_campos_ingreso(self)
    # Comentario técnico: Comprueba que el correo electrónico y la contraseña de inicio de sesión no estén vacíos.
    # Función técnica:    Rechazar intentos de ingreso con campos en blanco antes de consultar la base de datos (CU-02).
    # Rol arquitectónico: Validación inicial de autenticación en la capa Modelo.
    # Diccionario:
    #   - autenticación: proceso de comprobar la identidad de un usuario mediante correo y contraseña.
    # ───────────────────────────────────────────────────────────
    def validar_campos_ingreso(self):

        # Verificamos que el campo "correo_electronico" no esté vacio,
        # "strip()" elimina espacios en blanco al inicio y al final,
        # para que un usuario no engañe la validación escribiendo solo espacios.
        if len(self.correo_electronico.strip()) == 0 :

            # Si está vacio, devolvemos:
            #   - False → la validación falló.
            #   - Un mensaje explicando el error.
            return False, "[ALERTA] Bloqueado: El correo electronico es obligatorio"

        # Verificamos que el campo "contrasena_plana" no este vacio.
        if len(self.contrasena_plana.strip()) == 0:

            # Si está vacia, devolvemos el mismo tipo de respuesta.
            return False, "[ALERTA] Bloqueado: la contraseña es obligatoria"

        # Si ambos campos tienen contenido, devolvemos:
        #   - True → la validación fue exitosa.
        #   - None → no existe ningún mensaje de error.
        return True, None

    # Definimos el método "validar_contrasena".
    # Su función es comparar la contraseña que el Cliente escribió
    # en el formulario contra el hash guardado en la base de datos.
    # ───────────────────────────────────────────────────────────
    # Elemento:           def validar_contrasena(self)
    # Comentario técnico: Busca el contrasena_hash del usuario en SQLite y lo compara con self.contrasena_plana usando check_password_hash().
    # Función técnica:    Verificar si la contraseña escrita coincide con el hash almacenado sin descifrarla (CU-02).
    # Rol arquitectónico: Comprobación criptográfica de credenciales en la capa Modelo.
    # Diccionario:
    #   - check_password_hash(): función de Werkzeug que verifica si un texto plano corresponde a un hash guardado.
    # ───────────────────────────────────────────────────────────
    def validar_contrasena(self):

        # Importamos la funcion "obtener_conexion" dentro del metodo
        # para evitar problemas de importacion circular.
        from database.conexion import obtener_conexion

        # Creamos una conexion activa con la base de datos.
        conexion = obtener_conexion()

        # Inicializamos la variabale "coincide" en False.
        # Por defecto asumimos que la contraseña NO coincide.
        coincide = False

        # Inicializamos un bloque "try" para manejar posibles errores.
        try:

            # Creamos un cursor para ejecutar instrucciones SQL.
            cursor = conexion.cursor()

            # Consultamos el hash guardado para el correo insgresado.
            cursor.execute('SELECT contrasena_hash FROM usuarios WHERE correo_electronico = ?',(self.correo_electronico,))

            # Obtenemos el primer resultado de la consulta.
            resultado= cursor.fetchone()

            # Si se encontró un registro con ese correo...
            if resultado:

                # Extraemos el hash guardado del resultado.
                hash_guardado = resultado ['contrasena_hash']

                # "check_password_hash" compara el hash guardado
                # contra la contraseña en texto plano escrita por el Cliente.
                # Nunca se descifra el hash: se vuelve a cifrar la contraseña
                # ingresada y se comparan ambos resultados.
                if check_password_hash(hash_guardado, self.contrasena_plana):

                    # Si coinciden, cambiamos la variable a True.
                    coincide = True

        # Capturamos cualquier error relacionado con SQLite.
        except sqlite3.Error as error_db:

            # Mostramos el detalle del error en consola.
            print(f'# Error al validar contraseña: {error_db}')

        # El bloque "finally" se ejecuta siempre, ocurra o no un error.
        finally:

            # Cerramos la conexión activa con la base de datos.
            conexion.close ()

        # Devolvemos el valor de la variable "coincide".
        #   - True  → la contraseña ingresada es correcta.
        #   - False → la contraseña ingresada es incorrecta.
        return coincide

    # Definimos el método "verificar_estado_cuenta".
    # Su función es consultar si la cuenta del Cliente
    # se encuentra en estado "ACTIVO" en la base de datos.
    # ───────────────────────────────────────────────────────────
    # Elemento:           def verificar_estado_cuenta(self)
    # Comentario técnico: Consulta la columna estado del usuario en SQLite y comprueba si es igual a 'ACTIVO'.
    # Función técnica:    Permitir el acceso únicamente a cuentas activas y bloquear cuentas inactivas (CU-02).
    # Rol arquitectónico: Control de estado de cuenta en la capa Modelo.
    # Diccionario:
    #   - ACTIVO: estado que autoriza al usuario a iniciar sesión en la plataforma.
    # ───────────────────────────────────────────────────────────
    def verificar_estado_cuenta(self):

        # Importamos la función "obtener_conexion":
        from database.conexion import obtener_conexion

        # Creamos una conexion activa con la base de datos
        conexion = obtener_conexion()

        # Inicializamos la variable "activa" en False.
        # Por defecto asumimos que la cuenta NO está activa.
        activa = False

        # Iniciamos un bloque "try" para manejar posibles errores.
        try:

            # Creamos un cursor para ejecutar instrucciones SQL
            cursor = conexion.cursor ()

            # Consultamos el estado guardado para el correo ingresado.
            cursor.execute('SELECT estado FROM usuarios WHERE correo_electronico = ?',
                            (self.correo_electronico,))

            # Obtenemos el primer resultado de la consulta
            resultado = cursor.fetchone ()

            # Si se encontró un registro y su estado es "ACTIVO"...
            if resultado and resultado ['estado'] == 'ACTIVO':

                # Cambiamos la variable a True.
                activa = True

        # Capturamos cualquier error relacionado con SQLite.
        except sqlite3.Error as error_db:

            # Mostramos el detalle del error en consola.
            print(f'# Error al verificar estado de la cuenta: {error_db}')

        # El bloque "finally" se ejecuta siempre, ocurra o no un error.
        finally:

            # Cerramos la conexion activa con la base de datos.
            conexion.close ()

        # Devolvemos el valor de la variable "activa"
        #   - True  → la cuenta está activa y puede acceder.
        #   - False → la cuenta está inactiva y se bloquea el acceso.
        return activa

    # Definimos el método "cargar_perfil".
    # Su función es consultar la base de datos y cargar en el
    # objeto los datos que el Controlador necesita para crear
    # la sesión: id, nombre_completo y rol.
    # ───────────────────────────────────────────────────────────
    # Elemento:           def cargar_perfil(self)
    # Comentario técnico: Lee id, nombre_completo y rol desde la tabla usuarios y los guarda en los atributos de self.
    # Función técnica:    Entregar al Controlador los datos necesarios para crear la sesión del usuario autenticado (CU-02).
    # Rol arquitectónico: Consulta de perfil de usuario en la capa Modelo.
    # Diccionario:
    #   - perfil: conjunto de datos básicos del usuario (id, nombre y rol) que se guardan en session.
    # ───────────────────────────────────────────────────────────
    def cargar_perfil(self):

        #Importamos la funcion "obtener_conexion".
        from database.conexion import obtener_conexion

        # Creamos una conexion activa con la base de datos.
        conexion =  obtener_conexion ()

        # Iniciamos un bloque "try" para manejar posibles errores.
        try: 

            # Creamos un cursor para ejecutar instrucciones SQL.
            cursor = conexion.cursor ()

            # Consultamos id, nombre_completo y rol para el
            # correo ingresado. En este punto del flujo del
            # Controlador, ya se confirmó que el correo existe,
            # la contraseña coincide y la cuenta está activa.
            cursor.execute(
                'SELECT id, nombre_completo, rol FROM usuarios WHERE correo_electronico = ?',
                (self.correo_electronico,))

            resultado = cursor.fetchone ()

            # Si se encontró el registro, cargamos sus datos
            # directamente en los atributos del objeto.
            if resultado:
                self.id = resultado['id']
                self.nombre_completo= resultado ['nombre_completo']
                self.rol = resultado['rol']

        # Capturamos cualquier error relacionado con SQLite.
        except sqlite3.Error as error_db:

            # Mostramos el detalle del error en consola.
            print(f'# Error al cargar el perfil: {error_db}')

        finally:

            # Cerramos la conexion activa con la base de datos.
            conexion.close()

# ==========================================================
# NOTA PARA EL APRENDIZ: Este modelo es el corazón de la seguridad del usuario.
# Nunca guardamos la contraseña original, siempre el "hash_seguro".
# ==========================================================
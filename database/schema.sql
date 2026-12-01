-- =========================================================
-- ARCHIVO:   schema.sql
-- FUNCION:   Script de creacion de la tabla de usuarios
-- PROYECTO:   PMV Platafomra Legal - SENA ADSO
-- VERSION:   1.0
-- =========================================================

--
-- Elemento: Sentencia de creacion de tabla "usuarios"
--
-- Comentario tecnico:
    --Instriccion que se crea la tabla "usuarios" en la base de datos.
    -- Si la tabla ya exsite, no la vuelve a crear (evitar errores).
--
-- Fucnion tecnica:
    -- Define una estrctura para guardar informacion de usuarios.
    -- Verifica si la tabla existe antes de crearla.
--
--Rol arquitectoníco:
    -- Base de alamacenamiento de datos de usuarios dentro del sistema.
--
--Diccionario:
    -- - CREATE TABLE: comando para crear una tabla
    -- - IG NOT EXISTS: evita crear la tabla si ya esta creada,
    -- - Usuarios: nombre de la tabla donde se guardan los datos.
--
CREATE TABLE IF NOT EXISTS usuarios (

    --
    -- Elemento: Campo"id" de la tabal usuarios.
    --
    -- Comentario técnico:
        --Columna que identifica de forma unica a cada usuario.
        --su valor se genera automaticamente y aumenta con cada nuevo registro
    --
    -- Funcion tecnica:
        -- Asignar un identificar unico a cada regirstro.
        -- Evitar duplicados y permitir busquedas precisas.
    --
    --Rol arquitectonico: Clave principal de la tabla (identificador unico del sistema).
    --
    --Diccionario:
        -- - INTEGER: tipo de dato numérico
        -- - PRIMARY KEY: indica que es el identificador único
        -- - AUTOINCREMENT:  genera automaticamente el siguiente número
    --
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    --
    -- Elemento: Campo " nombre_completo" de la tabla usuarios
    --
    -- Comentario técnico:
        -- Columna que alamacena el nombre completo del usuario en formato texto.
        -- Es un campo obligatorio, no puede quedar vacio.
    --
    --Funcion técnica: Guardar el nombre del usuario para su identificacion dentro del
    --sistema.
    --
    --Rol arquitectonico: Dato basico de identificacion del usuario.
    --
    --Diccionario:
        -- - TEXT: tipo de dato para texto
        -- - NOT NULL: obliga a que el campo tenga un valor
    --
    nombre_completo TEXT NOT NULL,

    --
    -- Elemento: Campo "correo_electronico" de la tabla usuarios.
    -- 
    -- Comentario técnico:
        -- Columna que almacena el correo electrónico del usuario en formato texto.
        -- Es obligatorio y no permite valores repetidos.
    --
    -- Funcion técnica:
        -- Guardar el correo del usuario como dato de contacto y acceso.
        -- Evitar que existan usuarios con el mismo correo.
    --
    -- Rol arquitectonico: Identificador lógico del usuario dentro del sistema (login)
    --
    -- Diccionario:
        -- - TEXT: tipo de dato para texto
        -- - NOT NULL: obliga a que el campo tenga un valor
        -- - UNIQUE: no permite valores duplicados
    correo_electronico TEXT NOT NULL UNIQUE,

    --
    -- Elemento: Campo "contraseña_hash" de la tabla usuarios.
    --
    -- Comentario técnico:
        -- Columna que almacena la contraseña del usuarios.
        -- Es un campo obligatorio.
    --
    -- Funcion técnica:
        -- Guardar de forma segura la contraseña del usuario.
        -- Permitir validar el acceso sin guardar la constraseña original.
    --
    -- Rol arquitecnico: Mecanismo de autenticacion del sistema.
    --
    -- Diccionario:
        -- - TEXT: tipo de dato para texto
        -- - NOT NULL: obliga a que el campo tenga un valor
        -- - hash: resultado de transformar la constraseña en una valor irreconocible
    --
    contrasena_hash TEXT NOT NULL,
    
    --
    -- Elemento: Campo "rol" de la tabla usuarios
    --
    -- Comentario técnico:
        -- Columna que indica el tipo de usuario dentro del sistema.
        -- Es obligatoria y , si no se especifica, toma por defecto el valor "Cliente"
    --
    -- Funcion técnica: Definir que tipo de usuario es y que puede  hacer dentro del sistema.
    -- 
    -- Rol arquitecnico: Control de acceso y permisos (define niveles dentro del sistema).
    --
    -- Diccionario:
        -- - TEXT: tipo de dato para texto
        -- - NOT NULL: obliga a que el campo tenga un valor
        -- - DEFAULT: asigna un valor automatico si no se envia uno
        -- - Cliente: rol basico por defecto
    --
    rol TEXT NOT NULL DEFAULT 'Cliente',

    -- 
    -- Elemento: Campo "estado" de la tabla usuarios
    --
    -- Comentario técnico:
        -- Columna que indica la situacion actual del usuario dentro del sistema.
        -- Es obligatoria y , por defecto, se asigna como "Activo".
    --
    -- Funcion técnica: Permitir activar o desactivar usuarios sin eliminarlos de la base de -- datos.
    -- 
    -- rol arquitectonico: Control de disponibilidad del usuario en el sistema.
    --
    -- Diccionario:
        -- - TEXT: tipo de dato para texto
        -- - NOT NULL: obliga a que el campo tenga un valor 
        -- - DEFAULT: asigna un valor automatico si no se envia uno
        -- - Activo: Usuario habilitado para usar el sistema
    --
    estado TEXT NOT NULL DEFAULT 'Activo',

    --
    -- Elemento:
    -- Campo "aceptacion_ terminos" de la tabla usuarios.
    -- 
    -- Comentario técnico:
        -- Columna que indica si el usuario aceptó los términos y condiciones.
        -- Se guarda como un valor numerico (0 = no , 1 = si)
        -- Es un campo obligatorio.
    --
    -- Funcion técnica: Registrar si el usuario dio su aceptacion antes de usar el sistema.
    --
    -- Rol arquitectonico: Control de cumplimiento (verifica que el usuario aceptó)
    -- condiciones antes de accedder.
    --
    -- Diccionario:
        -- - INTEGER: tipo de dato numérico
        -- - NOT NULL: obliga a que el campo tenga un valor
        -- - 0: no acepto
        -- - 1: acepto
    --
    aceptacion_terminos INTEGER NOT NULL

--
-- Elemento: Cierre de la sentencia de creacion de tabla
-- 
-- Comentario tecnico: indica el final de la definicion de la tabla en la base de datos.
--
-- Funcion técnica: Finalizar correctamente la instruccion Crate TABLE para que sea
-- ejecutrada sin errores.
--
-- Rol arquitectonico: Delimitador de la estructura de la tabla dentro del sistema.
--
-- Diccionario:
    -- - ): cierra deinicion de columnas
    -- - ;: finaliza la instruccion de SQL
--
);

-- =========================================================
-- INCREMENTO 4 (CU-003): TABLA "codigo_recuperacion"
-- FUNCION: Almacenar los codigos temporales de 6 digitos
--          para el restablecimiento de contrasena.
-- =========================================================
CREATE TABLE IF NOT EXISTS codigo_recuperacion (

    -- Identificador unico del registro de codigo (PK)
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    -- Identificador del usuario propietario del codigo (FK -> usuarios.id)
    id_usuario INTEGER NOT NULL,

    -- Codigo aleatorio de 6 digitos numericos (RN06 / RF06)
    codigo TEXT NOT NULL,

    -- Fecha y hora exacta de generacion del codigo (formato ISO YYYY-MM-DD HH:MM:SS)
    fecha_creacion TEXT NOT NULL,

    -- Fecha y hora limite de vigencia (fecha_creacion + 15 minutos) (RN06 / RN12)
    fecha_expiracion TEXT NOT NULL,

    -- Estado de uso del codigo: 0 = falso (no usado), 1 = verdadero (usado) (RN11)
    usado INTEGER NOT NULL DEFAULT 0,

    -- Contador de intentos fallidos de verificacion (maximo 3) (RN13)
    intentos_fallidos INTEGER NOT NULL DEFAULT 0,

    -- Estado de vigencia del codigo: 0 = falso (inactivo), 1 = verdadero (activo) (RN05)
    activo INTEGER NOT NULL DEFAULT 1,

    -- Relacion de clave foranea con la tabla usuarios
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id)
);


-- ═══════════════════════════════════════════════════════════
-- ARCHIVO:    schema.sql
-- FUNCIÓN:    Script de creación de las tablas "usuarios" y "plantillas"
-- PROYECTO:   PMV Plataforma Legalis — SENA ADSO
-- VERSIÓN:    1.1 (Incremento 4 y comentarios en lenguaje sencillo)
-- ═══════════════════════════════════════════════════════════
--
-- ¿Qué hace este archivo?
-- Es el "plano" de la base de datos. Cuando la aplicación arranca, conexion.py
-- lee este archivo y ejecuta las órdenes que contiene para crear las tablas.
-- Como cada tabla usa IF NOT EXISTS, se puede ejecutar muchas veces sin error:
-- si la tabla ya existe, no se toca ni se borran sus datos.
--
-- Cuidado con esto:
-- IF NOT EXISTS solo evita crear una tabla que ya existe; NO la modifica. Si el archivo
-- plataforma_legal.db ya existe con una versión anterior de una tabla, los cambios que se
-- escriban aquí (una columna nueva, por ejemplo) no se aplican a esa tabla. Para que se
-- apliquen hay que migrar la tabla (cambiar su estructura conservando los datos) o borrar el
-- archivo .db y dejar que se cree de nuevo (en ese caso se pierden los datos guardados).
--
-- Palabras que se repiten en este archivo:
--   - SQL: lenguaje con el que se le piden cosas a una base de datos.
--   - tabla: como una hoja de Excel: tiene columnas (los datos) y filas (los registros).
--   - columna (campo): un dato de la tabla. Ejemplo: nombre_completo.
--   - fila (registro): un elemento guardado. Ejemplo: un usuario completo.
--   - tipo de dato: qué clase de dato guarda una columna (TEXT = texto, INTEGER = número entero).
--   - restricción: regla que la base de datos obliga a cumplir.
--   - Los comentarios en SQL empiezan con dos guiones (--). La base de datos los ignora.
-- ═══════════════════════════════════════════════════════════

-- ───────────────────────────────────────────────────────────
-- Elemento:           Sentencia de creación de la tabla "usuarios"
-- Comentario técnico: Crea la tabla "usuarios" si todavía no existe.
-- Función técnica:    Definir dónde y cómo se guardan los datos de las personas que usan el sistema (administradores y clientes).
-- Rol arquitectónico: Base de almacenamiento de los usuarios; es la tabla a la que apunta la tabla "plantillas".
-- Diccionario:
--   - CREATE TABLE: orden SQL que crea una tabla nueva.
--   - IF NOT EXISTS: "solo si no existe"; evita un error cuando la tabla ya fue creada antes.
--   - usuarios: nombre de la tabla.
--   - La lista de columnas va entre paréntesis y separada por comas.
--   - ( ) (paréntesis): agrupan lo que pertenece a una misma orden o definición.
--   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
--   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
--   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
--   - Administrador: usuario con permiso para gestionar el catálogo.
-- ───────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS usuarios (

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "id" de la tabla usuarios
    -- Comentario técnico: Número que identifica de forma única a cada usuario.
    -- Función técnica:    La base de datos lo pone sola y lo aumenta con cada usuario nuevo (1, 2, 3...); nunca se repite.
    -- Rol arquitectónico: Clave principal de la tabla.
    -- Diccionario:
    --   - INTEGER: tipo de dato número entero (sin decimales).
    --   - PRIMARY KEY: clave principal; identifica a cada fila como una cédula.
    --   - AUTOINCREMENT: la base de datos genera sola el siguiente número.
    --   - , (coma): separa esta definición de la siguiente.
    --   - id: nombre de la columna que se define en esta línea.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    --   - clave principal: dato que identifica a cada elemento guardado sin repetirse.
    -- ───────────────────────────────────────────────────────────
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "nombre_completo" de la tabla usuarios
    -- Comentario técnico: Texto con el nombre completo del usuario.
    -- Función técnica:    Guardar el nombre con el que se identifica a la persona en el sistema. No se puede dejar vacío.
    -- Rol arquitectónico: Dato básico de identificación del usuario.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor; no se acepta "nada".
    --   - , (coma): separa esta definición de la siguiente.
    --   - nombre_completo: nombre de la columna que se define en esta línea.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    -- ───────────────────────────────────────────────────────────
    nombre_completo TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "correo_electronico" de la tabla usuarios
    -- Comentario técnico: Texto con el correo del usuario; es obligatorio y no se puede repetir.
    -- Función técnica:    Guardar el correo con el que el usuario ingresa y evitar dos cuentas con el mismo correo.
    -- Rol arquitectónico: Identificador del usuario para iniciar sesión.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - UNIQUE: no permite dos filas con el mismo valor en esta columna.
    --   - Observación: UNIQUE distingue mayúsculas de minúsculas ("ana@mail.com" y "ANA@MAIL.COM" serían dos correos distintos). Por eso las rutas de registro e ingreso pasan el correo a MAYÚSCULAS antes de usarlo.
    --   - , (coma): separa esta definición de la siguiente.
    --   - correo_electronico: nombre de la columna que se define en esta línea.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    --   - registro: datos guardados de un solo elemento.
    --   - ruta de registro e ingreso: parte del programa que atiende los formularios de registro y de inicio de sesión.
    -- ───────────────────────────────────────────────────────────
    correo_electronico TEXT NOT NULL UNIQUE,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "contrasena_hash" de la tabla usuarios
    -- Comentario técnico: Texto con el hash de la contraseña; es obligatorio.
    -- Función técnica:    Guardar la contraseña de forma segura: la original nunca se guarda, y aun así se puede comprobar si una contraseña escrita es la correcta.
    -- Rol arquitectónico: Mecanismo de autenticación del sistema.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - hash: texto calculado a partir de la contraseña, del cual no se puede recuperar la original.
    --   - autenticación: comprobar que alguien es quien dice ser.
    --   - , (coma): separa esta definición de la siguiente.
    --   - contrasena_hash: nombre de la columna que se define en esta línea.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    -- ───────────────────────────────────────────────────────────
    contrasena_hash TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "rol" de la tabla usuarios
    -- Comentario técnico: Texto con el tipo de usuario; si no se indica, vale 'CLIENTE'.
    -- Función técnica:    Definir qué puede hacer el usuario: ADMINISTRADOR gestiona el catálogo y CLIENTE usa la plataforma.
    -- Rol arquitectónico: Control de permisos del sistema.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - DEFAULT 'CLIENTE': si al guardar no se envía un rol, la base de datos pone 'CLIENTE'.
    --   - permiso: lo que se le deja hacer a un usuario.
    --   - , (coma): separa esta definición de la siguiente.
    --   - rol: nombre de la columna que se define en esta línea.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - catálogo: conjunto de plantillas que el sistema administra y muestra.
    --   - Administrador: usuario con permiso para gestionar el catálogo.
    -- ───────────────────────────────────────────────────────────
    rol TEXT NOT NULL DEFAULT 'CLIENTE',

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "estado" de la tabla usuarios
    -- Comentario técnico: Texto con la situación del usuario; si no se indica, vale 'ACTIVO'.
    -- Función técnica:    Permitir desactivar a un usuario sin borrarlo de la base de datos.
    -- Rol arquitectónico: Control de disponibilidad del usuario.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - DEFAULT 'ACTIVO': si al guardar no se envía un estado, la base de datos pone 'ACTIVO'.
    --   - ACTIVO: el usuario puede ingresar al sistema.
    --   - , (coma): separa esta definición de la siguiente.
    --   - estado: nombre de la columna que se define en esta línea.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    -- ───────────────────────────────────────────────────────────
    estado TEXT NOT NULL DEFAULT 'ACTIVO',

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "aceptacion_terminos" de la tabla usuarios
    -- Comentario técnico: Número que indica si el usuario aceptó los términos y condiciones: 0 = no, 1 = sí; es obligatorio.
    -- Función técnica:    Dejar constancia de que el usuario aceptó las condiciones antes de usar el sistema. El Modelo Usuario guarda 1 al registrar.
    -- Rol arquitectónico: Control de cumplimiento legal.
    -- Diccionario:
    --   - INTEGER: tipo de dato número entero.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - 0 / 1: forma de guardar "no" y "sí" con números.
    --   - Observación: esta es la última columna; por eso no lleva coma al final.
    --   - aceptacion_terminos: nombre de la columna que se define en esta línea.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
    -- ───────────────────────────────────────────────────────────
    aceptacion_terminos INTEGER NOT NULL

-- ───────────────────────────────────────────────────────────
-- Elemento:           Cierre de la sentencia de creación de la tabla "usuarios"
-- Comentario técnico: El paréntesis ")" cierra la lista de columnas y el punto y coma ";" termina la orden.
-- Función técnica:    Indicarle a la base de datos que la definición de la tabla ya terminó.
-- Rol arquitectónico: Delimitador de la estructura de la tabla.
-- Diccionario:
--   - ): cierra la lista de columnas.
--   - ;: marca el final de una orden SQL; sin él, la base de datos no sabe dónde termina.
--   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
--   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
--   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
--   - columna: cada encabezado de un cuadro de información, como nombre o precio.
-- ───────────────────────────────────────────────────────────
);

-- >>> INICIO ADENDO INCREMENTO 4 — CU-04 Gestionar catálogo

-- ───────────────────────────────────────────────────────────
-- Elemento:           Sentencia de creación de la tabla "plantillas"
-- Comentario técnico: Crea la tabla "plantillas" si todavía no existe.
-- Función técnica:    Definir dónde y cómo se guardan las plantillas jurídicas del catálogo y sus datos.
-- Rol arquitectónico: Base de almacenamiento del catálogo de productos (plantillas Word) que se ofrecen en el sistema.
-- Diccionario:
--   - CREATE TABLE IF NOT EXISTS: crea la tabla solo si no existe.
--   - plantillas: nombre de la tabla.
--   - Observación: esta tabla se relaciona con la tabla "usuarios" por la columna registrado_por.
--   - ( ) (paréntesis): agrupan lo que pertenece a una misma orden o definición.
--   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
--   - columna: cada encabezado de un cuadro de información, como nombre o precio.
--   - catálogo: conjunto de plantillas que el sistema administra y muestra.
-- ───────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS plantillas (

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "id" de la tabla plantillas
    -- Comentario técnico: Número que identifica de forma única a cada plantilla.
    -- Función técnica:    La base de datos lo pone sola y lo aumenta con cada plantilla nueva; sirve para buscar, editar y cambiar el estado.
    -- Rol arquitectónico: Clave principal de la tabla.
    -- Diccionario:
    --   - INTEGER: tipo de dato número entero.
    --   - PRIMARY KEY: clave principal; identifica a cada fila como una cédula.
    --   - AUTOINCREMENT: la base de datos genera sola el siguiente número.
    --   - , (coma): separa esta definición de la siguiente.
    --   - id: nombre de la columna que se define en esta línea.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    --   - clave principal: dato que identifica a cada elemento guardado sin repetirse.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    -- ───────────────────────────────────────────────────────────
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "nombre" de la tabla plantillas
    -- Comentario técnico: Texto con el nombre comercial de la plantilla; es obligatorio.
    -- Función técnica:    Guardar el nombre con el que se identifica y se busca el documento jurídico en el catálogo.
    -- Rol arquitectónico: Dato principal que ve el usuario; forma parte del par único (nombre, versión).
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - , (coma): separa esta definición de la siguiente.
    --   - nombre: nombre de la columna que se define en esta línea.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - catálogo: conjunto de plantillas que el sistema administra y muestra.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    -- ───────────────────────────────────────────────────────────
    nombre TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "version" de la tabla plantillas
    -- Comentario técnico: Texto con la versión del documento legal, por ejemplo '1.0'; es obligatorio.
    -- Función técnica:    Diferenciar las revisiones de una misma plantilla.
    -- Rol arquitectónico: Dato de versionamiento; forma parte del par único (nombre, versión).
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - versionamiento: llevar el control de las ediciones de un documento.
    --   - Observación: el formato número.número (como 1.0) lo revisa el Modelo Plantilla, no la base de datos.
    --   - , (coma): separa esta definición de la siguiente.
    --   - version: nombre de la columna que se define en esta línea.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    -- ───────────────────────────────────────────────────────────
    version TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "descripcion" de la tabla plantillas
    -- Comentario técnico: Texto que explica el contenido y el uso de la plantilla; es obligatorio.
    -- Función técnica:    Informar al cliente para qué sirve el documento antes de comprarlo.
    -- Rol arquitectónico: Dato descriptivo y comercial que se muestra en la pantalla.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - Observación: el largo permitido (20 a 500 caracteres) lo revisa el Modelo Plantilla.
    --   - , (coma): separa esta definición de la siguiente.
    --   - descripcion: nombre de la columna que se define en esta línea.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    -- ───────────────────────────────────────────────────────────
    descripcion TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "categoria" de la tabla plantillas
    -- Comentario técnico: Texto con el área jurídica de la plantilla; es obligatorio.
    -- Función técnica:    Clasificar las plantillas para filtrar el catálogo. Las opciones son: Salud, Educación, Laboral, Pensión, Derecho de petición y Habeas data.
    -- Rol arquitectónico: Dato de clasificación del catálogo.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - Observación: la base de datos no revisa que sea una de las seis opciones; eso lo hace el Modelo Plantilla en el servidor.
    --   - , (coma): separa esta definición de la siguiente.
    --   - categoria: nombre de la columna que se define en esta línea.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
    --   - catálogo: conjunto de plantillas que el sistema administra y muestra.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    --   - servidor: computador donde corre el sistema.
    -- ───────────────────────────────────────────────────────────
    categoria TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "precio" de la tabla plantillas
    -- Comentario técnico: Número entero con el valor de la plantilla en pesos colombianos; es obligatorio y sin decimales.
    -- Función técnica:    Guardar cuánto cuesta la plantilla.
    -- Rol arquitectónico: Dato económico del producto.
    -- Diccionario:
    --   - INTEGER: tipo de dato número entero.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - Observación: que sea mayor que 0 y no pase de 1.000.000 lo revisa el Modelo Plantilla.
    --   - , (coma): separa esta definición de la siguiente.
    --   - precio: nombre de la columna que se define en esta línea.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    -- ───────────────────────────────────────────────────────────
    precio INTEGER NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "estado" de la tabla plantillas
    -- Comentario técnico: Texto con la condición de la plantilla: ACTIVO o INACTIVO; es obligatorio y no tiene valor por defecto.
    -- Función técnica:    Indicar si la plantilla está disponible. El Administrador debe elegirlo siempre de forma explícita.
    -- Rol arquitectónico: Dato del ciclo de vida de la plantilla en el catálogo.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - valor por defecto: dato que la base de datos pondría sola; aquí no hay, a propósito.
    --   - ciclo de vida: las etapas por las que pasa algo; aquí, disponible o no disponible.
    --   - , (coma): separa esta definición de la siguiente.
    --   - estado: nombre de la columna que se define en esta línea.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - catálogo: conjunto de plantillas que el sistema administra y muestra.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    --   - Administrador: usuario con permiso para gestionar el catálogo.
    -- ───────────────────────────────────────────────────────────
    estado TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "archivo_word" de la tabla plantillas
    -- Comentario técnico: Texto con el nombre del archivo Word (.docx) guardado en el almacén privado; es obligatorio.
    -- Función técnica:    Guardar la referencia al documento Word; su entrega a quien compre se define en un incremento posterior. El archivo no está en la base de datos, solo su nombre.
    -- Rol arquitectónico: Vínculo entre el registro y el archivo guardado en el disco del servidor.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - almacén privado: carpeta que el navegador no puede abrir directamente.
    --   - servidor: computador donde corre el sistema.
    --   - , (coma): separa esta definición de la siguiente.
    --   - archivo_word: nombre de la columna que se define en esta línea.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - registro: datos guardados de un solo elemento.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    --   - navegador: programa para ver páginas web, como Chrome o Edge.
    --   - incremento: entrega parcial del proyecto que agrega una parte que funciona.
    -- ───────────────────────────────────────────────────────────
    archivo_word TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "portada" de la tabla plantillas
    -- Comentario técnico: Texto con el nombre de la imagen de portada guardada en la carpeta pública static; es obligatorio.
    -- Función técnica:    Guardar la referencia a la imagen que se ve en el catálogo.
    -- Rol arquitectónico: Vínculo con la imagen visible para los clientes.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - static: carpeta de Flask para archivos que el navegador puede pedir directamente, como imágenes.
    --   - portada: imagen que funciona como carátula de la plantilla.
    --   - , (coma): separa esta definición de la siguiente.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - catálogo: conjunto de plantillas que el sistema administra y muestra.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    --   - navegador: programa para ver páginas web, como Chrome o Edge.
    --   - Flask: herramienta de Python para construir páginas y aplicaciones web.
    -- ───────────────────────────────────────────────────────────
    portada TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "fecha_registro" de la tabla plantillas
    -- Comentario técnico: Texto con la fecha y hora en que se registró la plantilla; la base de datos la pone sola.
    -- Función técnica:    Dejar constancia de cuándo se creó cada plantilla y ordenar el catálogo de la más nueva a la más antigua.
    -- Rol arquitectónico: Dato de auditoría: permite saber cuándo se hizo cada registro.
    -- Diccionario:
    --   - TEXT: tipo de dato texto; en esta tabla la fecha se guarda como texto, por ejemplo '2026-03-15 10:20:00'.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - DEFAULT: valor que la base de datos pone sola si no se envía uno.
    --   - datetime('now','localtime'): función de SQLite que entrega la fecha y la hora actuales del computador.
    --   - auditoría: dejar registro de lo que pasó y cuándo.
    --   - , (coma): separa esta definición de la siguiente.
    --   - ( ) (paréntesis): agrupan lo que pertenece a una misma orden o definición.
    --   - fecha_registro: nombre de la columna que se define en esta línea.
    --   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - registro: datos guardados de un solo elemento.
    --   - catálogo: conjunto de plantillas que el sistema administra y muestra.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    -- ───────────────────────────────────────────────────────────
    fecha_registro TEXT NOT NULL DEFAULT (datetime('now','localtime')),

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "registrado_por" de la tabla plantillas
    -- Comentario técnico: Número con el id del usuario Administrador que creó la plantilla; es obligatorio.
    -- Función técnica:    Saber quién registró cada plantilla.
    -- Rol arquitectónico: Dato de trazabilidad; se enlaza con la tabla usuarios mediante la clave foránea de más abajo.
    -- Diccionario:
    --   - INTEGER: tipo de dato número entero.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - trazabilidad: poder rastrear quién hizo qué.
    --   - , (coma): separa esta definición de la siguiente.
    --   - registrado_por: nombre de la columna que se define en esta línea.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - clave foránea: dato que apunta a un elemento guardado en otro cuadro de información.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    --   - Administrador: usuario con permiso para gestionar el catálogo.
    -- ───────────────────────────────────────────────────────────
    registrado_por INTEGER NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Restricción UNIQUE (nombre COLLATE NOCASE, version COLLATE NOCASE)
    -- Comentario técnico: Regla de la tabla que impide repetir la combinación de nombre y versión, sin distinguir mayúsculas de minúsculas.
    -- Función técnica:    Evitar que existan dos plantillas con el mismo nombre y la misma versión. Es la segunda barrera: la primera la hace el Modelo antes de guardar.
    -- Rol arquitectónico: Regla de integridad: protege los datos aunque el programa falle.
    -- Diccionario:
    --   - UNIQUE: no permite dos filas con el mismo valor (aquí, con el mismo par nombre y versión).
    --   - COLLATE NOCASE: forma de comparar textos sin distinguir mayúsculas de minúsculas en letras sin tilde. "Contrato" y "CONTRATO" cuentan como iguales.
    --   - Alcance de NOCASE: solo iguala mayúsculas y minúsculas en las letras de la A a la Z sin tilde.
    --   - Letras con tilde y ñ: "á" y "Á" se consideran distintas, como exige la regla de negocio RN46; "ñ" y "Ñ" también.
    --   - integridad: que los datos sean coherentes y no se contradigan.
    --   - , (coma): separa esta definición de la siguiente.
    --   - ( ) (paréntesis): agrupan lo que pertenece a una misma orden o definición.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    --   - restricción: regla que el sistema que guarda la información obliga a cumplir.
    --   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    --   - RN46: regla de negocio (norma que el sistema debe cumplir) número 46. La combinación Nombre + Versión no puede repetirse entre plantillas. No se distinguen mayúsculas de minúsculas en letras sin tilde; en letras con tilde sí se distinguen: "Educación" y "EDUCACIÓN" se consideran diferentes. Se ignoran los espacios al inicio y al final. El mismo nombre con otra versión es válido.
    -- ───────────────────────────────────────────────────────────
    UNIQUE (nombre COLLATE NOCASE, version COLLATE NOCASE),

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Restricción FOREIGN KEY (registrado_por) REFERENCES usuarios(id)
    -- Comentario técnico: Regla que obliga a que registrado_por sea el id de un usuario que sí existe en la tabla usuarios.
    -- Función técnica:    Impedir plantillas "huérfanas", registradas por un usuario que no existe.
    -- Rol arquitectónico: Integridad referencial entre el catálogo y los usuarios.
    -- Diccionario:
    --   - FOREIGN KEY (clave foránea): columna que apunta a una fila de otra tabla.
    --   - REFERENCES usuarios(id): indica a qué tabla y a qué columna apunta.
    --   - integridad referencial: regla que impide apuntar a algo que no existe.
    --   - Observación: SQLite solo cumple esta regla si la conexión ejecuta PRAGMA foreign_keys = ON, y conexion.py lo hace cada vez que abre una conexión.
    --   - Esta es la última definición de la tabla; por eso no lleva coma al final.
    --   - ( ) (paréntesis): agrupan lo que pertenece a una misma orden o definición.
    --   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    --   - restricción: regla que el sistema que guarda la información obliga a cumplir.
    --   - catálogo: conjunto de plantillas que el sistema administra y muestra.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    --   - conexión: canal abierto para comunicarse con el lugar donde se guarda la información.
    -- ───────────────────────────────────────────────────────────
    FOREIGN KEY (registrado_por) REFERENCES usuarios(id)

-- ───────────────────────────────────────────────────────────
-- Elemento:           Cierre de la sentencia de creación de la tabla "plantillas"
-- Comentario técnico: El paréntesis ")" cierra la lista de columnas y restricciones, y el punto y coma ";" termina la orden.
-- Función técnica:    Indicarle a la base de datos que la definición de la tabla ya terminó.
-- Rol arquitectónico: Delimitador de la estructura de la tabla.
-- Diccionario:
--   - ): cierra la lista de columnas y restricciones.
--   - ;: marca el final de una orden SQL.
--   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
--   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
--   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
--   - columna: cada encabezado de un cuadro de información, como nombre o precio.
--   - restricción: regla que el sistema que guarda la información obliga a cumplir.
--   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
-- ───────────────────────────────────────────────────────────
);

-- <<< FIN ADENDO INCREMENTO 4

-- >>> INICIO ADENDO CU-003 — Recuperar contraseña (tabla codigo_recuperacion)

-- ───────────────────────────────────────────────────────────
-- Elemento:           Sentencia de creación de la tabla "codigo_recuperacion"
-- Comentario técnico: Crea la tabla "codigo_recuperacion" si todavía no existe.
-- Función técnica:    Almacenar los códigos temporales de 6 dígitos, su vigencia de 15 minutos y el conteo de intentos fallidos para restablecer contraseñas.
-- Rol arquitectónico: Almacenamiento temporal de seguridad vinculado a la tabla "usuarios" (CU-003).
-- Diccionario:
--   - CREATE TABLE IF NOT EXISTS: orden SQL que crea la tabla solo si aún no existe.
--   - codigo_recuperacion: nombre de la tabla donde se guardan los códigos de recuperación.
--   - id: clave principal entera autoincremental del registro de código.
--   - id_usuario: número identificador del usuario dueño del código; apunta a usuarios(id).
--   - codigo: texto con los 6 dígitos numéricos aleatorios generados (RN06).
--   - fecha_creacion: fecha y hora exacta en que se creó el código.
--   - fecha_expiracion: fecha y hora límite de validez (creación más 15 minutos, RN12).
--   - usado: entero que indica si ya se empleó (0 = falso, 1 = verdadero, RN11).
--   - intentos_fallidos: contador de errores de verificación (máximo 3, RN13).
--   - activo: entero que indica si el código sigue vigente (0 = inactivo, 1 = activo, RN05).
--   - FOREIGN KEY (id_usuario) REFERENCES usuarios(id): clave foránea que exige que el usuario exista.
-- ───────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS codigo_recuperacion (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_usuario INTEGER NOT NULL,
    codigo TEXT NOT NULL,
    fecha_creacion TEXT NOT NULL,
    fecha_expiracion TEXT NOT NULL,
    usado INTEGER NOT NULL DEFAULT 0,
    intentos_fallidos INTEGER NOT NULL DEFAULT 0,
    activo INTEGER NOT NULL DEFAULT 1,
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id)
);

-- <<< FIN ADENDO CU-003


-- >>> INICIO ADENDO INCREMENTO 6 — Página de Documento (tabla compras mínima)

-- ───────────────────────────────────────────────────────────
-- Elemento:           CREATE TABLE IF NOT EXISTS compras (
-- Comentario técnico: "CREATE TABLE" ordena crear una tabla nueva; "IF NOT EXISTS" evita errores si la tabla ya fue creada antes; "compras" es el nombre de la tabla.
-- Función técnica:    Crea la tabla mínima "compras" en SQLite si todavía no existe para registrar qué cliente adquirió qué plantilla (RN11, RN12).
-- Rol arquitectónico: Tabla puente mínima que relaciona usuarios con plantillas; sus atributos de pago se definirán en el futuro incremento de compras.
-- Diccionario:
--   - CREATE TABLE: instrucción SQL que crea una tabla nueva en la base de datos.
--   - IF NOT EXISTS: condición de seguridad para no fallar si la tabla ya existe.
--   - compras: tabla que vincula un usuario (rol CLIENTE) con una plantilla adquirida.
-- ───────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS compras (

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           id INTEGER PRIMARY KEY AUTOINCREMENT,
    -- Comentario técnico: "id" es el nombre de la columna; "INTEGER" indica número entero; "PRIMARY KEY" la define como llave primaria única; "AUTOINCREMENT" aumenta el número automáticamente.
    -- Función técnica:    Asigna un identificador único y automático (1, 2, 3...) a cada registro de compra.
    -- Rol arquitectónico: Clave primaria (PK) que identifica de forma inequívoca cada fila de la tabla compras.
    -- Diccionario:
    --   - PRIMARY KEY (PK): columna única que identifica cada fila de una tabla.
    --   - AUTOINCREMENT: hace que SQLite genere el siguiente número sin repetirlo.
    -- ───────────────────────────────────────────────────────────
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           usuario_id INTEGER NOT NULL,
    -- Comentario técnico: "usuario_id" guarda el identificador del cliente; "INTEGER" exige número entero; "NOT NULL" prohíbe dejar el dato vacío.
    -- Función técnica:    Almacena el identificador del usuario (rol CLIENTE) dueño de la compra para consultarlo en la verificación previa (RN11, RN12).
    -- Rol arquitectónico: Columna de llave foránea (FK) que enlaza cada compra con la tabla usuarios.
    -- Diccionario:
    --   - NOT NULL: restricción que obliga a guardar siempre un valor en la columna.
    --   - usuario_id: referencia al id del usuario en la tabla usuarios.
    -- ───────────────────────────────────────────────────────────
    usuario_id INTEGER NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           plantilla_id INTEGER NOT NULL,
    -- Comentario técnico: "plantilla_id" guarda el identificador de la plantilla; "INTEGER" exige número entero; "NOT NULL" prohíbe dejar el dato vacío.
    -- Función técnica:    Almacena el identificador de la plantilla adquirida para consultar si coincide con el cliente autenticado (RN11, RN12).
    -- Rol arquitectónico: Columna de llave foránea (FK) que enlaza cada compra con la tabla plantillas.
    -- Diccionario:
    --   - plantilla_id: referencia al id de la plantilla en la tabla plantillas.
    -- ───────────────────────────────────────────────────────────
    plantilla_id INTEGER NOT NULL,

    -- >>> INICIO ADENDO INCREMENTO COMPRAR DOCUMENTO — Columna resultado (RN14, RN22)
    -- ───────────────────────────────────────────────────────────
    -- Elemento:           resultado TEXT NOT NULL,
    -- Comentario técnico: "resultado" es el nombre de la columna; "TEXT" indica cadena de texto; "NOT NULL" obliga a guardar siempre un valor.
    -- Función técnica:    Almacena el desenlace oficial de cada operación simulada ('ÉXITO', 'NO APROBADO' o 'EXCEPCIÓN DEL SISTEMA') rechazando inserciones vacías.
    -- Rol arquitectónico: Soporta RN14, RN16 y RN17 para distinguir adquisiciones efectivas de intentos fallidos dentro de la tabla compras.
    -- Diccionario:
    --   - resultado: columna obligatoria que guarda el desenlace de cada simulación de compra.
    --   - TEXT: tipo de dato para texto en SQLite.
    --   - NOT NULL: restricción que impide dejar la columna sin valor.
    -- ───────────────────────────────────────────────────────────
    resultado TEXT NOT NULL,
    -- <<< FIN ADENDO INCREMENTO COMPRAR DOCUMENTO

    -- >>> INICIO ADENDO INCREMENTO MIS COMPRAS — Columnas históricas (RN06, RN07, RN08)
    -- ───────────────────────────────────────────────────────────
    -- Elemento:           codigo_transaccion, nombre_plantilla, categoria_plantilla, version_plantilla, precio_pagado y fecha_hora
    -- Comentario técnico: Seis columnas históricas que admiten NULL (TEXT para textos/fechas e INTEGER para precio_pagado), complementando la columna resultado ya existente.
    -- Función técnica:    Almacenan la fotografía exacta de cada compra y admiten NULL en registros anteriores al adendo para mostrar «No registrado» sin consultar datos vigentes de plantillas (RN07).
    -- Rol arquitectónico: Garantizan inmutabilidad histórica y ordenamiento descendente por fecha_hora e id en Mis compras (RN07, RN08).
    -- Diccionario:
    --   - NULL: ausencia de valor registrado en una columna (permite compatibilidad con registros previos).
    --   - desnormalización histórica: guardar copias de los datos de la plantilla en el momento de la compra para que no cambien si el catálogo se edita después.
    -- ───────────────────────────────────────────────────────────
    codigo_transaccion TEXT,
    nombre_plantilla TEXT,
    categoria_plantilla TEXT,
    version_plantilla TEXT,
    precio_pagado INTEGER,
    fecha_hora TEXT,
    -- <<< FIN ADENDO INCREMENTO MIS COMPRAS

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    -- Comentario técnico: "FOREIGN KEY (usuario_id)" declara llave foránea; "REFERENCES usuarios(id)" obliga a que el valor exista en la columna id de usuarios.
    -- Función técnica:    Impide registrar una compra para un usuario inexistente cuando PRAGMA foreign_keys = ON está activo.
    -- Rol arquitectónico: Garantiza la integridad referencial 1 : 0..* entre usuarios y compras.
    -- Diccionario:
    --   - FOREIGN KEY (FK): regla que vincula una columna con la clave primaria de otra tabla.
    --   - REFERENCES: indica a qué tabla y columna apunta la llave foránea.
    -- ───────────────────────────────────────────────────────────
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           FOREIGN KEY (plantilla_id) REFERENCES plantillas(id)
    -- Comentario técnico: "FOREIGN KEY (plantilla_id)" declara llave foránea; "REFERENCES plantillas(id)" obliga a que el valor exista en la columna id de plantillas.
    -- Función técnica:    Impide registrar una compra para una plantilla inexistente cuando PRAGMA foreign_keys = ON está activo.
    -- Rol arquitectónico: Garantiza la integridad referencial 1 : 0..* entre plantillas y compras.
    -- Diccionario:
    --   - integridad referencial: regla de base de datos que evita apuntar a registros que no existen.
    -- ───────────────────────────────────────────────────────────
    FOREIGN KEY (plantilla_id) REFERENCES plantillas(id)
);

-- <<< FIN ADENDO INCREMENTO 6

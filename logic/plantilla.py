# ═══════════════════════════════════════════════════════════
# ARCHIVO:    plantilla.py
# FUNCIÓN:    Modelo de Plantilla con validaciones y persistencia para CU-04
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.2 (Incremento 4, comentado en lenguaje sencillo para aprendizaje)
# ═══════════════════════════════════════════════════════════

# ───────────────────────────────────────────────────────────
# Elemento:           import sqlite3
# Comentario técnico: Trae al archivo la herramienta que sabe hablar con la base de datos SQLite.
# Función técnica:    Permite guardar, leer, cambiar y confirmar datos, y detectar errores de la base de datos.
# Rol arquitectónico: Es la herramienta de guardado que usa la capa Modelo.
# Diccionario:
#   - import: palabra de Python que significa "traer una herramienta ya hecha para usarla aquí".
#   - sqlite3: herramienta de Python para trabajar con bases de datos SQLite.
#   - base de datos: lugar organizado, como un archivador de tablas, donde se guarda la información.
#   - SQLite: base de datos pequeña que vive dentro de un solo archivo.
#   - capa Modelo: parte del programa que maneja los datos y las reglas del negocio.
#   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
# ───────────────────────────────────────────────────────────
import sqlite3

# ───────────────────────────────────────────────────────────
# Elemento:           import re
# Comentario técnico: Trae la herramienta para revisar si un texto tiene una forma exacta.
# Función técnica:    Permite comprobar que la versión se vea como "1.0" y no como "uno punto cero".
# Rol arquitectónico: Es la herramienta de revisión de formato que usa la capa Modelo.
# Diccionario:
#   - import: palabra de Python que significa "traer una herramienta ya hecha para usarla aquí".
#   - re: herramienta de Python para trabajar con expresiones regulares.
#   - expresión regular: receta corta que describe cómo debe verse un texto. Ejemplo: "dos dígitos, un punto, dos dígitos".
#   - formato: forma o estructura que debe tener un dato.
#   - capa Modelo: parte del programa que maneja los datos y las reglas del negocio.
#   - dígito: cada uno de los símbolos del 0 al 9.
# ───────────────────────────────────────────────────────────
import re

# ───────────────────────────────────────────────────────────
# Elemento:           import os
# Comentario técnico: Trae la herramienta para trabajar con nombres de archivos del computador.
# Función técnica:    Permite separar un nombre como "contrato.docx" en "contrato" y ".docx".
# Rol arquitectónico: Es la herramienta que ayuda a validar el tipo de archivo en la capa Modelo.
# Diccionario:
#   - import: palabra de Python que significa "traer una herramienta ya hecha para usarla aquí".
#   - os: herramienta de Python para conectarse con el sistema operativo (Windows, por ejemplo).
#   - extensión: terminación del nombre de un archivo, desde el último punto, que indica su tipo. Ejemplo: .docx o .png.
#   - capa Modelo: parte del programa que maneja los datos y las reglas del negocio.
# ───────────────────────────────────────────────────────────
import os


# ── CONSTANTES DE MÓDULO Y DE CLASE ─────────────────────────

# ───────────────────────────────────────────────────────────
# Elemento:           Constante CATEGORIAS_VALIDAS
# Comentario técnico: Guarda la lista de las seis categorías permitidas para una plantilla.
# Función técnica:    Sirve para comprobar que nadie invente una categoría que no existe (RN39).
# Rol arquitectónico: Dato fijo que consultan los métodos validar_categoria y listar.
# Diccionario:
#   - constante: dato que se escribe en MAYÚSCULAS y que no debe cambiar mientras el programa corre.
#   - tupla: lista de valores escritos entre paréntesis y separados por comas. Una vez creada, no se puede modificar. Ejemplo: ("Salud", "Laboral").
#   - categoría: grupo temático al que pertenece una plantilla, como Salud o Laboral.
#   - = (signo igual): guarda el valor de la derecha bajo el nombre de la izquierda. No pregunta si son iguales.
#   - comillas (" "): marcan que lo escrito dentro es un texto y no una instrucción.
#   - CATEGORIAS_VALIDAS: tupla con las seis categorías permitidas.
#   - RN39: regla de negocio (norma que el sistema debe cumplir) número 39. La Categoría debe ser exactamente una de estas: Salud, Educación, Laboral, Pensión, Derecho de petición o Habeas data.
#   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
#   - método: acción con nombre que sabe realizar un elemento del programa.
# ───────────────────────────────────────────────────────────
CATEGORIAS_VALIDAS = (
    "Salud",
    "Educación",
    "Laboral",
    "Pensión",
    "Derecho de petición",
    "Habeas data",
)

# ───────────────────────────────────────────────────────────
# Elemento:           Constante ESTADOS_VALIDOS
# Comentario técnico: Guarda los dos estados permitidos para una plantilla.
# Función técnica:    Obliga a que el estado sea solamente ACTIVO o INACTIVO (RN40).
# Rol arquitectónico: Dato fijo que consultan los métodos validar_estado y listar.
# Diccionario:
#   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
#   - ACTIVO: la plantilla está disponible para los clientes.
#   - INACTIVO: la plantilla está guardada, pero no se ofrece a los clientes.
#   - ESTADOS_VALIDOS: tupla con los dos estados permitidos: ACTIVO e INACTIVO.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - RN40: regla de negocio (norma que el sistema debe cumplir) número 40. El Estado debe ser exactamente ACTIVO o INACTIVO. El Sistema nunca asigna un estado por su cuenta.
#   - método: acción con nombre que sabe realizar un elemento del programa.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
# ───────────────────────────────────────────────────────────
ESTADOS_VALIDOS = ("ACTIVO", "INACTIVO")

# ───────────────────────────────────────────────────────────
# Elemento:           Constante PRECIO_MAXIMO
# Comentario técnico: Guarda el precio más alto que se puede poner a una plantilla.
# Función técnica:    Fija el tope en 1.000.000 de pesos colombianos (RN38).
# Rol arquitectónico: Dato fijo que usa el método validar_precio_rango.
# Diccionario:
#   - constante: dato en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - entero (int): número sin decimales, como 5, 100 o 1000000.
#   - PRECIO_MAXIMO: precio más alto permitido: 1.000.000 de pesos.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - RN38: regla de negocio (norma que el sistema debe cumplir) número 38. El Precio debe ser mayor que 0 y no superar 1.000.000 de pesos colombianos.
#   - método: acción con nombre que sabe realizar un elemento del programa.
# ───────────────────────────────────────────────────────────
PRECIO_MAXIMO = 1000000

# ───────────────────────────────────────────────────────────
# Elemento:           Constante LIMITE_WORD_BYTES
# Comentario técnico: Guarda el peso máximo permitido para el archivo Word.
# Función técnica:    Fija el límite en 5 MB. Se calcula 5 * 1024 * 1024 = 5242880 bytes (RN42).
# Rol arquitectónico: Dato fijo que usa el método validar_archivo_word.
# Diccionario:
#   - byte: unidad para medir el tamaño de un archivo; una letra sin tilde suele ocupar un byte.
#   - MB (megabyte): 1.048.576 bytes, es decir, 1024 multiplicado por 1024 (en Python, el signo * multiplica).
#   - LIMITE_WORD_BYTES: peso máximo del archivo Word: 5.242.880 bytes (5 MB).
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - RN42: regla de negocio (norma que el sistema debe cumplir) número 42. El archivo Word no puede superar 5 MB.
#   - método: acción con nombre que sabe realizar un elemento del programa.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
# ───────────────────────────────────────────────────────────
LIMITE_WORD_BYTES = 5242880

# ───────────────────────────────────────────────────────────
# Elemento:           Constante LIMITE_PORTADA_BYTES
# Comentario técnico: Guarda el peso máximo permitido para la imagen de portada.
# Función técnica:    Fija el límite en 2 MB. Se calcula 2 * 1024 * 1024 = 2097152 bytes (RN44).
# Rol arquitectónico: Dato fijo que usa el método validar_portada.
# Diccionario:
#   - byte: unidad para medir el tamaño de un archivo; una letra sin tilde suele ocupar un byte.
#   - MB (megabyte): 1.048.576 bytes, es decir, 1024 multiplicado por 1024 (en Python, el signo * multiplica).
#   - portada: imagen que se muestra como "carátula" de la plantilla en el catálogo.
#   - LIMITE_PORTADA_BYTES: peso máximo de la portada: 2.097.152 bytes (2 MB).
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - RN44: regla de negocio (norma que el sistema debe cumplir) número 44. La portada no puede superar 2 MB.
#   - método: acción con nombre que sabe realizar un elemento del programa.
#   - catálogo: conjunto de plantillas que el sistema administra y muestra.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
# ───────────────────────────────────────────────────────────
LIMITE_PORTADA_BYTES = 2097152

# ───────────────────────────────────────────────────────────
# Elemento:           Constante EXTENSIONES_WORD
# Comentario técnico: Guarda las terminaciones de archivo que se aceptan para el documento Word.
# Función técnica:    Solo permite archivos que terminen en .docx (RN41).
# Rol arquitectónico: Dato fijo que usa el método validar_archivo_word.
# Diccionario:
#   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
#   - (".docx",): tupla de un solo elemento. La coma después del elemento es obligatoria; sin ella Python no la reconoce como tupla.
#   - .docx: tipo de archivo de documentos de Microsoft Word.
#   - EXTENSIONES_WORD: terminaciones aceptadas para el documento: .docx.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - RN41: regla de negocio (norma que el sistema debe cumplir) número 41. El archivo debe tener extensión .docx. No se acepta .doc ni otros formatos.
#   - método: acción con nombre que sabe realizar un elemento del programa.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
# ───────────────────────────────────────────────────────────
EXTENSIONES_WORD = (".docx",)

# ───────────────────────────────────────────────────────────
# Elemento:           Constante EXTENSIONES_PORTADA
# Comentario técnico: Guarda las terminaciones de archivo que se aceptan para la imagen de portada.
# Función técnica:    Solo permite imágenes que terminen en .jpg, .jpeg o .png (RN43).
# Rol arquitectónico: Dato fijo que usa el método validar_portada.
# Diccionario:
#   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
#   - JPG, JPEG, PNG: tipos de archivo de imagen muy comunes en internet.
#   - EXTENSIONES_PORTADA: terminaciones aceptadas para la imagen: .jpg, .jpeg y .png.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - RN43: regla de negocio (norma que el sistema debe cumplir) número 43. La portada debe tener extensión .jpg, .jpeg o .png.
#   - método: acción con nombre que sabe realizar un elemento del programa.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
# ───────────────────────────────────────────────────────────
EXTENSIONES_PORTADA = (".jpg", ".jpeg", ".png")

# ───────────────────────────────────────────────────────────
# Elemento:           Constantes ERROR_BD, DUPLICADA y NO_EXISTE
# Comentario técnico: Tres palabras especiales (códigos) que el Modelo devuelve cuando algo sale mal.
# Función técnica:    Le avisan al Controlador qué tipo de problema ocurrió al guardar o leer datos.
# Rol arquitectónico: Es el "idioma común" entre el Modelo y el Controlador.
# Diccionario:
#   - código de control: palabra fija que representa una situación. No es un mensaje para el usuario.
#   - ERROR_BD: falló algo técnico con la base de datos.
#   - DUPLICADA: ya existe otra plantilla con el mismo nombre y versión.
#   - NO_EXISTE: el registro que se buscó no está en la base de datos.
#   - Controlador: parte del programa que recibe lo que hace el usuario y decide qué hacer con eso.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
#   - registro: datos guardados de un solo elemento.
#   - capa Modelo: parte del programa que maneja los datos y las reglas del negocio.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
# ───────────────────────────────────────────────────────────
ERROR_BD = "ERROR_BD"
DUPLICADA = "DUPLICADA"
NO_EXISTE = "NO_EXISTE"


# ───────────────────────────────────────────────────────────
# Elemento:           Clase Plantilla
# Comentario técnico: Es el "molde" que describe qué datos tiene una plantilla y qué puede hacer.
# Función técnica:    Reúne en un solo lugar los datos, las reglas de validación y el guardado en la base de datos.
# Rol arquitectónico: Entidad principal de la capa Modelo para el CU-04 (Gestionar Catálogo).
# Diccionario:
#   - class: palabra de Python para crear un molde (clase). Con el molde se fabrican objetos.
#   - objeto: una "copia real" creada a partir de un molde. Ejemplo: la plantilla "Contrato laboral" es un objeto de la clase Plantilla.
#   - atributo: dato que pertenece a un objeto. Ejemplo: el nombre o el precio de la plantilla.
#   - método: acción que sabe hacer un objeto. Es una función escrita dentro de la clase.
#   - entidad: cosa del mundo real que el sistema guarda, aquí la plantilla legal.
#   - CU-04: caso de uso número 4, Gestionar Catálogo; un caso de uso es una tarea que el sistema permite hacer.
#   - : (dos puntos): anuncian que a continuación viene el contenido de la clase.
#   - sangría: espacios al inicio de la línea; indican qué líneas pertenecen a la clase, al método o a la condición de arriba.
#   - Plantilla: clase, o molde, con los datos y las acciones de una plantilla legal.
#   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
#   - clase: molde que describe los datos y las acciones de los elementos que se crean con él.
#   - capa Modelo: parte del programa que maneja los datos y las reglas del negocio.
#   - catálogo: conjunto de plantillas que el sistema administra y muestra.
# ───────────────────────────────────────────────────────────
class Plantilla:

    # ───────────────────────────────────────────────────────────
    # Elemento:           Constantes de clase (CATEGORIAS_VALIDAS ... NO_EXISTE)
    # Comentario técnico: Copia cada constante de arriba dentro de la clase.
    # Función técnica:    Permite usarlas escribiendo Plantilla.PRECIO_MAXIMO desde otros archivos.
    # Rol arquitectónico: Puerta de acceso a las constantes para el Controlador.
    # Diccionario:
    #   - constante de clase: dato fijo guardado dentro de la clase.
    #   - Plantilla.NOMBRE: forma de leer una constante de la clase sin crear un objeto.
    #   - NOMBRE = NOMBRE: el nombre de la izquierda se crea dentro de la clase; el de la derecha es la constante escrita arriba.
    #   - CATEGORIAS_VALIDAS: tupla con las seis categorías permitidas.
    #   - ESTADOS_VALIDOS: tupla con los dos estados permitidos: ACTIVO e INACTIVO.
    #   - PRECIO_MAXIMO: precio más alto permitido: 1.000.000 de pesos.
    #   - LIMITE_WORD_BYTES: peso máximo del archivo Word: 5.242.880 bytes (5 MB).
    #   - LIMITE_PORTADA_BYTES: peso máximo de la portada: 2.097.152 bytes (2 MB).
    #   - EXTENSIONES_WORD: terminaciones aceptadas para el documento: .docx.
    #   - EXTENSIONES_PORTADA: terminaciones aceptadas para la imagen: .jpg, .jpeg y .png.
    #   - ERROR_BD: código que avisa una falla al trabajar con la base de datos.
    #   - DUPLICADA: código que avisa que ya existe una plantilla con ese nombre y versión.
    #   - NO_EXISTE: código que avisa que no se encontró la plantilla.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    #   - Controlador: parte del programa que recibe lo que hace el usuario y decide qué hacer.
    #   - byte: unidad para medir el tamaño de un archivo; una letra sin tilde suele ocupar un byte.
    # ───────────────────────────────────────────────────────────
    CATEGORIAS_VALIDAS = CATEGORIAS_VALIDAS
    ESTADOS_VALIDOS = ESTADOS_VALIDOS
    PRECIO_MAXIMO = PRECIO_MAXIMO
    LIMITE_WORD_BYTES = LIMITE_WORD_BYTES
    LIMITE_PORTADA_BYTES = LIMITE_PORTADA_BYTES
    EXTENSIONES_WORD = EXTENSIONES_WORD
    EXTENSIONES_PORTADA = EXTENSIONES_PORTADA
    ERROR_BD = ERROR_BD
    DUPLICADA = DUPLICADA
    NO_EXISTE = NO_EXISTE

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método constructor __init__
    # Comentario técnico: Se ejecuta solo, una vez, en el instante en que se crea una plantilla nueva.
    # Función técnica:    Deja los 11 datos de la plantilla listos, todos vacíos.
    # Rol arquitectónico: Punto de partida de todo objeto Plantilla.
    # Diccionario:
    #   - constructor: método especial que "arma" el objeto cuando nace.
    #   - __init__: nombre obligatorio que Python reconoce como constructor.
    #   - self: palabra que significa "este mismo objeto". Con self.nombre se habla del nombre de esta plantilla.
    #   - None: valor que significa "nada" o "sin valor todavía".
    #   - def: palabra de Python que significa "definir"; con ella se crea una función o un método.
    #   - (self): entre paréntesis van los datos que el método recibe.
    #   - : y sangría: los dos puntos abren el método y las líneas corridas hacia la derecha forman su contenido.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    # ───────────────────────────────────────────────────────────
    def __init__(self):
        # ───────────────────────────────────────────────────────────
        # Elemento:           Atributo self.id
        # Comentario técnico: Número que identifica a la plantilla; empieza sin valor.
        # Función técnica:    Guardar el número que la base de datos le asigna al registrar la plantilla.
        # Rol arquitectónico: Es la "cédula" de la plantilla: no se repite.
        # Diccionario:
        #   - id: número único de identificación.
        #   - AUTOINCREMENT: la base de datos pone sola el siguiente número (1, 2, 3...).
        #   - None: significa "nada", todavía no tiene número.
        #   - . (punto): sirve para entrar en algo; self.id es el dato id de este objeto.
        #   - = : guarda el valor de la derecha en el dato de la izquierda.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - atributo: dato propio de un elemento del programa, como su precio.
        # ───────────────────────────────────────────────────────────
        self.id = None

        # ───────────────────────────────────────────────────────────
        # Elemento:           Atributo self.nombre
        # Comentario técnico: Texto vacío al inicio.
        # Función técnica:    Guardar el nombre comercial de la plantilla que envía el Controlador.
        # Rol arquitectónico: Dato visible en el catálogo; junto con la versión no puede repetirse.
        # Diccionario:
        #   - cadena de texto (str): cualquier dato escrito con letras, números o símbolos entre comillas.
        #   - "": dos comillas sin nada dentro. Es un texto vacío.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - nombre: dato con el nombre de la plantilla.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - atributo: dato propio de un elemento del programa, como su precio.
        #   - Controlador: parte del programa que recibe lo que hace el usuario y decide qué hacer.
        #   - catálogo: conjunto de plantillas que el sistema administra y muestra.
        # ───────────────────────────────────────────────────────────
        self.nombre = ""

        # ───────────────────────────────────────────────────────────
        # Elemento:           Atributo self.version
        # Comentario técnico: Texto vacío al inicio.
        # Función técnica:    Guardar el número de edición del documento legal, por ejemplo "1.0".
        # Rol arquitectónico: Dato de negocio; junto con el nombre no puede repetirse.
        # Diccionario:
        #   - versión: número que indica qué edición del documento es, como 1.0 o 2.1.
        #   - cadena de texto (str): dato escrito entre comillas.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - version: dato con el número de edición del documento, como "1.0".
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - atributo: dato propio de un elemento del programa, como su precio.
        # ───────────────────────────────────────────────────────────
        self.version = ""

        # ───────────────────────────────────────────────────────────
        # Elemento:           Atributo self.descripcion
        # Comentario técnico: Texto vacío al inicio.
        # Función técnica:    Guardar la explicación de para qué sirve la plantilla.
        # Rol arquitectónico: Dato visible para el cliente que quiere comprar.
        # Diccionario:
        #   - descripción: texto que explica el contenido y el uso del documento.
        #   - cadena de texto (str): dato escrito entre comillas.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - descripcion: dato con la explicación de para qué sirve la plantilla.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - atributo: dato propio de un elemento del programa, como su precio.
        # ───────────────────────────────────────────────────────────
        self.descripcion = ""

        # ───────────────────────────────────────────────────────────
        # Elemento:           Atributo self.categoria
        # Comentario técnico: Texto vacío al inicio.
        # Función técnica:    Guardar el tema de la plantilla; debe ser una de las categorías permitidas.
        # Rol arquitectónico: Dato para clasificar y filtrar el catálogo.
        # Diccionario:
        #   - categoría: grupo temático, como Salud o Laboral.
        #   - lista cerrada: lista donde solo se puede elegir entre opciones ya definidas.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - categoria: dato con el tema de la plantilla, como "Salud".
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - atributo: dato propio de un elemento del programa, como su precio.
        #   - catálogo: conjunto de plantillas que el sistema administra y muestra.
        # ───────────────────────────────────────────────────────────
        self.categoria = ""

        # ───────────────────────────────────────────────────────────
        # Elemento:           Atributo self.precio
        # Comentario técnico: Texto vacío al inicio, aunque después se guarda como número.
        # Función técnica:    Recibir el precio como texto para poder revisar que solo tenga dígitos; se convierte a número al guardar.
        # Rol arquitectónico: Dato de dinero de la plantilla (decisión DD-4).
        # Diccionario:
        #   - dígito: cada uno de los símbolos del 0 al 9.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - precio: dato con el valor de la plantilla en pesos.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - DD-4: decisión de diseño (forma acordada de resolver algo) número 4: convertir el precio a número justo antes de guardarlo.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - atributo: dato propio de un elemento del programa, como su precio.
        # ───────────────────────────────────────────────────────────
        self.precio = ""

        # ───────────────────────────────────────────────────────────
        # Elemento:           Atributo self.estado
        # Comentario técnico: Texto vacío al inicio.
        # Función técnica:    Guardar si la plantilla está ACTIVO o INACTIVO. Empieza vacío a propósito (RN40).
        # Rol arquitectónico: Dato del ciclo de vida de la plantilla en el catálogo.
        # Diccionario:
        #   - ciclo de vida: las etapas por las que pasa algo, aquí: disponible o no disponible.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - estado: dato que indica si la plantilla está ACTIVO o INACTIVO.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - RN40: regla de negocio (norma que el sistema debe cumplir) número 40. El Estado debe ser exactamente ACTIVO o INACTIVO. El Sistema nunca asigna un estado por su cuenta.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - atributo: dato propio de un elemento del programa, como su precio.
        #   - catálogo: conjunto de plantillas que el sistema administra y muestra.
        # ───────────────────────────────────────────────────────────
        self.estado = ""

        # ───────────────────────────────────────────────────────────
        # Elemento:           Atributo self.archivo_word
        # Comentario técnico: Texto vacío al inicio.
        # Función técnica:    Guardar el nombre con el que el archivo Word (.docx) queda guardado en el servidor.
        # Rol arquitectónico: Apunta al documento editable que recibirá el comprador.
        # Diccionario:
        #   - servidor: computador donde corre el sistema y donde se guardan los archivos.
        #   - nombre físico: nombre real del archivo guardado en el disco.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - archivo_word: dato del documento Word: en el objeto, su nombre guardado; en validar_todo, el par (nombre, peso).
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - atributo: dato propio de un elemento del programa, como su precio.
        # ───────────────────────────────────────────────────────────
        self.archivo_word = ""

        # ───────────────────────────────────────────────────────────
        # Elemento:           Atributo self.portada
        # Comentario técnico: Texto vacío al inicio.
        # Función técnica:    Guardar el nombre con el que la imagen de portada queda guardada en el servidor.
        # Rol arquitectónico: Apunta a la imagen que se ve en el catálogo.
        # Diccionario:
        #   - portada: imagen que funciona como carátula de la plantilla.
        #   - servidor: computador donde corre el sistema.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - atributo: dato propio de un elemento del programa, como su precio.
        #   - catálogo: conjunto de plantillas que el sistema administra y muestra.
        # ───────────────────────────────────────────────────────────
        self.portada = ""

        # ───────────────────────────────────────────────────────────
        # Elemento:           Atributo self.fecha_registro
        # Comentario técnico: Empieza sin valor.
        # Función técnica:    Guardar la fecha y hora en que se creó la plantilla; la pone sola la base de datos.
        # Rol arquitectónico: Dato de control y de orden en el catálogo.
        # Diccionario:
        #   - solo lectura: dato que el programa lee, pero nunca escribe ni cambia a mano.
        #   - None: significa "nada", todavía no tiene valor.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - fecha_registro: fecha y hora en que se creó la plantilla.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - atributo: dato propio de un elemento del programa, como su precio.
        #   - catálogo: conjunto de plantillas que el sistema administra y muestra.
        # ───────────────────────────────────────────────────────────
        self.fecha_registro = None

        # ───────────────────────────────────────────────────────────
        # Elemento:           Atributo self.registrado_por
        # Comentario técnico: Empieza sin valor.
        # Función técnica:    Guardar el número del Administrador que creó la plantilla.
        # Rol arquitectónico: Dato de trazabilidad: permite saber quién registró cada plantilla.
        # Diccionario:
        #   - Administrador: usuario con permiso para manejar el catálogo.
        #   - trazabilidad: poder rastrear quién hizo qué.
        #   - None: significa "nada", todavía no tiene valor.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - registrado_por: número del Administrador que creó la plantilla.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - atributo: dato propio de un elemento del programa, como su precio.
        #   - catálogo: conjunto de plantillas que el sistema administra y muestra.
        # ───────────────────────────────────────────────────────────
        self.registrado_por = None

    # ── GRUPO A: PREPARACIÓN ───────────────────────────────────

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método limpiar_espacios
    # Comentario técnico: Quita los espacios sobrantes al principio y al final de los textos.
    # Función técnica:    Limpia nombre, versión y descripción para que "  Contrato  " quede como "Contrato".
    # Rol arquitectónico: Paso de limpieza que se hace antes de validar.
    # Diccionario:
    #   - strip: orden de Python que borra los espacios del inicio y del final de un texto. No toca los espacios del medio.
    #   - isinstance: pregunta "¿este dato es de tal tipo?". Devuelve verdadero o falso.
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - limpiar_espacios: método que quita los espacios sobrantes de los textos.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    # ───────────────────────────────────────────────────────────
    def limpiar_espacios(self):
        # ───────────────────────────────────────────────────────────
        # Elemento:           if isinstance(self.nombre, str) + strip
        # Comentario técnico: Si el nombre es un texto, le quita los espacios de los extremos.
        # Función técnica:    Evita un error si el nombre llega como otro tipo de dato (por ejemplo, un número).
        # Rol arquitectónico: Limpieza del campo nombre.
        # Diccionario:
        #   - if: palabra que significa "si". Ejecuta lo de adentro solo si la condición es verdadera.
        #   - str: tipo de dato "texto".
        #   - strip: borra los espacios del inicio y del final de un texto.
        #   - self.nombre = self.nombre.strip(): primero se calcula el texto limpio (derecha) y luego se guarda en el mismo atributo (izquierda).
        #   - texto.strip(): el punto pide al texto ejecutar la acción strip; los paréntesis hacen que se ejecute.
        #   - isinstance(dato, tipo): pregunta si el dato es de ese tipo; responde True o False.
        #   - atributo: dato propio de un elemento del programa, como su precio.
        # ───────────────────────────────────────────────────────────
        if isinstance(self.nombre, str):
            self.nombre = self.nombre.strip()

        # ───────────────────────────────────────────────────────────
        # Elemento:           if isinstance(self.version, str) + strip
        # Comentario técnico: Si la versión es un texto, le quita los espacios de los extremos.
        # Función técnica:    Evita que un espacio accidental dañe el formato "1.0".
        # Rol arquitectónico: Limpieza del campo version.
        # Diccionario:
        #   - isinstance: pregunta "¿este dato es de tal tipo?".
        #   - str: tipo de dato "texto".
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - version: dato con el número de edición del documento, como "1.0".
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - strip: acción que entrega el texto sin los espacios del inicio y del final.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        # ───────────────────────────────────────────────────────────
        if isinstance(self.version, str):
            self.version = self.version.strip()

        # ───────────────────────────────────────────────────────────
        # Elemento:           if isinstance(self.descripcion, str) + strip
        # Comentario técnico: Si la descripción es un texto, le quita los espacios de los extremos.
        # Función técnica:    Evita que los espacios sobrantes cuenten como caracteres al medir la longitud.
        # Rol arquitectónico: Limpieza del campo descripcion.
        # Diccionario:
        #   - strip: borra los espacios del inicio y del final de un texto.
        #   - longitud: cantidad de caracteres (letras, números, símbolos o espacios) de un texto.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - isinstance(dato, tipo): pregunta si el dato es de ese tipo; responde True o False.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - descripcion: dato con la explicación de para qué sirve la plantilla.
        #   - str: tipo de dato "texto"; escrito como str(dato) convierte ese dato en texto.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
        # ───────────────────────────────────────────────────────────
        if isinstance(self.descripcion, str):
            self.descripcion = self.descripcion.strip()

    # ── GRUPO B: VALIDACIONES DE DATOS (SIN BASE DE DATOS) ─────

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método validar_obligatoriedad_textos
    # Comentario técnico: Revisa que nombre, versión, descripción y precio no estén vacíos.
    # Función técnica:    Devuelve la lista de campos vacíos con su mensaje de error (RN32).
    # Rol arquitectónico: Primera revisión de los datos escritos por el usuario (resultado Tipo B).
    # Diccionario:
    #   - obligatoriedad: que el campo no se pueda dejar vacío.
    #   - Tipo B: forma de respuesta de este método: una tupla con un booleano y un diccionario de errores.
    #   - tupla: grupo de valores entre paréntesis que no se puede modificar. Ejemplo: (False, {"nombre": "error"}).
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - diccionario: colección de pares "clave: valor"; con la clave se encuentra su valor. Ejemplo: en {"nombre": "obligatorio"}, la clave es "nombre" y el valor es "obligatorio".
    #   - FA-06: flujo alternativo 06, la ruta que se sigue cuando un campo obligatorio está vacío.
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - validar_obligatoriedad_textos: método que revisa que los campos de texto no estén vacíos.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - RN32: regla de negocio (norma que el sistema debe cumplir) número 32. Nombre, Versión, Descripción y Precio son obligatorios. Un campo con solo espacios se considera vacío.
    #   - clave: etiqueta con la que se busca un dato.
    #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    # ───────────────────────────────────────────────────────────
    def validar_obligatoriedad_textos(self):
        # ───────────────────────────────────────────────────────────
        # Elemento:           errores = {}
        # Comentario técnico: Crea un diccionario vacío donde se anotarán los errores.
        # Función técnica:    Guardar un mensaje por cada campo que esté vacío.
        # Rol arquitectónico: Es lo que el método devolverá al final.
        # Diccionario:
        #   - diccionario: colección de pares "clave: valor". Ejemplo: {"nombre": "Este campo es obligatorio"}.
        #   - {}: llaves vacías, un diccionario sin nada adentro.
        #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - clave: etiqueta con la que se busca un dato.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        # ───────────────────────────────────────────────────────────
        errores = {}

        # ───────────────────────────────────────────────────────────
        # Elemento:           Bloque de validación del nombre
        # Comentario técnico: Convierte el nombre a texto, le quita los espacios de los extremos y cuenta sus caracteres.
        # Función técnica:    Si no queda ningún carácter, anota "Este campo es obligatorio" (FA-06).
        # Rol arquitectónico: Aplica la regla RN32 al campo nombre.
        # Diccionario:
        #   - str(): convierte cualquier dato en texto.
        #   - len(): cuenta cuántos caracteres tiene un texto.
        #   - is not None: pregunta "¿tiene algún valor?".
        #   - A if condición else B: elige A si la condición es verdadera y B si es falsa.
        #   - == 0: pregunta "¿es igual a cero?".
        #   - str(self.nombre).strip(): se lee de izquierda a derecha; primero se convierte en texto y luego se le quitan los espacios.
        #   - "": texto vacío; se usa cuando el nombre no tiene ningún valor (None).
        #   - errores["nombre"] = "...": guarda un mensaje en el diccionario bajo la clave "nombre".
        #   - texto_nombre: variable con el dato nombre convertido en texto y sin espacios en los extremos.
        #   - RN32: regla de negocio (norma que el sistema debe cumplir) número 32. Nombre, Versión, Descripción y Precio son obligatorios. Un campo con solo espacios se considera vacío.
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - clave: etiqueta con la que se busca un dato.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
        # ───────────────────────────────────────────────────────────
        texto_nombre = str(self.nombre).strip() if self.nombre is not None else ""
        if len(texto_nombre) == 0:
            errores["nombre"] = "Este campo es obligatorio"

        # ───────────────────────────────────────────────────────────
        # Elemento:           Bloque de validación de la versión
        # Comentario técnico: Convierte la versión a texto, le quita los espacios de los extremos y cuenta sus caracteres.
        # Función técnica:    Si no queda ningún carácter, anota "Este campo es obligatorio".
        # Rol arquitectónico: Aplica la regla RN32 al campo version.
        # Diccionario:
        #   - str(): convierte cualquier dato en texto.
        #   - len(): cuenta cuántos caracteres tiene un texto.
        #   - errores["version"] = ...: guarda un mensaje en el diccionario bajo la clave "version".
        #   - texto_version: variable con el dato version convertido en texto y sin espacios en los extremos.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - strip: acción que entrega el texto sin los espacios del inicio y del final.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - is: pregunta si dos nombres señalan exactamente al mismo objeto; en este archivo se usa para preguntar si un dato es None.
        #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
        #   - None: valor que significa "nada" o "sin valor".
        #   - else: significa "en caso contrario"; señala qué se hace cuando la condición del if no se cumple.
        #   - == (dos signos igual): pregunta si dos valores son iguales; responde True o False.
        #   - RN32: regla de negocio (norma que el sistema debe cumplir) número 32. Nombre, Versión, Descripción y Precio son obligatorios. Un campo con solo espacios se considera vacío.
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - clave: etiqueta con la que se busca un dato.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
        # ───────────────────────────────────────────────────────────
        texto_version = str(self.version).strip() if self.version is not None else ""
        if len(texto_version) == 0:
            errores["version"] = "Este campo es obligatorio"

        # ───────────────────────────────────────────────────────────
        # Elemento:           Bloque de validación de la descripción
        # Comentario técnico: Convierte la descripción a texto, le quita los espacios de los extremos y cuenta sus caracteres.
        # Función técnica:    Si no queda ningún carácter, anota "Este campo es obligatorio".
        # Rol arquitectónico: Aplica la regla RN32 al campo descripcion.
        # Diccionario:
        #   - str(): convierte cualquier dato en texto.
        #   - len(): cuenta cuántos caracteres tiene un texto.
        #   - clave: la "etiqueta" con la que se busca un dato dentro de un diccionario.
        #   - texto_descripcion: variable con el dato descripcion convertido en texto y sin espacios en los extremos.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - descripcion: dato con la explicación de para qué sirve la plantilla.
        #   - strip: acción que entrega el texto sin los espacios del inicio y del final.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - is: pregunta si dos nombres señalan exactamente al mismo objeto; en este archivo se usa para preguntar si un dato es None.
        #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
        #   - None: valor que significa "nada" o "sin valor".
        #   - else: significa "en caso contrario"; señala qué se hace cuando la condición del if no se cumple.
        #   - == (dos signos igual): pregunta si dos valores son iguales; responde True o False.
        #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
        #   - RN32: regla de negocio (norma que el sistema debe cumplir) número 32. Nombre, Versión, Descripción y Precio son obligatorios. Un campo con solo espacios se considera vacío.
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
        # ───────────────────────────────────────────────────────────
        texto_descripcion = str(self.descripcion).strip() if self.descripcion is not None else ""
        if len(texto_descripcion) == 0:
            errores["descripcion"] = "Este campo es obligatorio"

        # ───────────────────────────────────────────────────────────
        # Elemento:           Bloque de validación del precio
        # Comentario técnico: Convierte el precio a texto, le quita los espacios de los extremos y cuenta sus caracteres.
        # Función técnica:    Si no queda ningún carácter, anota "Este campo es obligatorio".
        # Rol arquitectónico: Aplica la regla RN32 al campo precio.
        # Diccionario:
        #   - str(): convierte cualquier dato en texto.
        #   - len(): cuenta cuántos caracteres tiene un texto.
        #   - strip: borra los espacios del inicio y del final.
        #   - texto_precio: variable con el dato precio convertido en texto y sin espacios en los extremos.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - precio: dato con el valor de la plantilla en pesos.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - is: pregunta si dos nombres señalan exactamente al mismo objeto; en este archivo se usa para preguntar si un dato es None.
        #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
        #   - None: valor que significa "nada" o "sin valor".
        #   - else: significa "en caso contrario"; señala qué se hace cuando la condición del if no se cumple.
        #   - == (dos signos igual): pregunta si dos valores son iguales; responde True o False.
        #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
        #   - RN32: regla de negocio (norma que el sistema debe cumplir) número 32. Nombre, Versión, Descripción y Precio son obligatorios. Un campo con solo espacios se considera vacío.
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
        # ───────────────────────────────────────────────────────────
        texto_precio = str(self.precio).strip() if self.precio is not None else ""
        if len(texto_precio) == 0:
            errores["precio"] = "Este campo es obligatorio"

        # ───────────────────────────────────────────────────────────
        # Elemento:           if errores: return False, errores
        # Comentario técnico: Si el diccionario de errores tiene algo, responde que la validación falló.
        # Función técnica:    Devolver False (falló) junto con la lista de campos vacíos.
        # Rol arquitectónico: Respuesta de error del método (Tipo B).
        # Diccionario:
        #   - if errores: un diccionario con contenido cuenta como "verdadero"; uno vacío cuenta como "falso".
        #   - return: orden que termina el método y entrega una respuesta.
        #   - False: valor booleano "falso", aquí significa "la validación no pasó".
        #   - Tipo B: respuesta en forma de tupla (booleano, diccionario).
        #   - return False, errores: la coma permite entregar dos valores juntos, en forma de tupla.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        # ───────────────────────────────────────────────────────────
        if errores:
            return False, errores

        # ───────────────────────────────────────────────────────────
        # Elemento:           return True, {}
        # Comentario técnico: Respuesta final cuando ningún campo estaba vacío.
        # Función técnica:    Devolver True (todo bien) y un diccionario de errores vacío.
        # Rol arquitectónico: Respuesta de éxito del método (Tipo B).
        # Diccionario:
        #   - True: valor booleano "verdadero", aquí significa "la validación pasó".
        #   - {}: diccionario vacío, sin errores.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - Tipo B: forma de respuesta con dos valores: True o False, y los mensajes de error de cada campo.
        # ───────────────────────────────────────────────────────────
        return True, {}

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método validar_obligatoriedad_listas
    # Comentario técnico: Revisa que se haya escogido una categoría y un estado.
    # Función técnica:    Devuelve la lista de selecciones faltantes con su mensaje (RN33).
    # Rol arquitectónico: Revisión de los campos de lista desplegable (resultado Tipo B).
    # Diccionario:
    #   - lista desplegable: campo donde se escoge una opción de una lista que se abre al hacer clic.
    #   - Tipo B: respuesta con una tupla (booleano, diccionario de errores).
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - diccionario: colección de pares "clave: valor".
    #   - FA-07 / FA-08: flujos alternativos 07 (categoría sin escoger) y 08 (estado sin escoger).
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - validar_obligatoriedad_listas: método que revisa que se haya escogido categoría y estado.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - RN33: regla de negocio (norma que el sistema debe cumplir) número 33. Categoría, Estado, archivo Word y portada también son obligatorios.
    #   - clave: etiqueta con la que se busca un dato.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    # ───────────────────────────────────────────────────────────
    def validar_obligatoriedad_listas(self):
        # ───────────────────────────────────────────────────────────
        # Elemento:           errores = {}
        # Comentario técnico: Crea un diccionario vacío donde se anotarán los errores.
        # Función técnica:    Guardar un mensaje por cada lista sin selección.
        # Rol arquitectónico: Es lo que el método devolverá al final.
        # Diccionario:
        #   - diccionario: colección de pares "clave: valor".
        #   - {}: diccionario vacío.
        #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - clave: etiqueta con la que se busca un dato.
        #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        # ───────────────────────────────────────────────────────────
        errores = {}

        # ───────────────────────────────────────────────────────────
        # Elemento:           Bloque de validación de categoría
        # Comentario técnico: Convierte la categoría a texto, le quita los espacios de los extremos y cuenta sus caracteres.
        # Función técnica:    Si no queda ningún carácter, anota "Seleccione una categoría" (FA-07).
        # Rol arquitectónico: Aplica la regla RN33 al campo categoria.
        # Diccionario:
        #   - str(): convierte cualquier dato en texto.
        #   - len(): cuenta cuántos caracteres tiene un texto.
        #   - is not None: pregunta "¿tiene algún valor?".
        #   - texto_categoria: variable con el dato categoria convertido en texto y sin espacios en los extremos.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - categoria: dato con el tema de la plantilla, como "Salud".
        #   - strip: acción que entrega el texto sin los espacios del inicio y del final.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - else: significa "en caso contrario"; señala qué se hace cuando la condición del if no se cumple.
        #   - == (dos signos igual): pregunta si dos valores son iguales; responde True o False.
        #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
        #   - RN33: regla de negocio (norma que el sistema debe cumplir) número 33. Categoría, Estado, archivo Word y portada también son obligatorios.
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
        # ───────────────────────────────────────────────────────────
        texto_categoria = str(self.categoria).strip() if self.categoria is not None else ""
        if len(texto_categoria) == 0:
            errores["categoria"] = "Seleccione una categoría"

        # ───────────────────────────────────────────────────────────
        # Elemento:           Bloque de validación de estado
        # Comentario técnico: Convierte el estado a texto, le quita los espacios de los extremos y cuenta sus caracteres.
        # Función técnica:    Si no queda ningún carácter, anota "Seleccione un estado" (FA-08).
        # Rol arquitectónico: Aplica la regla RN33 al campo estado.
        # Diccionario:
        #   - str(): convierte cualquier dato en texto.
        #   - len(): cuenta cuántos caracteres tiene un texto.
        #   - strip: borra los espacios del inicio y del final.
        #   - texto_estado: variable con el dato estado convertido en texto y sin espacios en los extremos.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - estado: dato que indica si la plantilla está ACTIVO o INACTIVO.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - is: pregunta si dos nombres señalan exactamente al mismo objeto; en este archivo se usa para preguntar si un dato es None.
        #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
        #   - None: valor que significa "nada" o "sin valor".
        #   - else: significa "en caso contrario"; señala qué se hace cuando la condición del if no se cumple.
        #   - == (dos signos igual): pregunta si dos valores son iguales; responde True o False.
        #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
        #   - RN33: regla de negocio (norma que el sistema debe cumplir) número 33. Categoría, Estado, archivo Word y portada también son obligatorios.
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
        # ───────────────────────────────────────────────────────────
        texto_estado = str(self.estado).strip() if self.estado is not None else ""
        if len(texto_estado) == 0:
            errores["estado"] = "Seleccione un estado"

        # ───────────────────────────────────────────────────────────
        # Elemento:           if errores: return False, errores
        # Comentario técnico: Si el diccionario de errores tiene algo, responde que la validación falló.
        # Función técnica:    Devolver False junto con las listas sin selección.
        # Rol arquitectónico: Respuesta de error del método (Tipo B).
        # Diccionario:
        #   - if errores: un diccionario con contenido cuenta como "verdadero".
        #   - return: orden que termina el método y entrega una respuesta.
        #   - False: valor booleano "falso".
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - Tipo B: forma de respuesta con dos valores: True o False, y los mensajes de error de cada campo.
        # ───────────────────────────────────────────────────────────
        if errores:
            return False, errores

        # ───────────────────────────────────────────────────────────
        # Elemento:           return True, {}
        # Comentario técnico: Respuesta final cuando las dos listas tienen selección.
        # Función técnica:    Devolver True y un diccionario de errores vacío.
        # Rol arquitectónico: Respuesta de éxito del método (Tipo B).
        # Diccionario:
        #   - True: valor booleano "verdadero".
        #   - {}: diccionario vacío, sin errores.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - Tipo B: forma de respuesta con dos valores: True o False, y los mensajes de error de cada campo.
        # ───────────────────────────────────────────────────────────
        return True, {}

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método validar_longitud_nombre
    # Comentario técnico: Revisa que el nombre tenga entre 5 y 100 caracteres.
    # Función técnica:    Comprueba el tamaño del nombre, contando sin los espacios de los extremos (RN34).
    # Rol arquitectónico: Regla de negocio sobre el nombre (resultado Tipo A).
    # Diccionario:
    #   - longitud: cantidad de caracteres de un texto.
    #   - Tipo A: respuesta en forma de tupla (booleano, mensaje de error o None).
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - None: significa "nada"; aquí quiere decir "no hay mensaje de error".
    #   - FA-11: flujo alternativo 11, ruta cuando el nombre tiene una longitud inválida.
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - validar_longitud_nombre: método que revisa la cantidad de caracteres del nombre.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - RN34: regla de negocio (norma que el sistema debe cumplir) número 34. El Nombre debe tener entre 5 y 100 caracteres, contados sin los espacios al inicio y al final.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
    # ───────────────────────────────────────────────────────────
    def validar_longitud_nombre(self):
        # ───────────────────────────────────────────────────────────
        # Elemento:           nombre_limpio y longitud
        # Comentario técnico: Guarda el nombre sin espacios en los extremos y cuenta cuántos caracteres tiene.
        # Función técnica:    Obtener la medida real del nombre.
        # Rol arquitectónico: Dato necesario para aplicar la regla RN34.
        # Diccionario:
        #   - len(): cuenta cuántos caracteres tiene un texto.
        #   - strip: borra los espacios del inicio y del final.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - nombre_limpio: variable con el nombre sin espacios en los extremos.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - str: tipo de dato "texto"; escrito como str(dato) convierte ese dato en texto.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - nombre: dato con el nombre de la plantilla.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - is: pregunta si dos nombres señalan exactamente al mismo objeto; en este archivo se usa para preguntar si un dato es None.
        #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
        #   - None: valor que significa "nada" o "sin valor".
        #   - else: significa "en caso contrario"; señala qué se hace cuando la condición del if no se cumple.
        #   - longitud: variable con la cantidad de caracteres del texto.
        #   - RN34: regla de negocio (norma que el sistema debe cumplir) número 34. El Nombre debe tener entre 5 y 100 caracteres, contados sin los espacios al inicio y al final.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
        # ───────────────────────────────────────────────────────────
        nombre_limpio = str(self.nombre).strip() if self.nombre is not None else ""
        longitud = len(nombre_limpio)

        # ───────────────────────────────────────────────────────────
        # Elemento:           if 5 <= longitud <= 100
        # Comentario técnico: Pregunta si la longitud está entre 5 y 100, incluyendo ambos números.
        # Función técnica:    Aceptar nombres de 5 a 100 caracteres.
        # Rol arquitectónico: Aplica la regla RN34.
        # Diccionario:
        #   - <=: significa "menor o igual que".
        #   - 5 <= longitud <= 100: se lee "longitud es mayor o igual a 5 y menor o igual a 100".
        #   - return True, None: responde "pasó" y "sin mensaje de error".
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - RN34: regla de negocio (norma que el sistema debe cumplir) número 34. El Nombre debe tener entre 5 y 100 caracteres, contados sin los espacios al inicio y al final.
        #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
        # ───────────────────────────────────────────────────────────
        if 5 <= longitud <= 100:
            return True, None

        # ───────────────────────────────────────────────────────────
        # Elemento:           return False, mensaje
        # Comentario técnico: Respuesta cuando el nombre es muy corto o muy largo.
        # Función técnica:    Devolver False y un mensaje que explica el rango permitido (FA-11).
        # Rol arquitectónico: Respuesta de error del método (Tipo A).
        # Diccionario:
        #   - False: valor booleano "falso", la validación no pasó.
        #   - mensaje: texto que se le mostrará al usuario.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - Tipo A: forma de respuesta con dos valores: True o False, y un mensaje de error, una palabra especial o None.
        # ───────────────────────────────────────────────────────────
        return False, "El nombre debe tener entre 5 y 100 caracteres"

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método validar_longitud_descripcion
    # Comentario técnico: Revisa que la descripción tenga entre 20 y 500 caracteres.
    # Función técnica:    Comprueba el tamaño de la descripción, contando sin los espacios de los extremos (RN35).
    # Rol arquitectónico: Regla de negocio sobre la descripción (resultado Tipo A).
    # Diccionario:
    #   - longitud: cantidad de caracteres de un texto.
    #   - Tipo A: respuesta en forma de tupla (booleano, mensaje de error o None).
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - None: significa "nada"; aquí, "no hay mensaje de error".
    #   - FA-12: flujo alternativo 12, ruta cuando la descripción tiene una longitud inválida.
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - validar_longitud_descripcion: método que revisa la cantidad de caracteres de la descripción.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - RN35: regla de negocio (norma que el sistema debe cumplir) número 35. La Descripción debe tener entre 20 y 500 caracteres, contados sin los espacios al inicio y al final.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
    # ───────────────────────────────────────────────────────────
    def validar_longitud_descripcion(self):
        # ───────────────────────────────────────────────────────────
        # Elemento:           descripcion_limpia y longitud
        # Comentario técnico: Guarda la descripción sin espacios en los extremos y cuenta cuántos caracteres tiene.
        # Función técnica:    Obtener la medida real de la descripción.
        # Rol arquitectónico: Dato necesario para aplicar la regla RN35.
        # Diccionario:
        #   - len(): cuenta cuántos caracteres tiene un texto.
        #   - strip: borra los espacios del inicio y del final.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - descripcion_limpia: variable con la descripción sin espacios en los extremos.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - str: tipo de dato "texto"; escrito como str(dato) convierte ese dato en texto.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - descripcion: dato con la explicación de para qué sirve la plantilla.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - is: pregunta si dos nombres señalan exactamente al mismo objeto; en este archivo se usa para preguntar si un dato es None.
        #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
        #   - None: valor que significa "nada" o "sin valor".
        #   - else: significa "en caso contrario"; señala qué se hace cuando la condición del if no se cumple.
        #   - longitud: variable con la cantidad de caracteres del texto.
        #   - RN35: regla de negocio (norma que el sistema debe cumplir) número 35. La Descripción debe tener entre 20 y 500 caracteres, contados sin los espacios al inicio y al final.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
        # ───────────────────────────────────────────────────────────
        descripcion_limpia = str(self.descripcion).strip() if self.descripcion is not None else ""
        longitud = len(descripcion_limpia)

        # ───────────────────────────────────────────────────────────
        # Elemento:           if 20 <= longitud <= 500
        # Comentario técnico: Pregunta si la longitud está entre 20 y 500, incluyendo ambos números.
        # Función técnica:    Aceptar descripciones de 20 a 500 caracteres.
        # Rol arquitectónico: Aplica la regla RN35.
        # Diccionario:
        #   - <=: significa "menor o igual que".
        #   - rango cerrado: rango que sí incluye sus dos extremos (20 y 500 son válidos).
        #   - return True, None: responde "pasó" y "sin mensaje de error".
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - longitud: variable con la cantidad de caracteres del texto.
        #   - RN35: regla de negocio (norma que el sistema debe cumplir) número 35. La Descripción debe tener entre 20 y 500 caracteres, contados sin los espacios al inicio y al final.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
        # ───────────────────────────────────────────────────────────
        if 20 <= longitud <= 500:
            return True, None

        # ───────────────────────────────────────────────────────────
        # Elemento:           return False, mensaje
        # Comentario técnico: Respuesta cuando la descripción es muy corta o muy larga.
        # Función técnica:    Devolver False y un mensaje que explica el rango permitido (FA-12).
        # Rol arquitectónico: Respuesta de error del método (Tipo A).
        # Diccionario:
        #   - False: valor booleano "falso", la validación no pasó.
        #   - mensaje: texto que se le mostrará al usuario.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - Tipo A: forma de respuesta con dos valores: True o False, y un mensaje de error, una palabra especial o None.
        # ───────────────────────────────────────────────────────────
        return False, "La descripción debe tener entre 20 y 500 caracteres"

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método validar_formato_version
    # Comentario técnico: Revisa que la versión tenga la forma "número punto número", como 1.0 o 12.34.
    # Función técnica:    Usa una expresión regular con el patrón [0-9]{1,2}\.[0-9]{1,2} (RN36).
    # Rol arquitectónico: Revisión de la forma del dato versión (resultado Tipo A).
    # Diccionario:
    #   - expresión regular: receta corta que describe cómo debe verse un texto.
    #   - patrón: la receta misma. Aquí: de 1 a 2 dígitos, un punto, de 1 a 2 dígitos.
    #   - re.fullmatch: orden que revisa que TODO el texto, de principio a fin, siga el patrón.
    #   - Tipo A: respuesta en forma de tupla (booleano, mensaje o None).
    #   - FA-13: flujo alternativo 13, ruta cuando el formato de versión es inválido.
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - validar_formato_version: método que revisa que la versión tenga la forma número.número.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - RN36: regla de negocio (norma que el sistema debe cumplir) número 36. La Versión debe tener el formato número.número: uno o dos dígitos, un punto y uno o dos dígitos. Por ejemplo 1.0, 2.1 o 10.25.
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    #   - dígito: cada uno de los símbolos del 0 al 9.
    # ───────────────────────────────────────────────────────────
    def validar_formato_version(self):
        # ───────────────────────────────────────────────────────────
        # Elemento:           version_limpia
        # Comentario técnico: Guarda la versión como texto y sin espacios en los extremos.
        # Función técnica:    Dejar el dato listo para revisar su forma.
        # Rol arquitectónico: Dato necesario para aplicar la regla RN36.
        # Diccionario:
        #   - str(): convierte cualquier dato en texto.
        #   - strip: borra los espacios del inicio y del final.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - version_limpia: variable con la versión sin espacios en los extremos.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - version: dato con el número de edición del documento, como "1.0".
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - is: pregunta si dos nombres señalan exactamente al mismo objeto; en este archivo se usa para preguntar si un dato es None.
        #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
        #   - None: valor que significa "nada" o "sin valor".
        #   - else: significa "en caso contrario"; señala qué se hace cuando la condición del if no se cumple.
        #   - RN36: regla de negocio (norma que el sistema debe cumplir) número 36. La Versión debe tener el formato número.número: uno o dos dígitos, un punto y uno o dos dígitos. Por ejemplo 1.0, 2.1 o 10.25.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - dígito: cada uno de los símbolos del 0 al 9.
        # ───────────────────────────────────────────────────────────
        version_limpia = str(self.version).strip() if self.version is not None else ""

        # ───────────────────────────────────────────────────────────
        # Elemento:           if re.fullmatch(patrón, version_limpia)
        # Comentario técnico: Compara el texto con la receta: 1 o 2 dígitos, un punto, 1 o 2 dígitos.
        # Función técnica:    Aceptar "1.0" o "12.34" y rechazar "1", "1,0" o "uno.cero".
        # Rol arquitectónico: Aplica la regla RN36.
        # Diccionario:
        #   - r"...": texto "crudo": Python no interpreta las barras invertidas como códigos especiales.
        #   - [0-9]: cualquier dígito del 0 al 9. No se usa \d (atajo para «dígito») porque también admite dígitos de otros alfabetos.
        #   - {1,2}: "mínimo 1 vez y máximo 2 veces" lo que está justo antes.
        #   - \.: un punto de verdad (sin la barra, el punto significaría "cualquier carácter").
        #   - if re.fullmatch(...): si el texto sigue el patrón, el resultado cuenta como verdadero; si no, fullmatch devuelve None, que cuenta como falso.
        #   - version_limpia: variable con la versión sin espacios en los extremos.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - True: valor booleano "verdadero"; aquí indica que la revisión o la operación salió bien.
        #   - None: valor que significa "nada" o "sin valor".
        #   - RN36: regla de negocio (norma que el sistema debe cumplir) número 36. La Versión debe tener el formato número.número: uno o dos dígitos, un punto y uno o dos dígitos. Por ejemplo 1.0, 2.1 o 10.25.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - dígito: cada uno de los símbolos del 0 al 9.
        #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
        # ───────────────────────────────────────────────────────────
        if re.fullmatch(r"[0-9]{1,2}\.[0-9]{1,2}", version_limpia):
            return True, None

        # ───────────────────────────────────────────────────────────
        # Elemento:           return False, mensaje
        # Comentario técnico: Respuesta cuando la versión no tiene la forma correcta.
        # Función técnica:    Devolver False y un mensaje con un ejemplo (FA-13).
        # Rol arquitectónico: Respuesta de error del método (Tipo A).
        # Diccionario:
        #   - False: valor booleano "falso", la validación no pasó.
        #   - mensaje: texto que se le mostrará al usuario.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - Tipo A: forma de respuesta con dos valores: True o False, y un mensaje de error, una palabra especial o None.
        # ───────────────────────────────────────────────────────────
        return False, "La versión debe tener el formato número.número, por ejemplo 1.0"

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método validar_precio_digitos
    # Comentario técnico: Revisa que el precio tenga solo dígitos del 0 al 9, sin puntos, comas, símbolos ni espacios.
    # Función técnica:    Mira carácter por carácter, sin quitar espacios (RN37).
    # Rol arquitectónico: Revisión de los caracteres permitidos en el precio (resultado Tipo A).
    # Diccionario:
    #   - dígito: cada uno de los símbolos 0, 1, 2, 3, 4, 5, 6, 7, 8, 9.
    #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
    #   - Tipo A: respuesta en forma de tupla (booleano, mensaje o None).
    #   - FA-14: flujo alternativo 14, ruta cuando el precio tiene caracteres no permitidos.
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - validar_precio_digitos: método que revisa que el precio tenga solo dígitos.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - RN37: regla de negocio (norma que el sistema debe cumplir) número 37. El Precio debe contener solo dígitos: sin puntos, comas, espacios ni el símbolo $.
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    # ───────────────────────────────────────────────────────────
    def validar_precio_digitos(self):
        # ───────────────────────────────────────────────────────────
        # Elemento:           precio_texto
        # Comentario técnico: Guarda el precio como texto SIN quitar espacios.
        # Función técnica:    Conservar los espacios para poder detectarlos como error.
        # Rol arquitectónico: Dato necesario para aplicar la regla RN37.
        # Diccionario:
        #   - str(): convierte cualquier dato en texto.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - precio_texto: variable con el precio convertido en texto, conservando los espacios.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - precio: dato con el valor de la plantilla en pesos.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - is: pregunta si dos nombres señalan exactamente al mismo objeto; en este archivo se usa para preguntar si un dato es None.
        #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
        #   - None: valor que significa "nada" o "sin valor".
        #   - else: significa "en caso contrario"; señala qué se hace cuando la condición del if no se cumple.
        #   - RN37: regla de negocio (norma que el sistema debe cumplir) número 37. El Precio debe contener solo dígitos: sin puntos, comas, espacios ni el símbolo $.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - dígito: cada uno de los símbolos del 0 al 9.
        # ───────────────────────────────────────────────────────────
        precio_texto = str(self.precio) if self.precio is not None else ""

        # ───────────────────────────────────────────────────────────
        # Elemento:           if len(precio_texto) == 0
        # Comentario técnico: Pregunta si el precio no tiene ningún carácter.
        # Función técnica:    Rechazar el precio vacío con el mensaje FA-14.
        # Rol arquitectónico: Revisión previa antes de recorrer los caracteres.
        # Diccionario:
        #   - len(): cuenta cuántos caracteres tiene un texto.
        #   - ==: pregunta "¿es igual a?".
        #   - return False, mensaje: responde "no pasó" y explica por qué.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - precio_texto: variable con el precio convertido en texto, conservando los espacios.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
        # ───────────────────────────────────────────────────────────
        if len(precio_texto) == 0:
            return False, "El precio debe contener solo números, sin puntos, comas ni símbolos"

        # ───────────────────────────────────────────────────────────
        # Elemento:           for caracter in precio_texto + if not ("0" <= caracter <= "9")
        # Comentario técnico: Recorre el precio carácter por carácter y comprueba que cada uno esté entre "0" y "9".
        # Función técnica:    Rechazar cualquier símbolo, espacio, punto, coma o dígito de otro alfabeto.
        # Rol arquitectónico: Aplica la regla RN37.
        # Diccionario:
        #   - for ... in: ciclo que repite lo de adentro una vez por cada elemento. Aquí, una vez por cada carácter.
        #   - not: palabra que invierte una condición ("no cumple").
        #   - "0" <= caracter <= "9": se lee "el carácter está entre el 0 y el 9".
        #   - if dentro de for: la pregunta se repite con cada carácter del precio.
        #   - precio_texto: variable con el precio convertido en texto, conservando los espacios.
        #   - RN37: regla de negocio (norma que el sistema debe cumplir) número 37. El Precio debe contener solo dígitos: sin puntos, comas, espacios ni el símbolo $.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - ciclo: repetición de unas instrucciones.
        #   - dígito: cada uno de los símbolos del 0 al 9.
        # ───────────────────────────────────────────────────────────
        for caracter in precio_texto:
            if not ("0" <= caracter <= "9"):
                # ───────────────────────────────────────────────────────────
                # Elemento:           return False dentro del ciclo for
                # Comentario técnico: Responde con error apenas aparece un carácter que no es un dígito.
                # Función técnica:    Detener el ciclo y el método en el primer carácter no permitido; los siguientes ya no se revisan.
                # Rol arquitectónico: Salida temprana de la regla RN37.
                # Diccionario:
                #   - return dentro de un ciclo: termina de inmediato el ciclo y también el método completo.
                #   - salida temprana: responder en cuanto ya se conoce el resultado.
                #   - ejemplo: en "12a4" el método responde al llegar a la "a" y no revisa el "4".
                #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
                #   - RN37: regla de negocio (norma que el sistema debe cumplir) número 37. El Precio debe contener solo dígitos: sin puntos, comas, espacios ni el símbolo $.
                #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
                #   - método: acción con nombre que sabe realizar un elemento del programa.
                #   - dígito: cada uno de los símbolos del 0 al 9.
                #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
                # ───────────────────────────────────────────────────────────
                return False, "El precio debe contener solo números, sin puntos, comas ni símbolos"

        # ───────────────────────────────────────────────────────────
        # Elemento:           return True, None
        # Comentario técnico: Respuesta cuando todos los caracteres son dígitos.
        # Función técnica:    Devolver True (pasó) y None (sin mensaje de error).
        # Rol arquitectónico: Respuesta de éxito del método (Tipo A).
        # Diccionario:
        #   - True: valor booleano "verdadero".
        #   - None: significa "nada", aquí "no hay error que mostrar".
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - dígito: cada uno de los símbolos del 0 al 9.
        #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
        #   - Tipo A: forma de respuesta con dos valores: True o False, y un mensaje de error, una palabra especial o None.
        # ───────────────────────────────────────────────────────────
        return True, None

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método validar_precio_rango
    # Comentario técnico: Convierte el precio a número y revisa que sea mayor que 0 y no pase de 1.000.000.
    # Función técnica:    Comprobar el límite inferior y el límite superior del precio (RN38).
    # Rol arquitectónico: Revisión del valor del precio (resultado Tipo A).
    # Diccionario:
    #   - rango: los valores permitidos entre un mínimo y un máximo.
    #   - PRECIO_MAXIMO: constante con el tope de 1.000.000 de pesos colombianos.
    #   - Tipo A: respuesta en forma de tupla (booleano, mensaje o None).
    #   - FA-15: flujo alternativo 15, ruta cuando el precio es 0 o supera el tope.
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - validar_precio_rango: método que revisa que el precio esté entre 1 y 1.000.000.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - RN38: regla de negocio (norma que el sistema debe cumplir) número 38. El Precio debe ser mayor que 0 y no superar 1.000.000 de pesos colombianos.
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    #   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
    # ───────────────────────────────────────────────────────────
    def validar_precio_rango(self):
        # ───────────────────────────────────────────────────────────
        # Elemento:           try: precio_entero = int(self.precio) / except
        # Comentario técnico: Intenta convertir el precio en número; si no puede, atrapa el error y responde con un mensaje.
        # Función técnica:    Evitar que el programa se caiga si el precio no es un número válido.
        # Rol arquitectónico: Protección antes de comparar el rango.
        # Diccionario:
        #   - try / except: try contiene instrucciones que pueden fallar; except se ejecuta si ocurre el error indicado, y así el programa no se detiene.
        #   - int(): convierte un texto como "500" en el número entero 500.
        #   - ValueError: error que aparece cuando un texto no se puede convertir a número.
        #   - TypeError: error que aparece cuando se usa un tipo de dato equivocado.
        #   - except (ValueError, TypeError): los paréntesis agrupan dos tipos de error; el bloque atrapa cualquiera de los dos.
        #   - return dentro de except: si la conversión falla, el método termina allí.
        #   - precio_entero: variable con el precio convertido en número sin decimales.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - precio: dato con el valor de la plantilla en pesos.
        #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - variable: nombre que guarda un dato para usarlo después.
        # ───────────────────────────────────────────────────────────
        try:
            precio_entero = int(self.precio)
        except (ValueError, TypeError):
            return False, "El precio debe contener solo números, sin puntos, comas ni símbolos"

        # ───────────────────────────────────────────────────────────
        # Elemento:           if 0 < precio_entero <= PRECIO_MAXIMO
        # Comentario técnico: Pregunta si el precio es mayor que 0 y menor o igual que 1.000.000.
        # Función técnica:    Aceptar precios desde 1 hasta 1.000.000.
        # Rol arquitectónico: Aplica la regla RN38.
        # Diccionario:
        #   - <: significa "menor que" (el 0 queda excluido).
        #   - <=: significa "menor o igual que" (el 1.000.000 queda incluido).
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - precio_entero: variable con el precio convertido en número sin decimales.
        #   - PRECIO_MAXIMO: precio más alto permitido: 1.000.000 de pesos.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - True: valor booleano "verdadero"; aquí indica que la revisión o la operación salió bien.
        #   - None: valor que significa "nada" o "sin valor".
        #   - RN38: regla de negocio (norma que el sistema debe cumplir) número 38. El Precio debe ser mayor que 0 y no superar 1.000.000 de pesos colombianos.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - variable: nombre que guarda un dato para usarlo después.
        # ───────────────────────────────────────────────────────────
        if 0 < precio_entero <= PRECIO_MAXIMO:
            return True, None

        # ───────────────────────────────────────────────────────────
        # Elemento:           return False, mensaje
        # Comentario técnico: Respuesta cuando el precio es 0 o supera el tope.
        # Función técnica:    Devolver False y un mensaje que explica el rango permitido (FA-15).
        # Rol arquitectónico: Respuesta de error del método (Tipo A).
        # Diccionario:
        #   - False: valor booleano "falso", la validación no pasó.
        #   - mensaje: texto que se le mostrará al usuario.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - Tipo A: forma de respuesta con dos valores: True o False, y un mensaje de error, una palabra especial o None.
        # ───────────────────────────────────────────────────────────
        return False, "El precio debe ser mayor que 0 y no superar $ 1.000.000"

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método validar_categoria
    # Comentario técnico: Revisa que la categoría sea exactamente una de las seis permitidas.
    # Función técnica:    Compara con la lista CATEGORIAS_VALIDAS respetando mayúsculas y tildes (RN39).
    # Rol arquitectónico: Revisión de que el valor esté dentro de las opciones permitidas (resultado Tipo A).
    # Diccionario:
    #   - CATEGORIAS_VALIDAS: tupla con las seis categorías autorizadas.
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - Tipo A: respuesta en forma de tupla (booleano, mensaje o None).
    #   - FA-16: flujo alternativo 16, ruta cuando la categoría no es válida.
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - validar_categoria: método que revisa que la categoría sea una de las permitidas.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - RN39: regla de negocio (norma que el sistema debe cumplir) número 39. La Categoría debe ser exactamente una de estas: Salud, Educación, Laboral, Pensión, Derecho de petición o Habeas data.
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    # ───────────────────────────────────────────────────────────
    def validar_categoria(self):
        # ───────────────────────────────────────────────────────────
        # Elemento:           if self.categoria in CATEGORIAS_VALIDAS
        # Comentario técnico: Pregunta si la categoría está dentro de la lista permitida.
        # Función técnica:    Aceptar solo categorías escritas exactamente igual que en la lista.
        # Rol arquitectónico: Aplica la regla RN39.
        # Diccionario:
        #   - in: pregunta "¿este valor está dentro de este grupo?". Responde True o False.
        #   - mayúsculas y tildes: "salud" no es igual a "Salud", y "Educacion" no es igual a "Educación".
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - categoria: dato con el tema de la plantilla, como "Salud".
        #   - CATEGORIAS_VALIDAS: tupla con las seis categorías permitidas.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - True: valor booleano "verdadero"; aquí indica que la revisión o la operación salió bien.
        #   - None: valor que significa "nada" o "sin valor".
        #   - RN39: regla de negocio (norma que el sistema debe cumplir) número 39. La Categoría debe ser exactamente una de estas: Salud, Educación, Laboral, Pensión, Derecho de petición o Habeas data.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
        #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        # ───────────────────────────────────────────────────────────
        if self.categoria in CATEGORIAS_VALIDAS:
            return True, None

        # ───────────────────────────────────────────────────────────
        # Elemento:           return False, mensaje
        # Comentario técnico: Respuesta cuando la categoría no está en la lista.
        # Función técnica:    Devolver False y un mensaje que pide escoger una categoría válida (FA-16).
        # Rol arquitectónico: Respuesta de error del método (Tipo A).
        # Diccionario:
        #   - False: valor booleano "falso", la validación no pasó.
        #   - mensaje: texto que se le mostrará al usuario.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - Tipo A: forma de respuesta con dos valores: True o False, y un mensaje de error, una palabra especial o None.
        # ───────────────────────────────────────────────────────────
        return False, "Seleccione una categoría válida"

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método validar_estado
    # Comentario técnico: Revisa que el estado sea exactamente ACTIVO o INACTIVO.
    # Función técnica:    Compara con la lista ESTADOS_VALIDOS; "activo" en minúsculas no sirve (RN40).
    # Rol arquitectónico: Revisión de que el valor esté dentro de las opciones permitidas (resultado Tipo A).
    # Diccionario:
    #   - ESTADOS_VALIDOS: tupla que contiene solo "ACTIVO" e "INACTIVO".
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - Tipo A: respuesta en forma de tupla (booleano, mensaje o None).
    #   - FA-17: flujo alternativo 17, ruta cuando el estado no es válido.
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - validar_estado: método que revisa que el estado sea ACTIVO o INACTIVO.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - RN40: regla de negocio (norma que el sistema debe cumplir) número 40. El Estado debe ser exactamente ACTIVO o INACTIVO. El Sistema nunca asigna un estado por su cuenta.
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    # ───────────────────────────────────────────────────────────
    def validar_estado(self):
        # ───────────────────────────────────────────────────────────
        # Elemento:           if self.estado in ESTADOS_VALIDOS
        # Comentario técnico: Pregunta si el estado está dentro de la lista permitida.
        # Función técnica:    Aceptar solo "ACTIVO" o "INACTIVO" escritos exactamente así.
        # Rol arquitectónico: Aplica la regla RN40.
        # Diccionario:
        #   - in: pregunta "¿este valor está dentro de este grupo?". Responde True o False.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - estado: dato que indica si la plantilla está ACTIVO o INACTIVO.
        #   - ESTADOS_VALIDOS: tupla con los dos estados permitidos: ACTIVO e INACTIVO.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - True: valor booleano "verdadero"; aquí indica que la revisión o la operación salió bien.
        #   - None: valor que significa "nada" o "sin valor".
        #   - RN40: regla de negocio (norma que el sistema debe cumplir) número 40. El Estado debe ser exactamente ACTIVO o INACTIVO. El Sistema nunca asigna un estado por su cuenta.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
        #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        # ───────────────────────────────────────────────────────────
        if self.estado in ESTADOS_VALIDOS:
            return True, None

        # ───────────────────────────────────────────────────────────
        # Elemento:           return False, mensaje
        # Comentario técnico: Respuesta cuando el estado no está en la lista.
        # Función técnica:    Devolver False y un mensaje que pide escoger un estado válido (FA-17).
        # Rol arquitectónico: Respuesta de error del método (Tipo A).
        # Diccionario:
        #   - False: valor booleano "falso", la validación no pasó.
        #   - mensaje: texto que se le mostrará al usuario.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - Tipo A: forma de respuesta con dos valores: True o False, y un mensaje de error, una palabra especial o None.
        # ───────────────────────────────────────────────────────────
        return False, "Seleccione un estado válido"

    # ── GRUPO C: VALIDACIONES DE ARCHIVOS (NOMBRE Y TAMAÑO) ─────────

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método validar_archivo_word
    # Comentario técnico: Revisa que se haya adjuntado un archivo Word, que termine en .docx y que no pese más de 5 MB.
    # Función técnica:    Hace tres revisiones en orden: que exista, que sea del tipo correcto y que no sea muy pesado (RN33, RN41, RN42).
    # Rol arquitectónico: Revisión de los datos del archivo, no de su contenido (resultado Tipo A).
    # Diccionario:
    #   - parámetros nombre_archivo y tamano_bytes: datos que el método recibe al ser llamado: el nombre del archivo y su peso.
    #   - os.path.splitext: orden que separa "contrato.docx" en dos partes: "contrato" y ".docx".
    #   - LIMITE_WORD_BYTES: constante con el peso máximo, 5.242.880 bytes (5 MB).
    #   - Tipo A: respuesta en forma de tupla (booleano, mensaje o None).
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - validar_archivo_word: método que revisa nombre y peso del documento Word.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - RN33: regla de negocio (norma que el sistema debe cumplir) número 33. Categoría, Estado, archivo Word y portada también son obligatorios.
    #   - RN41: regla de negocio (norma que el sistema debe cumplir) número 41. El archivo debe tener extensión .docx. No se acepta .doc ni otros formatos.
    #   - RN42: regla de negocio (norma que el sistema debe cumplir) número 42. El archivo Word no puede superar 5 MB.
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    #   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
    #   - byte: unidad para medir el tamaño de un archivo; una letra sin tilde suele ocupar un byte.
    # ───────────────────────────────────────────────────────────
    def validar_archivo_word(self, nombre_archivo, tamano_bytes):
        # ───────────────────────────────────────────────────────────
        # Elemento:           Revisión 1: que haya un archivo
        # Comentario técnico: Pregunta si el nombre del archivo no llegó o está en blanco.
        # Función técnica:    Exigir que se haya adjuntado el archivo Word (RN33).
        # Rol arquitectónico: Primera barrera de la validación del archivo.
        # Diccionario:
        #   - is None: pregunta "¿no hay nada?".
        #   - or: palabra que significa "o". Basta con que una de las dos condiciones sea verdadera.
        #   - strip: borra los espacios del inicio y del final.
        #   - == "": pregunta "¿es un texto vacío?".
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - nombre_archivo: dato recibido con el nombre del archivo.
        #   - str: tipo de dato "texto"; escrito como str(dato) convierte ese dato en texto.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
        #   - RN33: regla de negocio (norma que el sistema debe cumplir) número 33. Categoría, Estado, archivo Word y portada también son obligatorios.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        # ───────────────────────────────────────────────────────────
        if nombre_archivo is None or str(nombre_archivo).strip() == "":
            return False, "Adjunte el archivo Word"

        # ───────────────────────────────────────────────────────────
        # Elemento:           Revisión 2: que sea .docx
        # Comentario técnico: Separa la terminación del nombre, la pasa a minúsculas y mira si es .docx.
        # Función técnica:    Aceptar "informe.docx" y también "informe.DOCX" (RN41).
        # Rol arquitectónico: Segunda barrera de la validación del archivo.
        # Diccionario:
        #   - _ (guion bajo): nombre que se usa para un dato que no se va a necesitar. Aquí es la parte "informe".
        #   - extensión: terminación del nombre de un archivo, desde el último punto, que indica su tipo. Ejemplo: .docx o .png.
        #   - lower(): convierte un texto a minúsculas.
        #   - not in: pregunta "¿este valor NO está dentro de este grupo?".
        #   - _, extension = ...: splitext entrega dos partes y la coma reparte cada una en un nombre, en el mismo orden.
        #   - os.path.splitext: separa un nombre de archivo en dos partes: el nombre y la terminación.
        #   - str: tipo de dato "texto"; escrito como str(dato) convierte ese dato en texto.
        #   - nombre_archivo: dato recibido con el nombre del archivo.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - EXTENSIONES_WORD: terminaciones aceptadas para el documento: .docx.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
        #   - RN41: regla de negocio (norma que el sistema debe cumplir) número 41. El archivo debe tener extensión .docx. No se acepta .doc ni otros formatos.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        # ───────────────────────────────────────────────────────────
        _, extension = os.path.splitext(str(nombre_archivo))
        if extension.lower() not in EXTENSIONES_WORD:
            return False, "El archivo debe ser un documento Word (.docx)"

        # ───────────────────────────────────────────────────────────
        # Elemento:           Revisión 3: que no pese demasiado
        # Comentario técnico: Compara el peso del archivo con el límite de 5 MB.
        # Función técnica:    Rechazar archivos más pesados que LIMITE_WORD_BYTES (RN42).
        # Rol arquitectónico: Tercera barrera de la validación del archivo.
        # Diccionario:
        #   - >: significa "mayor que".
        #   - byte: unidad para medir el tamaño de un archivo; una letra sin tilde suele ocupar un byte.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - tamano_bytes: dato recibido con el peso del archivo medido en bytes.
        #   - LIMITE_WORD_BYTES: peso máximo del archivo Word: 5.242.880 bytes (5 MB).
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
        #   - RN42: regla de negocio (norma que el sistema debe cumplir) número 42. El archivo Word no puede superar 5 MB.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        # ───────────────────────────────────────────────────────────
        if tamano_bytes > LIMITE_WORD_BYTES:
            return False, "El archivo Word no puede superar 5 MB"

        # ───────────────────────────────────────────────────────────
        # Elemento:           return True, None
        # Comentario técnico: Respuesta cuando pasó las tres revisiones.
        # Función técnica:    Devolver True (pasó) y None (sin mensaje de error).
        # Rol arquitectónico: Respuesta de éxito del método (Tipo A).
        # Diccionario:
        #   - True: valor booleano "verdadero".
        #   - None: significa "nada", aquí "no hay error que mostrar".
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - Tipo A: forma de respuesta con dos valores: True o False, y un mensaje de error, una palabra especial o None.
        # ───────────────────────────────────────────────────────────
        return True, None

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método validar_portada
    # Comentario técnico: Revisa que se haya adjuntado una imagen, que sea JPG o PNG y que no pese más de 2 MB.
    # Función técnica:    Hace tres revisiones en orden: que exista, que sea del tipo correcto y que no sea muy pesada (RN33, RN43, RN44).
    # Rol arquitectónico: Revisión de los datos de la imagen, no de su contenido (resultado Tipo A).
    # Diccionario:
    #   - parámetros nombre_archivo y tamano_bytes: datos que el método recibe: el nombre de la imagen y su peso.
    #   - EXTENSIONES_PORTADA: tupla con las terminaciones permitidas: .jpg, .jpeg y .png.
    #   - LIMITE_PORTADA_BYTES: constante con el peso máximo, 2.097.152 bytes (2 MB).
    #   - Tipo A: respuesta en forma de tupla (booleano, mensaje o None).
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - validar_portada: método que revisa nombre y peso de la imagen.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - RN33: regla de negocio (norma que el sistema debe cumplir) número 33. Categoría, Estado, archivo Word y portada también son obligatorios.
    #   - RN43: regla de negocio (norma que el sistema debe cumplir) número 43. La portada debe tener extensión .jpg, .jpeg o .png.
    #   - RN44: regla de negocio (norma que el sistema debe cumplir) número 44. La portada no puede superar 2 MB.
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    #   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
    #   - byte: unidad para medir el tamaño de un archivo; una letra sin tilde suele ocupar un byte.
    # ───────────────────────────────────────────────────────────
    def validar_portada(self, nombre_archivo, tamano_bytes):
        # ───────────────────────────────────────────────────────────
        # Elemento:           Revisión 1: que haya una imagen
        # Comentario técnico: Pregunta si el nombre de la imagen no llegó o está en blanco.
        # Función técnica:    Exigir que se haya adjuntado la portada (RN33).
        # Rol arquitectónico: Primera barrera de la validación de la portada.
        # Diccionario:
        #   - is None: pregunta "¿no hay nada?".
        #   - or: palabra que significa "o". Basta con que una de las dos condiciones sea verdadera.
        #   - strip: borra los espacios del inicio y del final.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - nombre_archivo: dato recibido con el nombre del archivo.
        #   - str: tipo de dato "texto"; escrito como str(dato) convierte ese dato en texto.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - == (dos signos igual): pregunta si dos valores son iguales; responde True o False.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
        #   - RN33: regla de negocio (norma que el sistema debe cumplir) número 33. Categoría, Estado, archivo Word y portada también son obligatorios.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        # ───────────────────────────────────────────────────────────
        if nombre_archivo is None or str(nombre_archivo).strip() == "":
            return False, "Adjunte la imagen de portada"

        # ───────────────────────────────────────────────────────────
        # Elemento:           Revisión 2: que sea JPG, JPEG o PNG
        # Comentario técnico: Separa la terminación del nombre, la pasa a minúsculas y mira si es una permitida.
        # Función técnica:    Aceptar "foto.png" y también "foto.PNG" (RN43).
        # Rol arquitectónico: Segunda barrera de la validación de la portada.
        # Diccionario:
        #   - _ (guion bajo): nombre que se usa para un dato que no se va a necesitar. Aquí es la parte "foto".
        #   - extensión: terminación del nombre de un archivo, desde el último punto, que indica su tipo. Ejemplo: .docx o .png.
        #   - lower(): convierte un texto a minúsculas.
        #   - not in: pregunta "¿este valor NO está dentro de este grupo?".
        #   - _, extension = ...: splitext entrega dos partes y la coma reparte cada una en un nombre, en el mismo orden.
        #   - os.path.splitext: separa un nombre de archivo en dos partes: el nombre y la terminación.
        #   - str: tipo de dato "texto"; escrito como str(dato) convierte ese dato en texto.
        #   - nombre_archivo: dato recibido con el nombre del archivo.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - EXTENSIONES_PORTADA: terminaciones aceptadas para la imagen: .jpg, .jpeg y .png.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
        #   - RN43: regla de negocio (norma que el sistema debe cumplir) número 43. La portada debe tener extensión .jpg, .jpeg o .png.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        # ───────────────────────────────────────────────────────────
        _, extension = os.path.splitext(str(nombre_archivo))
        if extension.lower() not in EXTENSIONES_PORTADA:
            return False, "La portada debe ser una imagen JPG o PNG"

        # ───────────────────────────────────────────────────────────
        # Elemento:           Revisión 3: que no pese demasiado
        # Comentario técnico: Compara el peso de la imagen con el límite de 2 MB.
        # Función técnica:    Rechazar imágenes más pesadas que LIMITE_PORTADA_BYTES (RN44).
        # Rol arquitectónico: Tercera barrera de la validación de la portada.
        # Diccionario:
        #   - >: significa "mayor que".
        #   - byte: unidad para medir el tamaño de un archivo; una letra sin tilde suele ocupar un byte.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - tamano_bytes: dato recibido con el peso del archivo medido en bytes.
        #   - LIMITE_PORTADA_BYTES: peso máximo de la portada: 2.097.152 bytes (2 MB).
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
        #   - RN44: regla de negocio (norma que el sistema debe cumplir) número 44. La portada no puede superar 2 MB.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        # ───────────────────────────────────────────────────────────
        if tamano_bytes > LIMITE_PORTADA_BYTES:
            return False, "La portada no puede superar 2 MB"

        # ───────────────────────────────────────────────────────────
        # Elemento:           return True, None
        # Comentario técnico: Respuesta cuando pasó las tres revisiones.
        # Función técnica:    Devolver True (pasó) y None (sin mensaje de error).
        # Rol arquitectónico: Respuesta de éxito del método (Tipo A).
        # Diccionario:
        #   - True: valor booleano "verdadero".
        #   - None: significa "nada", aquí "no hay error que mostrar".
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - Tipo A: forma de respuesta con dos valores: True o False, y un mensaje de error, una palabra especial o None.
        # ───────────────────────────────────────────────────────────
        return True, None

    # ── GRUPO D: UNICIDAD Y ORQUESTACIÓN ───────────────────────

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método validar_unicidad
    # Comentario técnico: Pregunta a la base de datos si ya existe otra plantilla con el mismo nombre y la misma versión.
    # Función técnica:    Busca el par (nombre, versión) sin distinguir mayúsculas de minúsculas (RN46, RN52).
    # Rol arquitectónico: Regla que evita plantillas repetidas, apoyada en la base de datos (resultado Tipo A).
    # Diccionario:
    #   - unicidad: que algo no se repita; aquí, que no haya dos plantillas con el mismo nombre y versión.
    #   - COLLATE NOCASE: se escribe en una comparación SQL para no distinguir mayúsculas de minúsculas en las letras sin tilde: "Contrato" y "CONTRATO" se toman como iguales.
    #   - fetchone: método del cursor que entrega la primera fila de la respuesta, o None si no hubo ninguna.
    #   - try / except / finally: try contiene instrucciones que pueden fallar; except se ejecuta si ocurre el error indicado, y así el programa no se detiene; finally se ejecuta siempre al terminar, haya o no error.
    #   - consulta parametrizada: consulta SQL donde los datos se envían aparte, con signos "?", para evitar trampas llamadas inyección SQL.
    #   - inyección SQL: ataque que consiste en escribir órdenes SQL dentro de un campo de texto para engañar a la base de datos.
    #   - importación local: traer una herramienta dentro de un método, en vez de arriba del archivo.
    #   - f-string: texto con una f delante que permite meter variables entre llaves. Ejemplo: f"Hola {nombre}".
    #   - excluir_id=None: valor por defecto; si al llamar el método no se envía excluir_id, vale None.
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - validar_unicidad: método que busca otra plantilla con el mismo nombre y versión.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - RN46: regla de negocio (norma que el sistema debe cumplir) número 46. La combinación Nombre + Versión no puede repetirse entre plantillas. No se distinguen mayúsculas de minúsculas en letras sin tilde; en letras con tilde sí se distinguen: "Educación" y "EDUCACIÓN" se consideran diferentes. Se ignoran los espacios al inicio y al final. El mismo nombre con otra versión es válido.
    #   - RN52: regla de negocio (norma que el sistema debe cumplir) número 52. Al editar se aplican las validaciones de las Actividades 9 a 17, con dos diferencias: los archivos solo se validan si se seleccionan, y la unicidad de Nombre + Versión excluye a la propia plantilla.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - cursor: mensajero que envía las órdenes al sistema que guarda la información y recibe sus respuestas.
    #   - Tipo A: forma de respuesta con dos valores: True o False, y un mensaje de error, una palabra especial o None.
    # ───────────────────────────────────────────────────────────
    def validar_unicidad(self, excluir_id=None):
        # ───────────────────────────────────────────────────────────
        # Elemento:           from database.conexion import obtener_conexion
        # Comentario técnico: Trae, solo cuando se necesita, la función que abre la conexión con la base de datos.
        # Función técnica:    Evitar un "círculo" en el que dos archivos se piden cosas el uno al otro.
        # Rol arquitectónico: Unión entre el Modelo y la base de datos.
        # Diccionario:
        #   - from ... import ...: traer una pieza específica de otro archivo.
        #   - dependencia circular: problema que ocurre cuando el archivo A necesita al B y el B necesita al A.
        #   - conexión: canal abierto para hablar con la base de datos.
        #   - database.conexion: archivo conexion.py que está en la carpeta database.
        #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
        #   - obtener_conexion: función que abre la conexión con la base de datos.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - capa Modelo: parte del programa que maneja los datos y las reglas del negocio.
        # ───────────────────────────────────────────────────────────
        from database.conexion import obtener_conexion

        # ───────────────────────────────────────────────────────────
        # Elemento:           conexion = None
        # Comentario técnico: Crea la variable de conexión sin valor, es decir, todavía sin conexión.
        # Función técnica:    Asegurar que el bloque finally pueda preguntar si hay una conexión que cerrar.
        # Rol arquitectónico: Apoyo para cerrar bien los recursos.
        # Diccionario:
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - None: significa "nada", todavía no hay conexión.
        #   - try: abre una zona vigilada; si allí ocurre un error, Python salta al bloque except o finally.
        #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        # ───────────────────────────────────────────────────────────
        conexion = None
        try:
            # ───────────────────────────────────────────────────────────
            # Elemento:           conexion = obtener_conexion() y cursor
            # Comentario técnico: Abre la conexión y crea el cursor.
            # Función técnica:    Dejar listo el canal para enviar consultas SQL.
            # Rol arquitectónico: Acceso a la base de datos.
            # Diccionario:
            #   - cursor: objeto que envía las consultas a la base de datos y recibe las respuestas, como un mensajero.
            #   - SQL: lenguaje con el que se le piden cosas a una base de datos.
            #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - obtener_conexion: función que abre la conexión con la base de datos.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - consulta: pedido escrito que se envía al sistema que guarda la información, casi siempre para leer datos.
            #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - variable: nombre que guarda un dato para usarlo después.
            # ───────────────────────────────────────────────────────────
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            # ───────────────────────────────────────────────────────────
            # Elemento:           nombre_param y version_param
            # Comentario técnico: Guardan el nombre y la versión sin espacios en los extremos.
            # Función técnica:    Buscar en la base de datos sin que un espacio sobrante cambie el resultado.
            # Rol arquitectónico: Preparación de los datos para la consulta.
            # Diccionario:
            #   - parámetro: dato que se envía a una consulta SQL.
            #   - strip: borra los espacios del inicio y del final.
            #   - A if condición else B: elige A si la condición es verdadera y B si es falsa.
            #   - is not None: pregunta "¿tiene algún valor?".
            #   - nombre_param: variable con el nombre limpio que se envía a la consulta.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - nombre: dato con el nombre de la plantilla.
            #   - version_param: variable con la versión limpia que se envía a la consulta.
            #   - version: dato con el número de edición del documento, como "1.0".
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - consulta: pedido escrito que se envía al sistema que guarda la información, casi siempre para leer datos.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - variable: nombre que guarda un dato para usarlo después.
            # ───────────────────────────────────────────────────────────
            nombre_param = self.nombre.strip() if self.nombre is not None else ""
            version_param = self.version.strip() if self.version is not None else ""

            # ───────────────────────────────────────────────────────────
            # Elemento:           if excluir_id is not None / else: cursor.execute(...)
            # Comentario técnico: Escoge entre dos consultas: una que ignora la plantilla que se está editando y otra para plantillas nuevas.
            # Función técnica:    Buscar otra plantilla con el mismo nombre y versión (RN46, RN52).
            # Rol arquitectónico: Aplicación de la regla de no repetición.
            # Diccionario:
            #   - SELECT ... FROM ... WHERE: consulta SQL que pide los datos de una tabla que cumplan una condición.
            #   - <>: en SQL significa "distinto de".
            #   - ?: espacio reservado donde luego se coloca un dato de forma segura.
            #   - excluir_id: número de la plantilla que se ignora, porque al editar se compara contra las demás, no contra sí misma.
            #   - execute(consulta, datos): método del cursor que envía la orden SQL a la base de datos junto con sus datos.
            #   - AND: palabra SQL que significa "y"; deben cumplirse todas las condiciones.
            #   - (nombre_param, version_param, excluir_id): tupla con los datos; cada uno ocupa un "?" en el mismo orden.
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - is: pregunta si dos nombres señalan exactamente al mismo objeto; en este archivo se usa para preguntar si un dato es None.
            #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
            #   - None: valor que significa "nada" o "sin valor".
            #   - cursor: objeto que envía las órdenes SQL a la base de datos y recibe sus respuestas.
            #   - COLLATE NOCASE: se escribe en una comparación SQL para no distinguir mayúsculas de minúsculas en las letras sin tilde: "Contrato" y "CONTRATO" se toman como iguales.
            #   - else: significa "en caso contrario"; señala qué se hace cuando la condición del if no se cumple.
            #   - RN46: regla de negocio (norma que el sistema debe cumplir) número 46. La combinación Nombre + Versión no puede repetirse entre plantillas. No se distinguen mayúsculas de minúsculas en letras sin tilde; en letras con tilde sí se distinguen: "Educación" y "EDUCACIÓN" se consideran diferentes. Se ignoran los espacios al inicio y al final. El mismo nombre con otra versión es válido.
            #   - RN52: regla de negocio (norma que el sistema debe cumplir) número 52. Al editar se aplican las validaciones de las Actividades 9 a 17, con dos diferencias: los archivos solo se validan si se seleccionan, y la unicidad de Nombre + Versión excluye a la propia plantilla.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
            #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            # ───────────────────────────────────────────────────────────
            if excluir_id is not None:
                cursor.execute(
                    "SELECT id FROM plantillas WHERE nombre = ? COLLATE NOCASE AND version = ? COLLATE NOCASE AND id <> ?",
                    (nombre_param, version_param, excluir_id)
                )
            else:
                # ───────────────────────────────────────────────────────────
                # Elemento:           else: consulta para una plantilla nueva
                # Comentario técnico: Se usa cuando no se recibió ningún id para excluir.
                # Función técnica:    Comparar el nombre y la versión contra todas las plantillas guardadas.
                # Rol arquitectónico: Camino que aplica, al registrar, la regla de no repetición.
                # Diccionario:
                #   - else: camino que se sigue cuando la condición del if es falsa.
                #   - dos "?": esta consulta recibe solo dos datos, el nombre y la versión.
                #   - cursor: objeto que envía las órdenes SQL a la base de datos y recibe sus respuestas.
                #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
                #   - execute: método del cursor que envía una orden SQL junto con los datos que reemplazan cada "?".
                #   - SELECT: orden SQL que lee datos; después se escriben las columnas que se quieren obtener.
                #   - FROM: parte de la orden SQL que indica de qué tabla salen los datos.
                #   - WHERE: parte de la orden SQL que pone la condición que deben cumplir las filas.
                #   - COLLATE NOCASE: se escribe en una comparación SQL para no distinguir mayúsculas de minúsculas en las letras sin tilde: "Contrato" y "CONTRATO" se toman como iguales.
                #   - AND: palabra SQL que significa "y"; deben cumplirse todas las condiciones.
                #   - nombre_param: variable con el nombre limpio que se envía a la consulta.
                #   - version_param: variable con la versión limpia que se envía a la consulta.
                #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
                #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
                #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
                #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
                #   - columna: cada encabezado de un cuadro de información, como nombre o precio.
                #   - consulta: pedido escrito que se envía al sistema que guarda la información, casi siempre para leer datos.
                #   - método: acción con nombre que sabe realizar un elemento del programa.
                #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
                #   - variable: nombre que guarda un dato para usarlo después.
                # ───────────────────────────────────────────────────────────
                cursor.execute(
                    "SELECT id FROM plantillas WHERE nombre = ? COLLATE NOCASE AND version = ? COLLATE NOCASE",
                    (nombre_param, version_param)
                )

            # ───────────────────────────────────────────────────────────
            # Elemento:           fila = cursor.fetchone()
            # Comentario técnico: Pide la primera fila de la respuesta, o nada si no hubo ninguna.
            # Función técnica:    Saber si existe una plantilla con ese nombre y versión.
            # Rol arquitectónico: Lectura del resultado de la consulta.
            # Diccionario:
            #   - fila: un registro (renglón) de la tabla de la base de datos.
            #   - fetchone: método del cursor que entrega la primera fila de la respuesta, o None si no hubo ninguna.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - cursor: objeto que envía las órdenes SQL a la base de datos y recibe sus respuestas.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
            #   - consulta: pedido escrito que se envía al sistema que guarda la información, casi siempre para leer datos.
            #   - registro: datos guardados de un solo elemento.
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            # ───────────────────────────────────────────────────────────
            fila = cursor.fetchone()

            # ───────────────────────────────────────────────────────────
            # Elemento:           if fila is not None: return False, mensaje
            # Comentario técnico: Si apareció una fila, ya existe una plantilla igual.
            # Función técnica:    Rechazar la combinación repetida con un mensaje claro.
            # Rol arquitectónico: Respuesta de error de unicidad (Tipo A).
            # Diccionario:
            #   - is not None: pregunta "¿hay algo?".
            #   - duplicado: algo que ya existe y se intenta repetir.
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - fila: un registro, o renglón, devuelto por la base de datos; vale None si no se encontró.
            #   - return: termina el método y entrega una respuesta a quien lo llamó.
            #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - registro: datos guardados de un solo elemento.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - Tipo A: forma de respuesta con dos valores: True o False, y un mensaje de error, una palabra especial o None.
            # ───────────────────────────────────────────────────────────
            if fila is not None:
                return False, "Ya existe una plantilla con ese nombre y esa versión. Cambie el nombre o la versión"

            # ───────────────────────────────────────────────────────────
            # Elemento:           return True, None
            # Comentario técnico: Respuesta cuando no se encontró ninguna plantilla igual.
            # Función técnica:    Devolver True (pasó) y None (sin mensaje de error).
            # Rol arquitectónico: Respuesta de éxito (Tipo A).
            # Diccionario:
            #   - True: valor booleano "verdadero".
            #   - None: significa "nada", aquí "no hay error que mostrar".
            #   - return: termina el método y entrega una respuesta a quien lo llamó.
            #   - except: bloque que se ejecuta solo si ocurrió un error dentro del try.
            #   - sqlite3: herramienta de Python para trabajar con la base de datos SQLite.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - Error (sqlite3.Error): tipo de error general que avisa una falla de la base de datos.
            #   - as: le pone un nombre al error atrapado para poder usarlo.
            #   - error_bd: nombre que recibe el error atrapado; contiene la descripción de la falla.
            #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - Tipo A: forma de respuesta con dos valores: True o False, y un mensaje de error, una palabra especial o None.
            # ───────────────────────────────────────────────────────────
            return True, None

        except sqlite3.Error as error_bd:
            # ───────────────────────────────────────────────────────────
            # Elemento:           except sqlite3.Error
            # Comentario técnico: Atrapa cualquier falla de la base de datos SQLite.
            # Función técnica:    Mostrar el detalle del problema en la consola y devolver el código ERROR_BD.
            # Rol arquitectónico: Manejo de errores técnicos.
            # Diccionario:
            #   - except: bloque que se ejecuta solo si hubo un error dentro del try.
            #   - as error_bd: le pone el nombre error_bd al error atrapado para poder usarlo.
            #   - print: orden que escribe un texto en la consola, la ventana donde el programa muestra mensajes técnicos.
            #   - consola: ventana de texto donde el programa muestra mensajes técnicos.
            #   - f"... {error_bd}": texto con una f delante; lo escrito entre llaves se cambia por el contenido de la variable.
            #   - # dentro de las comillas: forma parte del mensaje impreso; allí no funciona como comentario.
            #   - return: termina el método y entrega una respuesta a quien lo llamó.
            #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
            #   - ERROR_BD: código que avisa una falla al trabajar con la base de datos.
            #   - finally: bloque que se ejecuta siempre al terminar el try, haya o no error.
            #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - variable: nombre que guarda un dato para usarlo después.
            # ───────────────────────────────────────────────────────────
            print(f"# Error en validar_unicidad: {error_bd}")
            return False, ERROR_BD

        finally:
            # ───────────────────────────────────────────────────────────
            # Elemento:           finally: if conexion: conexion.close()
            # Comentario técnico: Bloque que se ejecuta siempre, haya o no error.
            # Función técnica:    Cerrar la conexión si se abrió, para no dejar recursos ocupados.
            # Rol arquitectónico: Cierre seguro de recursos.
            # Diccionario:
            #   - finally: "al final, pase lo que pase".
            #   - close(): cierra la conexión con la base de datos.
            #   - recurso: algo limitado del computador, como una conexión abierta.
            #   - if conexion: una conexión abierta cuenta como verdadero; None cuenta como falso.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            # ───────────────────────────────────────────────────────────
            if conexion:
                conexion.close()

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método validar_todo
    # Comentario técnico: Ejecuta todas las revisiones anteriores en orden y junta los errores.
    # Función técnica:    Revisa datos, archivos y que no haya duplicados, antes de guardar (Tipo B).
    # Rol arquitectónico: "Director de orquesta" de las validaciones; lo llama el Controlador.
    # Diccionario:
    #   - orquestador: método que no hace el trabajo él mismo, sino que llama a otros métodos en el orden correcto.
    #   - Tipo B: respuesta en forma de tupla (booleano, diccionario de errores).
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - diccionario: colección de pares "clave: valor".
    #   - parámetros es_edicion, archivo_word y portada: datos que recibe el método. es_edicion dice si se edita (True) o se crea (False).
    #   - es_edicion=False, archivo_word=None, portada=None: valores por defecto que se usan cuando no se envía ese dato.
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - validar_todo: método que reúne todas las revisiones antes de guardar.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - DD-1: decisión de diseño (forma acordada de resolver algo) número 1: los fallos técnicos de validar_todo se informan con la clave "servidor".
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - clave: etiqueta con la que se busca un dato.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    #   - Controlador: parte del programa que recibe lo que hace el usuario y decide qué hacer.
    #   - servidor: computador donde corre el sistema y donde se guardan los archivos.
    # ───────────────────────────────────────────────────────────
    def validar_todo(self, es_edicion=False, archivo_word=None, portada=None):
        # ───────────────────────────────────────────────────────────
        # Elemento:           self.limpiar_espacios()
        # Comentario técnico: Llama al método que limpia los espacios sobrantes.
        # Función técnica:    Dejar los textos limpios antes de revisarlos.
        # Rol arquitectónico: Paso 1 de la orquestación.
        # Diccionario:
        #   - self.limpiar_espacios(): orden para que este mismo objeto ejecute su método limpiar_espacios.
        #   - llamar a un método: ordenar que se ejecute.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        # ───────────────────────────────────────────────────────────
        self.limpiar_espacios()

        # ───────────────────────────────────────────────────────────
        # Elemento:           errores = {}
        # Comentario técnico: Crea un diccionario vacío donde se juntarán todos los errores.
        # Función técnica:    Mostrar al usuario todos los problemas a la vez, no uno por uno.
        # Rol arquitectónico: Es lo que el método devolverá al final.
        # Diccionario:
        #   - diccionario: colección de pares "clave: valor".
        #   - {}: diccionario vacío.
        #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - clave: etiqueta con la que se busca un dato.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        # ───────────────────────────────────────────────────────────
        errores = {}

        # ───────────────────────────────────────────────────────────
        # Elemento:           vacios_textos y vacios_listas
        # Comentario técnico: Guardan los campos vacíos de los textos y de las listas.
        # Función técnica:    Saber qué campos faltan antes de revisar su formato.
        # Rol arquitectónico: Fase de obligatoriedad (RN32, RN33).
        # Diccionario:
        #   - desempaquetar: sacar cada valor de una tupla y guardarlo en su propia variable.
        #   - _: nombre para un valor que no se va a usar; aquí el True o False, porque basta con mirar el diccionario.
        #   - vacios_textos: diccionario con los campos de texto que quedaron vacíos.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - validar_obligatoriedad_textos: método que revisa que los campos de texto no estén vacíos.
        #   - vacios_listas: diccionario con las listas que quedaron sin selección.
        #   - validar_obligatoriedad_listas: método que revisa que se haya escogido categoría y estado.
        #   - RN32: regla de negocio (norma que el sistema debe cumplir) número 32. Nombre, Versión, Descripción y Precio son obligatorios. Un campo con solo espacios se considera vacío.
        #   - RN33: regla de negocio (norma que el sistema debe cumplir) número 33. Categoría, Estado, archivo Word y portada también son obligatorios.
        #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - variable: nombre que guarda un dato para usarlo después.
        # ───────────────────────────────────────────────────────────
        _, vacios_textos = self.validar_obligatoriedad_textos()
        _, vacios_listas = self.validar_obligatoriedad_listas()

        # ───────────────────────────────────────────────────────────
        # Elemento:           Evaluación del campo nombre
        # Comentario técnico: Si el nombre está vacío usa ese error; si no, revisa su longitud.
        # Función técnica:    Anotar a lo sumo un error para el campo nombre.
        # Rol arquitectónico: Une las reglas RN32 y RN34.
        # Diccionario:
        #   - "nombre" in vacios_textos: pregunta "¿existe la clave 'nombre' en el diccionario de errores?".
        #   - else: "en caso contrario".
        #   - not: invierte la condición ("no cumplió").
        #   - valido_nombre, mensaje_nombre = ...: el método llamado entrega dos valores y cada nombre recibe uno, en el mismo orden.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
        #   - RN32: regla de negocio (norma que el sistema debe cumplir) número 32. Nombre, Versión, Descripción y Precio son obligatorios. Un campo con solo espacios se considera vacío.
        #   - RN34: regla de negocio (norma que el sistema debe cumplir) número 34. El Nombre debe tener entre 5 y 100 caracteres, contados sin los espacios al inicio y al final.
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - clave: etiqueta con la que se busca un dato.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
        # ───────────────────────────────────────────────────────────
        if "nombre" in vacios_textos:
            errores["nombre"] = vacios_textos["nombre"]
        else:
            # ───────────────────────────────────────────────────────────
            # Elemento:           else: revisión de la longitud del nombre
            # Comentario técnico: Llama a la validación de longitud y guarda sus dos respuestas.
            # Función técnica:    Anotar el mensaje solamente cuando la longitud no es válida.
            # Rol arquitectónico: Segundo paso de la revisión del nombre (RN34).
            # Diccionario:
            #   - validar_longitud_nombre(): responde (True, None) o (False, mensaje).
            #   - valido_nombre: recibe el True o False.
            #   - mensaje_nombre: recibe el mensaje de error o None.
            #   - if not valido_nombre: se lee "si el nombre no es válido".
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
            #   - RN34: regla de negocio (norma que el sistema debe cumplir) número 34. El Nombre debe tener entre 5 y 100 caracteres, contados sin los espacios al inicio y al final.
            #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
            # ───────────────────────────────────────────────────────────
            valido_nombre, mensaje_nombre = self.validar_longitud_nombre()
            if not valido_nombre:
                errores["nombre"] = mensaje_nombre

        # ───────────────────────────────────────────────────────────
        # Elemento:           Evaluación del campo version
        # Comentario técnico: Si la versión está vacía usa ese error; si no, revisa su formato.
        # Función técnica:    Anotar a lo sumo un error para el campo version.
        # Rol arquitectónico: Une las reglas RN32 y RN36.
        # Diccionario:
        #   - "version" in vacios_textos: pregunta "¿existe la clave 'version' en el diccionario de errores?".
        #   - else: "en caso contrario".
        #   - valido_version, mensaje_version = ...: cada nombre recibe uno de los dos valores de la respuesta, en el mismo orden.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - validar_formato_version: método que revisa que la versión tenga la forma número.número.
        #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
        #   - RN32: regla de negocio (norma que el sistema debe cumplir) número 32. Nombre, Versión, Descripción y Precio son obligatorios. Un campo con solo espacios se considera vacío.
        #   - RN36: regla de negocio (norma que el sistema debe cumplir) número 36. La Versión debe tener el formato número.número: uno o dos dígitos, un punto y uno o dos dígitos. Por ejemplo 1.0, 2.1 o 10.25.
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - clave: etiqueta con la que se busca un dato.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - dígito: cada uno de los símbolos del 0 al 9.
        # ───────────────────────────────────────────────────────────
        if "version" in vacios_textos:
            errores["version"] = vacios_textos["version"]
        else:
            valido_version, mensaje_version = self.validar_formato_version()
            if not valido_version:
                errores["version"] = mensaje_version

        # ───────────────────────────────────────────────────────────
        # Elemento:           Evaluación del campo descripcion
        # Comentario técnico: Si la descripción está vacía usa ese error; si no, revisa su longitud.
        # Función técnica:    Anotar a lo sumo un error para el campo descripcion.
        # Rol arquitectónico: Une las reglas RN32 y RN35.
        # Diccionario:
        #   - "descripcion" in vacios_textos: pregunta "¿existe esa clave en el diccionario de errores?".
        #   - else: "en caso contrario".
        #   - valido_descripcion, mensaje_descripcion = ...: cada nombre recibe uno de los dos valores de la respuesta, en el mismo orden.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - validar_longitud_descripcion: método que revisa la cantidad de caracteres de la descripción.
        #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
        #   - RN32: regla de negocio (norma que el sistema debe cumplir) número 32. Nombre, Versión, Descripción y Precio son obligatorios. Un campo con solo espacios se considera vacío.
        #   - RN35: regla de negocio (norma que el sistema debe cumplir) número 35. La Descripción debe tener entre 20 y 500 caracteres, contados sin los espacios al inicio y al final.
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - clave: etiqueta con la que se busca un dato.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
        # ───────────────────────────────────────────────────────────
        if "descripcion" in vacios_textos:
            errores["descripcion"] = vacios_textos["descripcion"]
        else:
            valido_descripcion, mensaje_descripcion = self.validar_longitud_descripcion()
            if not valido_descripcion:
                errores["descripcion"] = mensaje_descripcion

        # ───────────────────────────────────────────────────────────
        # Elemento:           Evaluación del campo precio
        # Comentario técnico: Si el precio está vacío usa ese error; si no, revisa los dígitos y, solo si pasan, el rango.
        # Función técnica:    Anotar a lo sumo un error para el campo precio.
        # Rol arquitectónico: Une las reglas RN32, RN37 y RN38.
        # Diccionario:
        #   - cascada: pasos en secuencia donde cada uno solo se hace si el anterior salió bien.
        #   - rango: valores permitidos entre un mínimo y un máximo.
        #   - valido_digitos, mensaje_digitos = ...: cada nombre recibe uno de los dos valores de la respuesta, en el mismo orden.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - in: en una condición pregunta si un valor está dentro de un grupo; en un for indica de dónde se toman los elementos.
        #   - vacios_textos: diccionario con los campos de texto que quedaron vacíos.
        #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
        #   - else: significa "en caso contrario"; señala qué se hace cuando la condición del if no se cumple.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - validar_precio_digitos: método que revisa que el precio tenga solo dígitos.
        #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
        #   - RN32: regla de negocio (norma que el sistema debe cumplir) número 32. Nombre, Versión, Descripción y Precio son obligatorios. Un campo con solo espacios se considera vacío.
        #   - RN37: regla de negocio (norma que el sistema debe cumplir) número 37. El Precio debe contener solo dígitos: sin puntos, comas, espacios ni el símbolo $.
        #   - RN38: regla de negocio (norma que el sistema debe cumplir) número 38. El Precio debe ser mayor que 0 y no superar 1.000.000 de pesos colombianos.
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - dígito: cada uno de los símbolos del 0 al 9.
        # ───────────────────────────────────────────────────────────
        if "precio" in vacios_textos:
            errores["precio"] = vacios_textos["precio"]
        else:
            valido_digitos, mensaje_digitos = self.validar_precio_digitos()
            if not valido_digitos:
                errores["precio"] = mensaje_digitos
            else:
                # ───────────────────────────────────────────────────────────
                # Elemento:           else: revisión del rango del precio
                # Comentario técnico: Se ejecuta solamente cuando el precio ya contiene solo dígitos.
                # Función técnica:    Comprobar que el valor esté entre 1 y 1.000.000 (RN38).
                # Rol arquitectónico: Tercer paso de la cascada del precio: vacío, dígitos y rango.
                # Diccionario:
                #   - else: aquí significa "los dígitos sí son correctos".
                #   - if not valido_rango: si el valor está fuera del rango, se anota el mensaje.
                #   - mensaje_rango: variable con el mensaje de error del rango, o None.
                #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
                #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
                #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
                #   - validar_precio_rango: método que revisa que el precio esté entre 1 y 1.000.000.
                #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
                #   - RN38: regla de negocio (norma que el sistema debe cumplir) número 38. El Precio debe ser mayor que 0 y no superar 1.000.000 de pesos colombianos.
                #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
                #   - método: acción con nombre que sabe realizar un elemento del programa.
                #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
                #   - variable: nombre que guarda un dato para usarlo después.
                #   - dígito: cada uno de los símbolos del 0 al 9.
                # ───────────────────────────────────────────────────────────
                valido_rango, mensaje_rango = self.validar_precio_rango()
                if not valido_rango:
                    errores["precio"] = mensaje_rango

        # ───────────────────────────────────────────────────────────
        # Elemento:           Evaluación del campo categoria
        # Comentario técnico: Si no se escogió categoría usa ese error; si no, revisa que esté en la lista permitida.
        # Función técnica:    Anotar a lo sumo un error para el campo categoria.
        # Rol arquitectónico: Une las reglas RN33 y RN39.
        # Diccionario:
        #   - lista permitida: CATEGORIAS_VALIDAS, las seis categorías autorizadas.
        #   - valido_categoria, mensaje_categoria = ...: cada nombre recibe uno de los dos valores de la respuesta.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - in: en una condición pregunta si un valor está dentro de un grupo; en un for indica de dónde se toman los elementos.
        #   - vacios_listas: diccionario con las listas que quedaron sin selección.
        #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
        #   - else: significa "en caso contrario"; señala qué se hace cuando la condición del if no se cumple.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - validar_categoria: método que revisa que la categoría sea una de las permitidas.
        #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
        #   - RN33: regla de negocio (norma que el sistema debe cumplir) número 33. Categoría, Estado, archivo Word y portada también son obligatorios.
        #   - RN39: regla de negocio (norma que el sistema debe cumplir) número 39. La Categoría debe ser exactamente una de estas: Salud, Educación, Laboral, Pensión, Derecho de petición o Habeas data.
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        # ───────────────────────────────────────────────────────────
        if "categoria" in vacios_listas:
            errores["categoria"] = vacios_listas["categoria"]
        else:
            valido_categoria, mensaje_categoria = self.validar_categoria()
            if not valido_categoria:
                errores["categoria"] = mensaje_categoria

        # ───────────────────────────────────────────────────────────
        # Elemento:           Evaluación del campo estado
        # Comentario técnico: Si no se escogió estado usa ese error; si no, revisa que sea ACTIVO o INACTIVO.
        # Función técnica:    Anotar a lo sumo un error para el campo estado.
        # Rol arquitectónico: Une las reglas RN33 y RN40.
        # Diccionario:
        #   - ESTADOS_VALIDOS: tupla con "ACTIVO" e "INACTIVO".
        #   - valido_estado, mensaje_estado = ...: cada nombre recibe uno de los dos valores de la respuesta.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - in: en una condición pregunta si un valor está dentro de un grupo; en un for indica de dónde se toman los elementos.
        #   - vacios_listas: diccionario con las listas que quedaron sin selección.
        #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
        #   - else: significa "en caso contrario"; señala qué se hace cuando la condición del if no se cumple.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - validar_estado: método que revisa que el estado sea ACTIVO o INACTIVO.
        #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
        #   - RN33: regla de negocio (norma que el sistema debe cumplir) número 33. Categoría, Estado, archivo Word y portada también son obligatorios.
        #   - RN40: regla de negocio (norma que el sistema debe cumplir) número 40. El Estado debe ser exactamente ACTIVO o INACTIVO. El Sistema nunca asigna un estado por su cuenta.
        #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        # ───────────────────────────────────────────────────────────
        if "estado" in vacios_listas:
            errores["estado"] = vacios_listas["estado"]
        else:
            valido_estado, mensaje_estado = self.validar_estado()
            if not valido_estado:
                errores["estado"] = mensaje_estado

        # ───────────────────────────────────────────────────────────
        # Elemento:           Evaluación de archivos al crear una plantilla (if not es_edicion)
        # Comentario técnico: Cuando se crea una plantilla, el archivo Word y la portada son obligatorios.
        # Función técnica:    Anotar error si falta un archivo o si no cumple tipo y peso.
        # Rol arquitectónico: Une las reglas RN33 y RN41 a RN44 al crear.
        # Diccionario:
        #   - es_edicion: bandera (True o False) que dice si se está editando una plantilla existente.
        #   - bandera: variable que solo vale True o False y sirve para tomar decisiones.
        #   - nombre_w, tamano_w = archivo_word: separa la tupla (nombre, peso) en dos variables.
        #   - tupla (nombre, peso): par de datos del archivo, por ejemplo ("contrato.docx", 20480).
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
        #   - RN33: regla de negocio (norma que el sistema debe cumplir) número 33. Categoría, Estado, archivo Word y portada también son obligatorios.
        #   - RN41: regla de negocio (norma que el sistema debe cumplir) número 41. El archivo debe tener extensión .docx. No se acepta .doc ni otros formatos.
        #   - RN42: regla de negocio (norma que el sistema debe cumplir) número 42. El archivo Word no puede superar 5 MB.
        #   - RN43: regla de negocio (norma que el sistema debe cumplir) número 43. La portada debe tener extensión .jpg, .jpeg o .png.
        #   - RN44: regla de negocio (norma que el sistema debe cumplir) número 44. La portada no puede superar 2 MB.
        #   - variable: nombre que guarda un dato para usarlo después.
        # ───────────────────────────────────────────────────────────
        if not es_edicion:
            # ───────────────────────────────────────────────────────────
            # Elemento:           Archivo Word al crear: if archivo_word is None / else
            # Comentario técnico: Primero pregunta si llegó el archivo; si llegó, revisa su tipo y su peso.
            # Función técnica:    Anotar un solo error bajo la clave "archivo_word".
            # Rol arquitectónico: Camino del archivo Word en el registro (RN33, RN41, RN42).
            # Diccionario:
            #   - is None: pregunta "¿no llegó nada?".
            #   - if dentro de if: la pregunta de adentro solo se hace cuando se cumple el camino de afuera.
            #   - nombre_w, tamano_w: nombre y peso del archivo Word.
            #   - valido_w, mensaje_w: las dos respuestas de la validación.
            #   - archivo_word: dato del documento Word: en el objeto, su nombre guardado; en validar_todo, el par (nombre, peso).
            #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - else: significa "en caso contrario"; señala qué se hace cuando la condición del if no se cumple.
            #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - validar_archivo_word: método que revisa nombre y peso del documento Word.
            #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
            #   - RN33: regla de negocio (norma que el sistema debe cumplir) número 33. Categoría, Estado, archivo Word y portada también son obligatorios.
            #   - RN41: regla de negocio (norma que el sistema debe cumplir) número 41. El archivo debe tener extensión .docx. No se acepta .doc ni otros formatos.
            #   - RN42: regla de negocio (norma que el sistema debe cumplir) número 42. El archivo Word no puede superar 5 MB.
            #   - registro: datos guardados de un solo elemento.
            #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
            #   - clave: etiqueta con la que se busca un dato.
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            # ───────────────────────────────────────────────────────────
            if archivo_word is None:
                errores["archivo_word"] = "Adjunte el archivo Word"
            else:
                nombre_w, tamano_w = archivo_word
                valido_w, mensaje_w = self.validar_archivo_word(nombre_w, tamano_w)
                if not valido_w:
                    errores["archivo_word"] = mensaje_w

            # ───────────────────────────────────────────────────────────
            # Elemento:           Portada al crear: if portada is None / else
            # Comentario técnico: Repite para la imagen los mismos pasos usados con el archivo Word.
            # Función técnica:    Anotar un solo error bajo la clave "portada".
            # Rol arquitectónico: Camino de la portada en el registro (RN33, RN43, RN44).
            # Diccionario:
            #   - nombre_p, tamano_p: nombre y peso de la imagen.
            #   - valido_p, mensaje_p: las dos respuestas de la validación.
            #   - misma sangría: este if es independiente del anterior; se revisa aunque el archivo Word haya fallado.
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - portada: dato de la imagen de portada: en el objeto, su nombre guardado; en validar_todo, el par (nombre, peso).
            #   - is: pregunta si dos nombres señalan exactamente al mismo objeto; en este archivo se usa para preguntar si un dato es None.
            #   - None: valor que significa "nada" o "sin valor".
            #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - else: significa "en caso contrario"; señala qué se hace cuando la condición del if no se cumple.
            #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - validar_portada: método que revisa nombre y peso de la imagen.
            #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
            #   - RN33: regla de negocio (norma que el sistema debe cumplir) número 33. Categoría, Estado, archivo Word y portada también son obligatorios.
            #   - RN43: regla de negocio (norma que el sistema debe cumplir) número 43. La portada debe tener extensión .jpg, .jpeg o .png.
            #   - RN44: regla de negocio (norma que el sistema debe cumplir) número 44. La portada no puede superar 2 MB.
            #   - registro: datos guardados de un solo elemento.
            #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
            #   - clave: etiqueta con la que se busca un dato.
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            # ───────────────────────────────────────────────────────────
            if portada is None:
                errores["portada"] = "Adjunte la imagen de portada"
            else:
                nombre_p, tamano_p = portada
                valido_p, mensaje_p = self.validar_portada(nombre_p, tamano_p)
                if not valido_p:
                    errores["portada"] = mensaje_p
        else:
            # ───────────────────────────────────────────────────────────
            # Elemento:           Evaluación de archivos al editar (else)
            # Comentario técnico: Cuando se edita, solo se revisan los archivos que el usuario volvió a subir.
            # Función técnica:    Permitir editar sin tener que subir de nuevo los archivos que ya estaban guardados.
            # Rol arquitectónico: Regla de edición de archivos.
            # Diccionario:
            #   - else: "en caso contrario" (aquí: cuando sí se está editando).
            #   - is not None: pregunta "¿llegó algo?".
            #   - nombre_w, tamano_w = archivo_word: reparte los dos datos de la tupla en dos nombres.
            #   - sin else interno: si no llegó un archivo nuevo, no se anota error y se conserva el anterior.
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - valido_w: True si el archivo Word pasó la revisión; False si no.
            #   - mensaje_w: mensaje de error del archivo Word, o None.
            #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - validar_archivo_word: método que revisa nombre y peso del documento Word.
            #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
            #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
            #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            # ───────────────────────────────────────────────────────────
            if archivo_word is not None:
                nombre_w, tamano_w = archivo_word
                valido_w, mensaje_w = self.validar_archivo_word(nombre_w, tamano_w)
                if not valido_w:
                    errores["archivo_word"] = mensaje_w

            # ───────────────────────────────────────────────────────────
            # Elemento:           Portada al editar: if portada is not None
            # Comentario técnico: Revisa la imagen solamente si el usuario subió una nueva.
            # Función técnica:    Anotar error si la imagen nueva no cumple el tipo o el peso.
            # Rol arquitectónico: Camino de la portada en la edición (RN43, RN44).
            # Diccionario:
            #   - is not None: pregunta "¿llegó algo?".
            #   - nombre_p, tamano_p = portada: reparte el nombre y el peso en dos nombres.
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - valido_p: True si la portada pasó la revisión; False si no.
            #   - mensaje_p: mensaje de error de la portada, o None.
            #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - validar_portada: método que revisa nombre y peso de la imagen.
            #   - errores: diccionario donde se anota un mensaje por cada campo con problema.
            #   - RN43: regla de negocio (norma que el sistema debe cumplir) número 43. La portada debe tener extensión .jpg, .jpeg o .png.
            #   - RN44: regla de negocio (norma que el sistema debe cumplir) número 44. La portada no puede superar 2 MB.
            #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            # ───────────────────────────────────────────────────────────
            if portada is not None:
                nombre_p, tamano_p = portada
                valido_p, mensaje_p = self.validar_portada(nombre_p, tamano_p)
                if not valido_p:
                    errores["portada"] = mensaje_p

        # ───────────────────────────────────────────────────────────
        # Elemento:           if errores: return False, errores
        # Comentario técnico: Si ya hay errores, responde de inmediato sin consultar la base de datos.
        # Función técnica:    Ahorrar trabajo: no tiene sentido buscar duplicados si los datos ya están mal.
        # Rol arquitectónico: Respuesta de error del método (Tipo B).
        # Diccionario:
        #   - if errores: un diccionario con contenido cuenta como "verdadero".
        #   - return: termina el método y entrega una respuesta.
        #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - Tipo B: forma de respuesta con dos valores: True o False, y los mensajes de error de cada campo.
        # ───────────────────────────────────────────────────────────
        if errores:
            return False, errores

        # ───────────────────────────────────────────────────────────
        # Elemento:           id_excluir y validar_unicidad
        # Comentario técnico: Al editar, se ignora la propia plantilla en la búsqueda de duplicados; al crear, no se ignora ninguna.
        # Función técnica:    Comprobar que el par (nombre, versión) no esté repetido en la base de datos.
        # Rol arquitectónico: Aplica las reglas RN46 y RN52.
        # Diccionario:
        #   - A if condición else B: elige A si la condición es verdadera y B si es falsa.
        #   - par (nombre, versión): la combinación de los dos datos, que no puede repetirse.
        #   - id_excluir: número de la plantilla que no se compara al buscar duplicados; None al crear.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - id: número único que identifica a la plantilla.
        #   - es_edicion: True cuando se edita una plantilla; False cuando se crea.
        #   - None: valor que significa "nada" o "sin valor".
        #   - unicidad_correcta: True si no hay otra plantilla igual; False si la hay o si falló la consulta.
        #   - mensaje_unicidad: mensaje de duplicado, código ERROR_BD o None.
        #   - validar_unicidad: método que busca otra plantilla con el mismo nombre y versión.
        #   - RN46: regla de negocio (norma que el sistema debe cumplir) número 46. La combinación Nombre + Versión no puede repetirse entre plantillas. No se distinguen mayúsculas de minúsculas en letras sin tilde; en letras con tilde sí se distinguen: "Educación" y "EDUCACIÓN" se consideran diferentes. Se ignoran los espacios al inicio y al final. El mismo nombre con otra versión es válido.
        #   - RN52: regla de negocio (norma que el sistema debe cumplir) número 52. Al editar se aplican las validaciones de las Actividades 9 a 17, con dos diferencias: los archivos solo se validan si se seleccionan, y la unicidad de Nombre + Versión excluye a la propia plantilla.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - consulta: pedido escrito que se envía al sistema que guarda la información, casi siempre para leer datos.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        # ───────────────────────────────────────────────────────────
        id_excluir = self.id if es_edicion else None
        unicidad_correcta, mensaje_unicidad = self.validar_unicidad(id_excluir)

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not unicidad_correcta (ERROR_BD o duplicado)
        # Comentario técnico: Si falló la revisión de duplicados, distingue si fue un problema técnico o una plantilla repetida.
        # Función técnica:    Informar el fallo técnico con la clave "servidor" (DD-1) o el duplicado con la clave "version".
        # Rol arquitectónico: Traduce el resultado de la unicidad a la respuesta Tipo B.
        # Diccionario:
        #   - {"servidor": ERROR_BD}: diccionario con una sola pareja clave-valor.
        #   - segundo return: solo se alcanza si el problema no fue ERROR_BD, porque el primer return ya habría terminado el método.
        #   - ==: pregunta "¿es igual a?".
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
        #   - unicidad_correcta: True si no hay otra plantilla igual; False si la hay o si falló la consulta.
        #   - mensaje_unicidad: mensaje de duplicado, código ERROR_BD o None.
        #   - ERROR_BD: código que avisa una falla al trabajar con la base de datos.
        #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
        #   - DD-1: decisión de diseño (forma acordada de resolver algo) número 1: los fallos técnicos de validar_todo se informan con la clave "servidor".
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - consulta: pedido escrito que se envía al sistema que guarda la información, casi siempre para leer datos.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - clave: etiqueta con la que se busca un dato.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - Tipo B: forma de respuesta con dos valores: True o False, y los mensajes de error de cada campo.
        # ───────────────────────────────────────────────────────────
        if not unicidad_correcta:
            if mensaje_unicidad == ERROR_BD:
                return False, {"servidor": ERROR_BD}
            return False, {"version": mensaje_unicidad}

        # ───────────────────────────────────────────────────────────
        # Elemento:           return True, {}
        # Comentario técnico: Respuesta final cuando todo salió bien.
        # Función técnica:    Informar que la plantilla puede guardarse.
        # Rol arquitectónico: Respuesta de éxito del método (Tipo B).
        # Diccionario:
        #   - True: valor booleano "verdadero".
        #   - {}: diccionario vacío, sin errores.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - Tipo B: forma de respuesta con dos valores: True o False, y los mensajes de error de cada campo.
        # ───────────────────────────────────────────────────────────
        return True, {}

    # ── GRUPO E: OPERACIONES DE BASE DE DATOS ──────────────────

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método registrar
    # Comentario técnico: Guarda una plantilla nueva en la base de datos.
    # Función técnica:    Inserta una fila en la tabla plantillas y guarda el número que la base de datos le asigna (RN48, RN61-RN63).
    # Rol arquitectónico: Operación de creación del Modelo (resultado Tipo C).
    # Diccionario:
    #   - Tipo C: respuesta en forma de tupla (booleano, código de control o None).
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - transacción: grupo de cambios en la base de datos que se confirman todos juntos o no se confirma ninguno.
    #   - atomicidad: propiedad de una transacción: se hace completa o no se hace nada.
    #   - commit: confirma los cambios de la transacción y los vuelve permanentes.
    #   - rollback: cancela los cambios de la transacción, como si nunca hubieran pasado.
    #   - lastrowid: número que la base de datos asignó a la última fila insertada.
    #   - IntegrityError: error que aparece cuando se rompe una regla de la tabla, como repetir un dato único.
    #   - parámetro "?": espacio reservado donde se coloca un dato de forma segura.
    #   - try / except / finally: try contiene instrucciones que pueden fallar; except se ejecuta si ocurre el error indicado, y así el programa no se detiene; finally se ejecuta siempre al terminar, haya o no error.
    #   - f-string: texto con una f delante que permite meter variables entre llaves.
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - registrar: método que guarda una plantilla nueva.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - RN48: regla de negocio (norma que el sistema debe cumplir) número 48. Cada plantilla se registra con: Nombre, Versión, Descripción, Categoría, Precio, el Estado elegido por el Administrador, la referencia al archivo Word, la referencia a la portada, y la fecha y hora de registro asignadas por el Sistema. Los textos se guardan sin espacios al inicio ni al final.
    #   - RN61: regla de negocio (norma que el sistema debe cumplir) número 61. Toda acción que modifique el catálogo (registrar, editar, cambiar estado) debe guardarse completa o no guardarse.
    #   - RN62: regla de negocio (norma que el sistema debe cumplir) número 62. Los cambios del Administrador deben quedar guardados en el instante en que ocurren y verse en el siguiente listado, aunque cierre sesión o se reinicie la aplicación.
    #   - RN63: regla de negocio (norma que el sistema debe cumplir) número 63. Cada plantilla debe tener siempre sus dos archivos asociados: no puede existir un registro sin archivos ni archivos sin registro.
    #   - DD-2: decisión de diseño (forma acordada de resolver algo) número 2: no guardar si faltan los nombres de los archivos.
    #   - DD-3: decisión de diseño (forma acordada de resolver algo) número 3: distinguir el error por dato repetido de otros errores de integridad.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - capa Modelo: parte del programa que maneja los datos y las reglas del negocio.
    #   - integridad: cumplimiento de las reglas que protegen la información, como no repetir un dato único.
    #   - código de control: palabra fija que representa una situación, como ERROR_BD.
    # ───────────────────────────────────────────────────────────
    def registrar(self):
        # ───────────────────────────────────────────────────────────
        # Elemento:           from database.conexion import obtener_conexion
        # Comentario técnico: Trae, solo cuando se necesita, la función que abre la conexión con la base de datos.
        # Función técnica:    Evitar un "círculo" en el que dos archivos se piden cosas el uno al otro.
        # Rol arquitectónico: Unión entre el Modelo y la base de datos.
        # Diccionario:
        #   - importación local: traer una herramienta dentro de un método.
        #   - conexión: canal abierto para hablar con la base de datos.
        #   - from: indica de qué archivo se va a traer una pieza.
        #   - database.conexion: archivo conexion.py que está en la carpeta database.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
        #   - import: trae al programa una pieza ya escrita para poder usarla.
        #   - obtener_conexion: función que abre la conexión con la base de datos.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - capa Modelo: parte del programa que maneja los datos y las reglas del negocio.
        # ───────────────────────────────────────────────────────────
        from database.conexion import obtener_conexion

        # ───────────────────────────────────────────────────────────
        # Elemento:           Paso 1: revisar que existan los nombres de los archivos (DD-2)
        # Comentario técnico: Pregunta si falta el nombre del archivo Word o el de la portada.
        # Función técnica:    Si falta alguno, no se guarda nada en la base de datos.
        # Rol arquitectónico: Protección antes de insertar.
        # Diccionario:
        #   - not x: significa "x está vacío o no existe".
        #   - or: palabra que significa "o". Basta con que una condición sea verdadera.
        #   - not self.archivo_word: verdadero cuando el dato es None o un texto vacío.
        #   - not str(self.archivo_word).strip(): verdadero cuando el texto solo tiene espacios.
        #   - not self.portada y not str(self.portada).strip(): las mismas dos preguntas para la portada.
        #   - orden: Python revisa de izquierda a derecha y se detiene en la primera parte verdadera.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
        #   - ERROR_BD: código que avisa una falla al trabajar con la base de datos.
        #   - DD-2: decisión de diseño (forma acordada de resolver algo) número 2: no guardar si faltan los nombres de los archivos.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        # ───────────────────────────────────────────────────────────
        if not self.archivo_word or not str(self.archivo_word).strip() or not self.portada or not str(self.portada).strip():
            return False, ERROR_BD

        # ───────────────────────────────────────────────────────────
        # Elemento:           Paso 2: convertir el precio a número (DD-4)
        # Comentario técnico: Intenta pasar el precio de texto a número entero.
        # Función técnica:    Guardar el precio como número en la base de datos.
        # Rol arquitectónico: Cambio de tipo de dato justo antes de guardar.
        # Diccionario:
        #   - int(): convierte un texto como "500" en el número entero 500.
        #   - try / except: try contiene instrucciones que pueden fallar; except se ejecuta si ocurre el error indicado, y así el programa no se detiene.
        #   - ValueError y TypeError: errores que aparecen cuando el dato no se puede convertir.
        #   - except (ValueError, TypeError): atrapa cualquiera de los dos errores y el método termina con ERROR_BD.
        #   - precio_entero: variable con el precio convertido en número sin decimales.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - precio: dato con el valor de la plantilla en pesos.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
        #   - ERROR_BD: código que avisa una falla al trabajar con la base de datos.
        #   - DD-4: decisión de diseño (forma acordada de resolver algo) número 4: convertir el precio a número justo antes de guardarlo.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - variable: nombre que guarda un dato para usarlo después.
        # ───────────────────────────────────────────────────────────
        try:
            precio_entero = int(self.precio)
        except (ValueError, TypeError):
            return False, ERROR_BD

        # ───────────────────────────────────────────────────────────
        # Elemento:           conexion = None
        # Comentario técnico: Crea la variable de conexión sin valor, es decir, todavía sin conexión.
        # Función técnica:    Permitir que except y finally pregunten si hay una conexión abierta.
        # Rol arquitectónico: Apoyo para cerrar bien los recursos.
        # Diccionario:
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - None: significa "nada".
        #   - try: abre una zona vigilada; si allí ocurre un error, Python salta al bloque except o finally.
        #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        # ───────────────────────────────────────────────────────────
        conexion = None
        try:
            # ───────────────────────────────────────────────────────────
            # Elemento:           conexion y cursor
            # Comentario técnico: Abre la conexión con la base de datos y crea el cursor.
            # Función técnica:    Dejar listo el canal para enviar la orden de insertar.
            # Rol arquitectónico: Acceso a la base de datos.
            # Diccionario:
            #   - cursor: objeto que envía las órdenes SQL y recibe las respuestas, como un mensajero.
            #   - SQL: lenguaje con el que se le piden cosas a una base de datos.
            #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - obtener_conexion: función que abre la conexión con la base de datos.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - variable: nombre que guarda un dato para usarlo después.
            # ───────────────────────────────────────────────────────────
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            # ───────────────────────────────────────────────────────────
            # Elemento:           Paso 3: cursor.execute(INSERT ...)
            # Comentario técnico: Envía la orden de agregar una fila nueva con 9 datos.
            # Función técnica:    Crear el registro. El id y la fecha no se envían porque la base de datos los pone sola.
            # Rol arquitectónico: Escritura principal de la operación (RN48).
            # Diccionario:
            #   - INSERT INTO ... VALUES: orden SQL que agrega una fila nueva a una tabla.
            #   - ?: espacio reservado donde se coloca un dato de forma segura.
            #   - tupla de valores: los 9 datos, en el mismo orden de las columnas.
            #   - comillas triples ("""): permiten escribir un texto, aquí la orden SQL, en varias líneas.
            #   - execute(consulta, datos): método del cursor que envía la orden SQL junto con los datos que reemplazan cada "?".
            #   - cursor: objeto que envía las órdenes SQL a la base de datos y recibe sus respuestas.
            #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
            #   - nombre: dato con el nombre de la plantilla.
            #   - version: dato con el número de edición del documento, como "1.0".
            #   - descripcion: dato con la explicación de para qué sirve la plantilla.
            #   - categoria: dato con el tema de la plantilla, como "Salud".
            #   - precio_entero: variable con el precio convertido en número sin decimales.
            #   - estado: dato que indica si la plantilla está ACTIVO o INACTIVO.
            #   - archivo_word: dato del documento Word: en el objeto, su nombre guardado; en validar_todo, el par (nombre, peso).
            #   - portada: dato de la imagen de portada: en el objeto, su nombre guardado; en validar_todo, el par (nombre, peso).
            #   - registrado_por: número del Administrador que creó la plantilla.
            #   - RN48: regla de negocio (norma que el sistema debe cumplir) número 48. Cada plantilla se registra con: Nombre, Versión, Descripción, Categoría, Precio, el Estado elegido por el Administrador, la referencia al archivo Word, la referencia a la portada, y la fecha y hora de registro asignadas por el Sistema. Los textos se guardan sin espacios al inicio ni al final.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
            #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
            #   - columna: cada encabezado de un cuadro de información, como nombre o precio.
            #   - registro: datos guardados de un solo elemento.
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - variable: nombre que guarda un dato para usarlo después.
            # ───────────────────────────────────────────────────────────
            cursor.execute(
                """INSERT INTO plantillas (nombre, version, descripcion, categoria, precio, estado, archivo_word, portada, registrado_por)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    self.nombre,
                    self.version,
                    self.descripcion,
                    self.categoria,
                    precio_entero,
                    self.estado,
                    self.archivo_word,
                    self.portada,
                    self.registrado_por,
                )
            )

            # ───────────────────────────────────────────────────────────
            # Elemento:           Paso 4: conexion.commit()
            # Comentario técnico: Confirma la transacción.
            # Función técnica:    Volver permanentes los cambios en la base de datos.
            # Rol arquitectónico: Cierre exitoso de la transacción (RN61-RN63).
            # Diccionario:
            #   - commit: confirma los cambios de una transacción. Sin esta orden, los cambios no se guardan de verdad.
            #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - RN61: regla de negocio (norma que el sistema debe cumplir) número 61. Toda acción que modifique el catálogo (registrar, editar, cambiar estado) debe guardarse completa o no guardarse.
            #   - RN62: regla de negocio (norma que el sistema debe cumplir) número 62. Los cambios del Administrador deben quedar guardados en el instante en que ocurren y verse en el siguiente listado, aunque cierre sesión o se reinicie la aplicación.
            #   - RN63: regla de negocio (norma que el sistema debe cumplir) número 63. Cada plantilla debe tener siempre sus dos archivos asociados: no puede existir un registro sin archivos ni archivos sin registro.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - variable: nombre que guarda un dato para usarlo después.
            #   - transacción: grupo de cambios en la información guardada que se confirman todos juntos o ninguno.
            # ───────────────────────────────────────────────────────────
            conexion.commit()

            # ───────────────────────────────────────────────────────────
            # Elemento:           Paso 5: self.id = cursor.lastrowid
            # Comentario técnico: Lee el número que la base de datos le dio a la fila nueva.
            # Función técnica:    Guardar ese número en la plantilla para que el Controlador pueda usarlo.
            # Rol arquitectónico: Mantiene el objeto igual que la base de datos.
            # Diccionario:
            #   - lastrowid: número de la última fila que se insertó.
            #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - id: número único que identifica a la plantilla.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - cursor: objeto que envía las órdenes SQL a la base de datos y recibe sus respuestas.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - Controlador: parte del programa que recibe lo que hace el usuario y decide qué hacer.
            # ───────────────────────────────────────────────────────────
            self.id = cursor.lastrowid

            # ───────────────────────────────────────────────────────────
            # Elemento:           Paso 6: return True, None
            # Comentario técnico: Respuesta cuando todo salió bien.
            # Función técnica:    Informar que la plantilla quedó registrada.
            # Rol arquitectónico: Respuesta de éxito (Tipo C).
            # Diccionario:
            #   - True: valor booleano "verdadero".
            #   - None: significa "nada", aquí "no hay código de error".
            #   - return: termina el método y entrega una respuesta a quien lo llamó.
            #   - except: bloque que se ejecuta solo si ocurrió un error dentro del try.
            #   - sqlite3: herramienta de Python para trabajar con la base de datos SQLite.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - IntegrityError: error que aparece cuando se rompe una regla de la tabla, como repetir un dato único.
            #   - as: le pone un nombre al error atrapado para poder usarlo.
            #   - error_bd: nombre que recibe el error atrapado; contiene la descripción de la falla.
            #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - Tipo C: forma de respuesta con dos valores: True o False, y un resultado: None, una palabra especial o, en listar, las plantillas encontradas.
            # ───────────────────────────────────────────────────────────
            return True, None

        except sqlite3.IntegrityError as error_bd:
            # ───────────────────────────────────────────────────────────
            # Elemento:           except sqlite3.IntegrityError (DD-3)
            # Comentario técnico: Atrapa el error que ocurre cuando se rompe una regla de la tabla.
            # Función técnica:    Mostrar el error, cancelar los cambios y devolver DUPLICADA si fue un dato repetido, o ERROR_BD si fue otra cosa.
            # Rol arquitectónico: Traduce errores de la base de datos al código que entiende el Controlador.
            # Diccionario:
            #   - IntegrityError: error por romper una regla de integridad de la tabla.
            #   - rollback: cancela los cambios pendientes de la transacción.
            #   - startswith: pregunta si un texto empieza con ciertas palabras.
            #   - "UNIQUE constraint failed": frase con la que SQLite avisa que se repitió un dato que debía ser único.
            #   - as error_bd: le pone el nombre error_bd al error atrapado.
            #   - f"... {error_bd}": texto con una f delante; lo escrito entre llaves se cambia por el contenido de la variable.
            #   - # dentro de las comillas: forma parte del mensaje impreso; allí no funciona como comentario.
            #   - str(error_bd): convierte el error en texto para poder revisar cómo empieza.
            #   - dos return: si el if se cumple se responde DUPLICADA; si no, se sigue hasta ERROR_BD.
            #   - print: orden que escribe un texto en la consola, la ventana donde el programa muestra mensajes técnicos.
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
            #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
            #   - DUPLICADA: código que avisa que ya existe una plantilla con ese nombre y versión.
            #   - ERROR_BD: código que avisa una falla al trabajar con la base de datos.
            #   - except: bloque que se ejecuta solo si ocurrió un error dentro del try.
            #   - sqlite3: herramienta de Python para trabajar con la base de datos SQLite.
            #   - Error (sqlite3.Error): tipo de error general que avisa una falla de la base de datos.
            #   - DD-3: decisión de diseño (forma acordada de resolver algo) número 3: distinguir el error por dato repetido de otros errores de integridad.
            #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - variable: nombre que guarda un dato para usarlo después.
            #   - Controlador: parte del programa que recibe lo que hace el usuario y decide qué hacer.
            #   - transacción: grupo de cambios en la información guardada que se confirman todos juntos o ninguno.
            #   - consola: ventana de texto donde el programa muestra mensajes técnicos.
            #   - integridad: cumplimiento de las reglas que protegen la información, como no repetir un dato único.
            # ───────────────────────────────────────────────────────────
            print(f"# Error de integridad al registrar plantilla: {error_bd}")
            if conexion:
                conexion.rollback()

            if str(error_bd).startswith("UNIQUE constraint failed"):
                return False, DUPLICADA
            return False, ERROR_BD

        except sqlite3.Error as error_bd:
            # ───────────────────────────────────────────────────────────
            # Elemento:           except sqlite3.Error
            # Comentario técnico: Atrapa cualquier otro error de la base de datos.
            # Función técnica:    Mostrar el error, cancelar los cambios y devolver ERROR_BD.
            # Rol arquitectónico: Manejo general de errores técnicos.
            # Diccionario:
            #   - sqlite3.Error: tipo de error general de SQLite.
            #   - rollback: cancela los cambios pendientes de la transacción.
            #   - f"... {error_bd}": texto con una f delante; lo escrito entre llaves se cambia por el contenido de la variable.
            #   - # dentro de las comillas: forma parte del mensaje impreso; allí no funciona como comentario.
            #   - print: orden que escribe un texto en la consola, la ventana donde el programa muestra mensajes técnicos.
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
            #   - return: termina el método y entrega una respuesta a quien lo llamó.
            #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
            #   - ERROR_BD: código que avisa una falla al trabajar con la base de datos.
            #   - finally: bloque que se ejecuta siempre al terminar el try, haya o no error.
            #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - variable: nombre que guarda un dato para usarlo después.
            #   - transacción: grupo de cambios en la información guardada que se confirman todos juntos o ninguno.
            #   - consola: ventana de texto donde el programa muestra mensajes técnicos.
            # ───────────────────────────────────────────────────────────
            print(f"# Error de base de datos al registrar plantilla: {error_bd}")
            if conexion:
                conexion.rollback()
            return False, ERROR_BD

        finally:
            # ───────────────────────────────────────────────────────────
            # Elemento:           finally: conexion.close()
            # Comentario técnico: Bloque que se ejecuta siempre, haya o no error.
            # Función técnica:    Cerrar la conexión si se abrió.
            # Rol arquitectónico: Cierre seguro de recursos.
            # Diccionario:
            #   - finally: "al final, pase lo que pase".
            #   - close(): cierra la conexión con la base de datos.
            #   - if conexion: una conexión abierta cuenta como verdadero; None cuenta como falso.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            # ───────────────────────────────────────────────────────────
            if conexion:
                conexion.close()

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método cargar_por_id
    # Comentario técnico: Busca una plantilla por su número y copia sus datos dentro del objeto.
    # Función técnica:    Lee las 11 columnas de la tabla plantillas y las pasa a los atributos del objeto (RN50).
    # Rol arquitectónico: Operación de lectura del Modelo (resultado Tipo C).
    # Diccionario:
    #   - Tipo C: respuesta en forma de tupla (booleano, código de control o None).
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - columna: cada dato de una tabla. Una tabla es como una hoja de Excel: las columnas son los encabezados.
    #   - consulta de solo lectura: orden que mira datos sin cambiarlos; por eso no necesita commit ni rollback.
    #   - NO_EXISTE: código que significa "no se encontró ese registro".
    #   - cursor: objeto que envía las órdenes SQL y recibe las respuestas, como un mensajero.
    #   - fetchone: método del cursor que entrega la primera fila de la respuesta, o None si no hubo ninguna.
    #   - try / except / finally: try contiene instrucciones que pueden fallar; except se ejecuta si ocurre el error indicado, y así el programa no se detiene; finally se ejecuta siempre al terminar, haya o no error.
    #   - f-string: texto con una f delante que permite meter variables entre llaves.
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - cargar_por_id: método que busca una plantilla por su número.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - id_plantilla: dato recibido con el número de la plantilla que se busca.
    #   - RN50: regla de negocio (norma que el sistema debe cumplir) número 50. Cada fila del listado debe tener el botón "Editar", que abre el formulario emergente con el título "Editar plantilla" y los datos actuales de esa plantilla.
    #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
    #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    #   - registro: datos guardados de un solo elemento.
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    #   - atributo: dato propio de un elemento del programa, como su precio.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - capa Modelo: parte del programa que maneja los datos y las reglas del negocio.
    #   - código de control: palabra fija que representa una situación, como ERROR_BD.
    # ───────────────────────────────────────────────────────────
    def cargar_por_id(self, id_plantilla):
        # ───────────────────────────────────────────────────────────
        # Elemento:           from database.conexion import obtener_conexion
        # Comentario técnico: Trae, solo cuando se necesita, la función que abre la conexión con la base de datos.
        # Función técnica:    Evitar un "círculo" en el que dos archivos se piden cosas el uno al otro.
        # Rol arquitectónico: Unión entre el Modelo y la base de datos.
        # Diccionario:
        #   - importación local: traer una herramienta dentro de un método.
        #   - conexión: canal abierto para hablar con la base de datos.
        #   - from: indica de qué archivo se va a traer una pieza.
        #   - database.conexion: archivo conexion.py que está en la carpeta database.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
        #   - import: trae al programa una pieza ya escrita para poder usarla.
        #   - obtener_conexion: función que abre la conexión con la base de datos.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - capa Modelo: parte del programa que maneja los datos y las reglas del negocio.
        # ───────────────────────────────────────────────────────────
        from database.conexion import obtener_conexion

        # ───────────────────────────────────────────────────────────
        # Elemento:           conexion = None
        # Comentario técnico: Crea la variable de conexión sin valor, es decir, todavía sin conexión.
        # Función técnica:    Permitir que finally pregunte si hay una conexión que cerrar.
        # Rol arquitectónico: Apoyo para cerrar bien los recursos.
        # Diccionario:
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - None: significa "nada".
        #   - try: abre una zona vigilada; si allí ocurre un error, Python salta al bloque except o finally.
        #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        # ───────────────────────────────────────────────────────────
        conexion = None
        try:
            # ───────────────────────────────────────────────────────────
            # Elemento:           conexion y cursor
            # Comentario técnico: Abre la conexión con la base de datos y crea el cursor.
            # Función técnica:    Dejar listo el canal para enviar la consulta.
            # Rol arquitectónico: Acceso a la base de datos.
            # Diccionario:
            #   - cursor: objeto que envía las órdenes SQL y recibe las respuestas.
            #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - obtener_conexion: función que abre la conexión con la base de datos.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - consulta: pedido escrito que se envía al sistema que guarda la información, casi siempre para leer datos.
            #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - variable: nombre que guarda un dato para usarlo después.
            # ───────────────────────────────────────────────────────────
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            # ───────────────────────────────────────────────────────────
            # Elemento:           Paso 1: cursor.execute(SELECT ...)
            # Comentario técnico: Pide las 11 columnas de la plantilla cuyo id sea el indicado.
            # Función técnica:    Traer la fila completa de la plantilla buscada.
            # Rol arquitectónico: Lectura principal de la operación (RN50).
            # Diccionario:
            #   - SELECT ... FROM ... WHERE: orden SQL que pide ciertos datos de una tabla donde se cumpla una condición.
            #   - ?: espacio reservado donde se coloca un dato de forma segura.
            #   - (id_plantilla,): tupla de un solo elemento; la coma es obligatoria.
            #   - comillas triples ("""): permiten escribir un texto, aquí la orden SQL, en varias líneas.
            #   - execute(consulta, datos): método del cursor que envía la orden SQL junto con los datos que reemplazan cada "?".
            #   - cursor: objeto que envía las órdenes SQL a la base de datos y recibe sus respuestas.
            #   - RN50: regla de negocio (norma que el sistema debe cumplir) número 50. Cada fila del listado debe tener el botón "Editar", que abre el formulario emergente con el título "Editar plantilla" y los datos actuales de esa plantilla.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
            #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
            #   - columna: cada encabezado de un cuadro de información, como nombre o precio.
            #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            # ───────────────────────────────────────────────────────────
            cursor.execute(
                """SELECT id, nombre, version, descripcion, categoria, precio, estado, archivo_word, portada, fecha_registro, registrado_por
                   FROM plantillas WHERE id = ?""",
                (id_plantilla,)
            )

            # ───────────────────────────────────────────────────────────
            # Elemento:           fila = cursor.fetchone()
            # Comentario técnico: Pide la primera fila de la respuesta, o nada si no hubo ninguna.
            # Función técnica:    Obtener el registro encontrado.
            # Rol arquitectónico: Lectura del resultado.
            # Diccionario:
            #   - fila: un registro (renglón) de la tabla.
            #   - fetchone: método del cursor que entrega la primera fila de la respuesta, o None si no hubo ninguna.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - cursor: objeto que envía las órdenes SQL a la base de datos y recibe sus respuestas.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
            #   - registro: datos guardados de un solo elemento.
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            # ───────────────────────────────────────────────────────────
            fila = cursor.fetchone()

            # ───────────────────────────────────────────────────────────
            # Elemento:           Paso 2: if fila is None
            # Comentario técnico: Si no llegó ninguna fila, esa plantilla no existe.
            # Función técnica:    Devolver el código NO_EXISTE.
            # Rol arquitectónico: Respuesta de error (Tipo C).
            # Diccionario:
            #   - is None: pregunta "¿no hay nada?".
            #   - NO_EXISTE: código que significa "no se encontró ese registro".
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - fila: un registro, o renglón, devuelto por la base de datos; vale None si no se encontró.
            #   - return: termina el método y entrega una respuesta a quien lo llamó.
            #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - registro: datos guardados de un solo elemento.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - Tipo C: forma de respuesta con dos valores: True o False, y un resultado: None, una palabra especial o, en listar, las plantillas encontradas.
            # ───────────────────────────────────────────────────────────
            if fila is None:
                return False, NO_EXISTE

            # ───────────────────────────────────────────────────────────
            # Elemento:           Paso 3: copiar los 11 datos al objeto
            # Comentario técnico: Pasa cada columna de la fila al atributo que le corresponde; el precio se convierte a entero.
            # Función técnica:    Dejar el objeto con los mismos datos que tiene la base de datos.
            # Rol arquitectónico: Traducción de una fila de la base de datos a un objeto Plantilla.
            # Diccionario:
            #   - fila["nombre"]: busca el dato de la columna "nombre" dentro de la fila.
            #   - int(): convierte un dato en número entero.
            #   - atributo: dato que pertenece a un objeto.
            #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - id: número único que identifica a la plantilla.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - version: dato con el número de edición del documento, como "1.0".
            #   - descripcion: dato con la explicación de para qué sirve la plantilla.
            #   - categoria: dato con el tema de la plantilla, como "Salud".
            #   - precio: dato con el valor de la plantilla en pesos.
            #   - estado: dato que indica si la plantilla está ACTIVO o INACTIVO.
            #   - archivo_word: dato del documento Word: en el objeto, su nombre guardado; en validar_todo, el par (nombre, peso).
            #   - portada: dato de la imagen de portada: en el objeto, su nombre guardado; en validar_todo, el par (nombre, peso).
            #   - fecha_registro: fecha y hora en que se creó la plantilla.
            #   - registrado_por: número del Administrador que creó la plantilla.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - columna: cada encabezado de un cuadro de información, como nombre o precio.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            # ───────────────────────────────────────────────────────────
            self.id = fila["id"]
            self.nombre = fila["nombre"]
            self.version = fila["version"]
            self.descripcion = fila["descripcion"]
            self.categoria = fila["categoria"]
            self.precio = int(fila["precio"])
            self.estado = fila["estado"]
            self.archivo_word = fila["archivo_word"]
            self.portada = fila["portada"]
            self.fecha_registro = fila["fecha_registro"]
            self.registrado_por = fila["registrado_por"]

            # ───────────────────────────────────────────────────────────
            # Elemento:           return True, None
            # Comentario técnico: Respuesta cuando la plantilla se cargó bien.
            # Función técnica:    Informar que los datos ya están en el objeto.
            # Rol arquitectónico: Respuesta de éxito (Tipo C).
            # Diccionario:
            #   - True: valor booleano "verdadero".
            #   - None: significa "nada", aquí "no hay código de error".
            #   - return: termina el método y entrega una respuesta a quien lo llamó.
            #   - except: bloque que se ejecuta solo si ocurrió un error dentro del try.
            #   - sqlite3: herramienta de Python para trabajar con la base de datos SQLite.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - Error (sqlite3.Error): tipo de error general que avisa una falla de la base de datos.
            #   - as: le pone un nombre al error atrapado para poder usarlo.
            #   - error_bd: nombre que recibe el error atrapado; contiene la descripción de la falla.
            #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - Tipo C: forma de respuesta con dos valores: True o False, y un resultado: None, una palabra especial o, en listar, las plantillas encontradas.
            # ───────────────────────────────────────────────────────────
            return True, None

        except sqlite3.Error as error_bd:
            # ───────────────────────────────────────────────────────────
            # Elemento:           except sqlite3.Error
            # Comentario técnico: Atrapa cualquier error de la base de datos.
            # Función técnica:    Mostrar el error en la consola y devolver ERROR_BD.
            # Rol arquitectónico: Manejo de errores técnicos.
            # Diccionario:
            #   - except: bloque que se ejecuta solo si hubo un error dentro del try.
            #   - print: orden que escribe un texto en la consola, la ventana donde el programa muestra mensajes técnicos.
            #   - f"... {error_bd}": texto con una f delante; lo escrito entre llaves se cambia por el contenido de la variable.
            #   - # dentro de las comillas: forma parte del mensaje impreso; allí no funciona como comentario.
            #   - return: termina el método y entrega una respuesta a quien lo llamó.
            #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
            #   - ERROR_BD: código que avisa una falla al trabajar con la base de datos.
            #   - finally: bloque que se ejecuta siempre al terminar el try, haya o no error.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - variable: nombre que guarda un dato para usarlo después.
            #   - consola: ventana de texto donde el programa muestra mensajes técnicos.
            # ───────────────────────────────────────────────────────────
            print(f"# Error al cargar plantilla por id: {error_bd}")
            return False, ERROR_BD

        finally:
            # ───────────────────────────────────────────────────────────
            # Elemento:           finally: conexion.close()
            # Comentario técnico: Bloque que se ejecuta siempre, haya o no error.
            # Función técnica:    Cerrar la conexión si se abrió.
            # Rol arquitectónico: Cierre seguro de recursos.
            # Diccionario:
            #   - finally: "al final, pase lo que pase".
            #   - close(): cierra la conexión con la base de datos.
            #   - if conexion: una conexión abierta cuenta como verdadero; None cuenta como falso.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            # ───────────────────────────────────────────────────────────
            if conexion:
                conexion.close()

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método actualizar
    # Comentario técnico: Cambia en la base de datos los datos de una plantilla que ya existe.
    # Función técnica:    Modifica la fila según su id, comprobando que exista y que el cambio sea completo o ninguno (RN51-RN53, RN61-RN63).
    # Rol arquitectónico: Operación de modificación del Modelo (resultado Tipo C).
    # Diccionario:
    #   - Tipo C: respuesta en forma de tupla (booleano, código de control o None).
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - UPDATE: orden SQL que modifica filas que ya existen.
    #   - rowcount: cantidad de filas que cambió la última orden. Si es 0, no encontró nada que cambiar.
    #   - transacción: grupo de cambios que se confirman todos juntos o no se confirma ninguno.
    #   - commit: confirma los cambios y los vuelve permanentes.
    #   - rollback: cancela los cambios, como si nunca hubieran pasado.
    #   - IntegrityError: error que aparece cuando se rompe una regla de la tabla, como repetir un dato único.
    #   - parámetro "?": espacio reservado donde se coloca un dato de forma segura.
    #   - try / except / finally: try contiene instrucciones que pueden fallar; except se ejecuta si ocurre el error indicado, y así el programa no se detiene; finally se ejecuta siempre al terminar, haya o no error.
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - actualizar: método que modifica una plantilla existente.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - RN51: regla de negocio (norma que el sistema debe cumplir) número 51. En la edición, el archivo Word y la portada son opcionales. Si no se selecciona uno, se conserva el actual. Si se selecciona, reemplaza al actual.
    #   - RN52: regla de negocio (norma que el sistema debe cumplir) número 52. Al editar se aplican las validaciones de las Actividades 9 a 17, con dos diferencias: los archivos solo se validan si se seleccionan, y la unicidad de Nombre + Versión excluye a la propia plantilla.
    #   - RN53: regla de negocio (norma que el sistema debe cumplir) número 53. Si se reemplaza un archivo, el anterior se elimina del servidor solo después de actualizar los datos con éxito. La fecha de registro original no cambia.
    #   - RN61: regla de negocio (norma que el sistema debe cumplir) número 61. Toda acción que modifique el catálogo (registrar, editar, cambiar estado) debe guardarse completa o no guardarse.
    #   - RN62: regla de negocio (norma que el sistema debe cumplir) número 62. Los cambios del Administrador deben quedar guardados en el instante en que ocurren y verse en el siguiente listado, aunque cierre sesión o se reinicie la aplicación.
    #   - RN63: regla de negocio (norma que el sistema debe cumplir) número 63. Cada plantilla debe tener siempre sus dos archivos asociados: no puede existir un registro sin archivos ni archivos sin registro.
    #   - DD-2: decisión de diseño (forma acordada de resolver algo) número 2: no guardar si faltan los nombres de los archivos.
    #   - DD-3: decisión de diseño (forma acordada de resolver algo) número 3: distinguir el error por dato repetido de otros errores de integridad.
    #   - DD-4: decisión de diseño (forma acordada de resolver algo) número 4: convertir el precio a número justo antes de guardarlo.
    #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
    #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    #   - capa Modelo: parte del programa que maneja los datos y las reglas del negocio.
    #   - integridad: cumplimiento de las reglas que protegen la información, como no repetir un dato único.
    #   - código de control: palabra fija que representa una situación, como ERROR_BD.
    # ───────────────────────────────────────────────────────────
    def actualizar(self):
        # ───────────────────────────────────────────────────────────
        # Elemento:           from database.conexion import obtener_conexion
        # Comentario técnico: Trae, solo cuando se necesita, la función que abre la conexión con la base de datos.
        # Función técnica:    Evitar un "círculo" en el que dos archivos se piden cosas el uno al otro.
        # Rol arquitectónico: Unión entre el Modelo y la base de datos.
        # Diccionario:
        #   - importación local: traer una herramienta dentro de un método.
        #   - conexión: canal abierto para hablar con la base de datos.
        #   - from: indica de qué archivo se va a traer una pieza.
        #   - database.conexion: archivo conexion.py que está en la carpeta database.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
        #   - import: trae al programa una pieza ya escrita para poder usarla.
        #   - obtener_conexion: función que abre la conexión con la base de datos.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - capa Modelo: parte del programa que maneja los datos y las reglas del negocio.
        # ───────────────────────────────────────────────────────────
        from database.conexion import obtener_conexion

        # ───────────────────────────────────────────────────────────
        # Elemento:           Paso 1: if self.id is None
        # Comentario técnico: Pregunta si la plantilla no tiene número de identificación.
        # Función técnica:    Impedir actualizar una plantilla que no se sabe cuál es.
        # Rol arquitectónico: Revisión previa a escribir.
        # Diccionario:
        #   - is None: pregunta "¿no hay nada?".
        #   - NO_EXISTE: código que significa "no se encontró ese registro".
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - id: número único que identifica a la plantilla.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
        #   - registro: datos guardados de un solo elemento.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        # ───────────────────────────────────────────────────────────
        if self.id is None:
            return False, NO_EXISTE

        # ───────────────────────────────────────────────────────────
        # Elemento:           Paso 2: revisar que existan los nombres de los archivos (DD-2)
        # Comentario técnico: Pregunta si falta el nombre del archivo Word o el de la portada.
        # Función técnica:    Si falta alguno, no se cambia nada en la base de datos.
        # Rol arquitectónico: Protección antes de actualizar.
        # Diccionario:
        #   - not x: significa "x está vacío o no existe".
        #   - or: palabra que significa "o".
        #   - not self.archivo_word: verdadero cuando el dato es None o un texto vacío.
        #   - not str(self.archivo_word).strip(): verdadero cuando el texto solo tiene espacios.
        #   - not self.portada y not str(self.portada).strip(): las mismas dos preguntas para la portada.
        #   - orden: Python revisa de izquierda a derecha y se detiene en la primera parte verdadera.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
        #   - ERROR_BD: código que avisa una falla al trabajar con la base de datos.
        #   - DD-2: decisión de diseño (forma acordada de resolver algo) número 2: no guardar si faltan los nombres de los archivos.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        # ───────────────────────────────────────────────────────────
        if not self.archivo_word or not str(self.archivo_word).strip() or not self.portada or not str(self.portada).strip():
            return False, ERROR_BD

        # ───────────────────────────────────────────────────────────
        # Elemento:           Paso 3: convertir el precio a número (DD-4)
        # Comentario técnico: Intenta pasar el precio de texto a número entero.
        # Función técnica:    Guardar el precio como número en la base de datos.
        # Rol arquitectónico: Cambio de tipo de dato justo antes de guardar.
        # Diccionario:
        #   - int(): convierte un texto como "500" en el número entero 500.
        #   - try / except: try contiene instrucciones que pueden fallar; except se ejecuta si ocurre el error indicado, y así el programa no se detiene.
        #   - except (ValueError, TypeError): atrapa cualquiera de los dos errores y el método termina con ERROR_BD.
        #   - precio_entero: variable con el precio convertido en número sin decimales.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - precio: dato con el valor de la plantilla en pesos.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
        #   - ERROR_BD: código que avisa una falla al trabajar con la base de datos.
        #   - DD-4: decisión de diseño (forma acordada de resolver algo) número 4: convertir el precio a número justo antes de guardarlo.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        #   - variable: nombre que guarda un dato para usarlo después.
        # ───────────────────────────────────────────────────────────
        try:
            precio_entero = int(self.precio)
        except (ValueError, TypeError):
            return False, ERROR_BD

        # ───────────────────────────────────────────────────────────
        # Elemento:           conexion = None
        # Comentario técnico: Crea la variable de conexión sin valor, es decir, todavía sin conexión.
        # Función técnica:    Permitir que except y finally pregunten si hay una conexión abierta.
        # Rol arquitectónico: Apoyo para cerrar bien los recursos.
        # Diccionario:
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - None: significa "nada".
        #   - try: abre una zona vigilada; si allí ocurre un error, Python salta al bloque except o finally.
        #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        # ───────────────────────────────────────────────────────────
        conexion = None
        try:
            # ───────────────────────────────────────────────────────────
            # Elemento:           conexion y cursor
            # Comentario técnico: Abre la conexión con la base de datos y crea el cursor.
            # Función técnica:    Dejar listo el canal para enviar la orden de actualizar.
            # Rol arquitectónico: Acceso a la base de datos.
            # Diccionario:
            #   - cursor: objeto que envía las órdenes SQL y recibe las respuestas.
            #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - obtener_conexion: función que abre la conexión con la base de datos.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - variable: nombre que guarda un dato para usarlo después.
            # ───────────────────────────────────────────────────────────
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            # ───────────────────────────────────────────────────────────
            # Elemento:           Paso 4: cursor.execute(UPDATE ...)
            # Comentario técnico: Envía la orden de cambiar 8 columnas de la plantilla con el id indicado.
            # Función técnica:    Modificar los datos editables. No toca la fecha en que se registró ni quién la registró.
            # Rol arquitectónico: Escritura principal de la operación (RN51).
            # Diccionario:
            #   - UPDATE ... SET ... WHERE: orden SQL que modifica ciertos datos en las filas donde se cumpla una condición.
            #   - ?: espacio reservado donde se coloca un dato de forma segura.
            #   - comillas triples ("""): permiten escribir un texto, aquí la orden SQL, en varias líneas.
            #   - execute(consulta, datos): método del cursor que envía la orden SQL junto con los datos que reemplazan cada "?".
            #   - cursor: objeto que envía las órdenes SQL a la base de datos y recibe sus respuestas.
            #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
            #   - nombre: dato con el nombre de la plantilla.
            #   - version: dato con el número de edición del documento, como "1.0".
            #   - descripcion: dato con la explicación de para qué sirve la plantilla.
            #   - categoria: dato con el tema de la plantilla, como "Salud".
            #   - precio_entero: variable con el precio convertido en número sin decimales.
            #   - estado: dato que indica si la plantilla está ACTIVO o INACTIVO.
            #   - archivo_word: dato del documento Word: en el objeto, su nombre guardado; en validar_todo, el par (nombre, peso).
            #   - portada: dato de la imagen de portada: en el objeto, su nombre guardado; en validar_todo, el par (nombre, peso).
            #   - id: número único que identifica a la plantilla.
            #   - RN51: regla de negocio (norma que el sistema debe cumplir) número 51. En la edición, el archivo Word y la portada son opcionales. Si no se selecciona uno, se conserva el actual. Si se selecciona, reemplaza al actual.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
            #   - columna: cada encabezado de un cuadro de información, como nombre o precio.
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - variable: nombre que guarda un dato para usarlo después.
            # ───────────────────────────────────────────────────────────
            cursor.execute(
                """UPDATE plantillas
                   SET nombre = ?, version = ?, descripcion = ?, categoria = ?, precio = ?, estado = ?, archivo_word = ?, portada = ?
                   WHERE id = ?""",
                (
                    self.nombre,
                    self.version,
                    self.descripcion,
                    self.categoria,
                    precio_entero,
                    self.estado,
                    self.archivo_word,
                    self.portada,
                    self.id,
                )
            )

            # ───────────────────────────────────────────────────────────
            # Elemento:           Paso 5: if cursor.rowcount == 0
            # Comentario técnico: Si la orden no cambió ninguna fila, esa plantilla ya no existe.
            # Función técnica:    Cancelar la transacción y devolver NO_EXISTE.
            # Rol arquitectónico: Revisión de existencia después de escribir.
            # Diccionario:
            #   - rowcount: cantidad de filas que cambió la última orden.
            #   - rollback: cancela los cambios pendientes.
            #   - == 0: pregunta "¿es igual a cero?". Un solo signo = guarda un dato; dos signos == comparan.
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - cursor: objeto que envía las órdenes SQL a la base de datos y recibe sus respuestas.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
            #   - return: termina el método y entrega una respuesta a quien lo llamó.
            #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
            #   - NO_EXISTE: código que avisa que no se encontró la plantilla.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - variable: nombre que guarda un dato para usarlo después.
            #   - transacción: grupo de cambios en la información guardada que se confirman todos juntos o ninguno.
            # ───────────────────────────────────────────────────────────
            if cursor.rowcount == 0:
                conexion.rollback()
                return False, NO_EXISTE

            # ───────────────────────────────────────────────────────────
            # Elemento:           Paso 6: commit y return True, None
            # Comentario técnico: Confirma los cambios y responde que todo salió bien.
            # Función técnica:    Volver permanente la actualización.
            # Rol arquitectónico: Cierre exitoso de la transacción (RN61-RN63).
            # Diccionario:
            #   - commit: confirma los cambios de una transacción.
            #   - True: valor booleano "verdadero".
            #   - None: significa "nada", aquí "no hay código de error".
            #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - return: termina el método y entrega una respuesta a quien lo llamó.
            #   - except: bloque que se ejecuta solo si ocurrió un error dentro del try.
            #   - sqlite3: herramienta de Python para trabajar con la base de datos SQLite.
            #   - IntegrityError: error que aparece cuando se rompe una regla de la tabla, como repetir un dato único.
            #   - as: le pone un nombre al error atrapado para poder usarlo.
            #   - error_bd: nombre que recibe el error atrapado; contiene la descripción de la falla.
            #   - RN61: regla de negocio (norma que el sistema debe cumplir) número 61. Toda acción que modifique el catálogo (registrar, editar, cambiar estado) debe guardarse completa o no guardarse.
            #   - RN62: regla de negocio (norma que el sistema debe cumplir) número 62. Los cambios del Administrador deben quedar guardados en el instante en que ocurren y verse en el siguiente listado, aunque cierre sesión o se reinicie la aplicación.
            #   - RN63: regla de negocio (norma que el sistema debe cumplir) número 63. Cada plantilla debe tener siempre sus dos archivos asociados: no puede existir un registro sin archivos ni archivos sin registro.
            #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - variable: nombre que guarda un dato para usarlo después.
            #   - transacción: grupo de cambios en la información guardada que se confirman todos juntos o ninguno.
            # ───────────────────────────────────────────────────────────
            conexion.commit()
            return True, None

        except sqlite3.IntegrityError as error_bd:
            # ───────────────────────────────────────────────────────────
            # Elemento:           except sqlite3.IntegrityError (DD-3)
            # Comentario técnico: Atrapa el error que ocurre cuando se rompe una regla de la tabla.
            # Función técnica:    Mostrar el error, cancelar los cambios y devolver DUPLICADA si fue un dato repetido, o ERROR_BD si fue otra cosa.
            # Rol arquitectónico: Traduce errores de la base de datos al código que entiende el Controlador.
            # Diccionario:
            #   - IntegrityError: error por romper una regla de integridad de la tabla.
            #   - rollback: cancela los cambios pendientes.
            #   - startswith: pregunta si un texto empieza con ciertas palabras.
            #   - "UNIQUE constraint failed": frase con la que SQLite avisa que se repitió un dato que debía ser único.
            #   - f"... {error_bd}": texto con una f delante; lo escrito entre llaves se cambia por el contenido de la variable.
            #   - # dentro de las comillas: forma parte del mensaje impreso; allí no funciona como comentario.
            #   - str(error_bd): convierte el error en texto para poder revisar cómo empieza.
            #   - dos return: si el if se cumple se responde DUPLICADA; si no, se sigue hasta ERROR_BD.
            #   - print: orden que escribe un texto en la consola, la ventana donde el programa muestra mensajes técnicos.
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
            #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
            #   - DUPLICADA: código que avisa que ya existe una plantilla con ese nombre y versión.
            #   - ERROR_BD: código que avisa una falla al trabajar con la base de datos.
            #   - except: bloque que se ejecuta solo si ocurrió un error dentro del try.
            #   - sqlite3: herramienta de Python para trabajar con la base de datos SQLite.
            #   - Error (sqlite3.Error): tipo de error general que avisa una falla de la base de datos.
            #   - as: le pone un nombre al error atrapado para poder usarlo.
            #   - DD-3: decisión de diseño (forma acordada de resolver algo) número 3: distinguir el error por dato repetido de otros errores de integridad.
            #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - variable: nombre que guarda un dato para usarlo después.
            #   - Controlador: parte del programa que recibe lo que hace el usuario y decide qué hacer.
            #   - consola: ventana de texto donde el programa muestra mensajes técnicos.
            #   - integridad: cumplimiento de las reglas que protegen la información, como no repetir un dato único.
            # ───────────────────────────────────────────────────────────
            print(f"# Error de integridad al actualizar plantilla: {error_bd}")
            if conexion:
                conexion.rollback()

            if str(error_bd).startswith("UNIQUE constraint failed"):
                return False, DUPLICADA
            return False, ERROR_BD

        except sqlite3.Error as error_bd:
            # ───────────────────────────────────────────────────────────
            # Elemento:           except sqlite3.Error
            # Comentario técnico: Atrapa cualquier otro error de la base de datos.
            # Función técnica:    Mostrar el error, cancelar los cambios y devolver ERROR_BD.
            # Rol arquitectónico: Manejo general de errores técnicos.
            # Diccionario:
            #   - sqlite3.Error: tipo de error general de SQLite.
            #   - rollback: cancela los cambios pendientes.
            #   - f"... {error_bd}": texto con una f delante; lo escrito entre llaves se cambia por el contenido de la variable.
            #   - # dentro de las comillas: forma parte del mensaje impreso; allí no funciona como comentario.
            #   - print: orden que escribe un texto en la consola, la ventana donde el programa muestra mensajes técnicos.
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
            #   - return: termina el método y entrega una respuesta a quien lo llamó.
            #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
            #   - ERROR_BD: código que avisa una falla al trabajar con la base de datos.
            #   - finally: bloque que se ejecuta siempre al terminar el try, haya o no error.
            #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - variable: nombre que guarda un dato para usarlo después.
            #   - consola: ventana de texto donde el programa muestra mensajes técnicos.
            # ───────────────────────────────────────────────────────────
            print(f"# Error de base de datos al actualizar plantilla: {error_bd}")
            if conexion:
                conexion.rollback()
            return False, ERROR_BD

        finally:
            # ───────────────────────────────────────────────────────────
            # Elemento:           finally: conexion.close()
            # Comentario técnico: Bloque que se ejecuta siempre, haya o no error.
            # Función técnica:    Cerrar la conexión si se abrió.
            # Rol arquitectónico: Cierre seguro de recursos.
            # Diccionario:
            #   - finally: "al final, pase lo que pase".
            #   - close(): cierra la conexión con la base de datos.
            #   - if conexion: una conexión abierta cuenta como verdadero; None cuenta como falso.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            # ───────────────────────────────────────────────────────────
            if conexion:
                conexion.close()

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método cambiar_estado
    # Comentario técnico: Cambia una plantilla de ACTIVO a INACTIVO, o de INACTIVO a ACTIVO.
    # Función técnica:    Hace el cambio con una sola orden SQL y luego actualiza nombre, versión y estado del objeto (RN55, RN56).
    # Rol arquitectónico: Operación de cambio de estado del Modelo (resultado Tipo C).
    # Diccionario:
    #   - Tipo C: respuesta en forma de tupla (booleano, código de control o None).
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - CASE WHEN: forma de elegir un valor según el caso que se cumpla, dentro de una orden SQL.
    #   - atómico: que se hace completo o no se hace; sin quedar a medias.
    #   - rowcount: cantidad de filas que cambió la última orden. Si es 0, no encontró nada.
    #   - commit: confirma los cambios y los vuelve permanentes.
    #   - rollback: cancela los cambios, como si nunca hubieran pasado.
    #   - fetchone: método del cursor que entrega la primera fila de la respuesta, o None si no hubo ninguna.
    #   - parámetro "?": espacio reservado donde se coloca un dato de forma segura.
    #   - try / except / finally: try contiene instrucciones que pueden fallar; except se ejecuta si ocurre el error indicado, y así el programa no se detiene; finally se ejecuta siempre al terminar, haya o no error.
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - cambiar_estado: método que alterna entre ACTIVO e INACTIVO.
    #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
    #   - RN55: regla de negocio (norma que el sistema debe cumplir) número 55. El estado debe poder cambiarse desde el listado con un solo clic y sin pantalla de confirmación, porque el cambio es reversible.
    #   - RN56: regla de negocio (norma que el sistema debe cumplir) número 56. Tras el cambio se muestra un mensaje y el listado actualizado, sin filtros. El cambio de estado no modifica los demás datos, los archivos ni las ventas ya realizadas.
    #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
    #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
    #   - capa Modelo: parte del programa que maneja los datos y las reglas del negocio.
    #   - cursor: mensajero que envía las órdenes al sistema que guarda la información y recibe sus respuestas.
    #   - código de control: palabra fija que representa una situación, como ERROR_BD.
    # ───────────────────────────────────────────────────────────
    def cambiar_estado(self):
        # ───────────────────────────────────────────────────────────
        # Elemento:           from database.conexion import obtener_conexion
        # Comentario técnico: Trae, solo cuando se necesita, la función que abre la conexión con la base de datos.
        # Función técnica:    Evitar un "círculo" en el que dos archivos se piden cosas el uno al otro.
        # Rol arquitectónico: Unión entre el Modelo y la base de datos.
        # Diccionario:
        #   - importación local: traer una herramienta dentro de un método.
        #   - conexión: canal abierto para hablar con la base de datos.
        #   - from: indica de qué archivo se va a traer una pieza.
        #   - database.conexion: archivo conexion.py que está en la carpeta database.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
        #   - import: trae al programa una pieza ya escrita para poder usarla.
        #   - obtener_conexion: función que abre la conexión con la base de datos.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - capa Modelo: parte del programa que maneja los datos y las reglas del negocio.
        # ───────────────────────────────────────────────────────────
        from database.conexion import obtener_conexion

        # ───────────────────────────────────────────────────────────
        # Elemento:           Paso 1: if self.id is None
        # Comentario técnico: Pregunta si la plantilla no tiene número de identificación.
        # Función técnica:    Impedir cambiar el estado de una plantilla que no se sabe cuál es.
        # Rol arquitectónico: Revisión previa a escribir.
        # Diccionario:
        #   - is None: pregunta "¿no hay nada?".
        #   - NO_EXISTE: código que significa "no se encontró ese registro".
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - id: número único que identifica a la plantilla.
        #   - return: termina el método y entrega una respuesta a quien lo llamó.
        #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
        #   - registro: datos guardados de un solo elemento.
        #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
        # ───────────────────────────────────────────────────────────
        if self.id is None:
            return False, NO_EXISTE

        # ───────────────────────────────────────────────────────────
        # Elemento:           conexion = None
        # Comentario técnico: Crea la variable de conexión sin valor, es decir, todavía sin conexión.
        # Función técnica:    Permitir que except y finally pregunten si hay una conexión abierta.
        # Rol arquitectónico: Apoyo para cerrar bien los recursos.
        # Diccionario:
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - None: significa "nada".
        #   - try: abre una zona vigilada; si allí ocurre un error, Python salta al bloque except o finally.
        #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        # ───────────────────────────────────────────────────────────
        conexion = None
        try:
            # ───────────────────────────────────────────────────────────
            # Elemento:           conexion y cursor
            # Comentario técnico: Abre la conexión con la base de datos y crea el cursor.
            # Función técnica:    Dejar listo el canal para enviar la orden de cambio.
            # Rol arquitectónico: Acceso a la base de datos.
            # Diccionario:
            #   - cursor: objeto que envía las órdenes SQL y recibe las respuestas.
            #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - obtener_conexion: función que abre la conexión con la base de datos.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - variable: nombre que guarda un dato para usarlo después.
            # ───────────────────────────────────────────────────────────
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            # ───────────────────────────────────────────────────────────
            # Elemento:           Paso 2: UPDATE con CASE
            # Comentario técnico: Una sola orden que cambia ACTIVO por INACTIVO y viceversa; cualquier otro valor queda igual.
            # Función técnica:    Calcular el nuevo estado dentro de la base de datos, sin depender de lo que muestre la pantalla (RN55).
            # Rol arquitectónico: Escritura principal de la operación.
            # Diccionario:
            #   - CASE estado WHEN 'ACTIVO' THEN 'INACTIVO': cuando el estado es ACTIVO, pasa a ser INACTIVO.
            #   - ELSE estado: en cualquier otro caso, el estado se deja como está.
            #   - END: marca el final de la estructura CASE.
            #   - comillas triples ("""): permiten escribir un texto, aquí la orden SQL, en varias líneas.
            #   - execute(consulta, datos): método del cursor que envía la orden SQL junto con los datos que reemplazan cada "?".
            #   - comillas simples (' '): marcan un texto dentro de la orden SQL.
            #   - (self.id,): tupla de un solo elemento; la coma es obligatoria.
            #   - cursor: objeto que envía las órdenes SQL a la base de datos y recibe sus respuestas.
            #   - UPDATE: orden SQL que modifica filas que ya existen en una tabla.
            #   - SET: parte de UPDATE que indica qué columnas cambian y con qué valor.
            #   - WHERE: parte de la orden SQL que pone la condición que deben cumplir las filas.
            #   - RN55: regla de negocio (norma que el sistema debe cumplir) número 55. El estado debe poder cambiarse desde el listado con un solo clic y sin pantalla de confirmación, porque el cambio es reversible.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
            #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
            #   - columna: cada encabezado de un cuadro de información, como nombre o precio.
            #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            # ───────────────────────────────────────────────────────────
            cursor.execute(
                """UPDATE plantillas
                   SET estado = CASE estado
                       WHEN 'ACTIVO' THEN 'INACTIVO'
                       WHEN 'INACTIVO' THEN 'ACTIVO'
                       ELSE estado
                   END
                   WHERE id = ?""",
                (self.id,)
            )

            # ───────────────────────────────────────────────────────────
            # Elemento:           Paso 3: if cursor.rowcount == 0
            # Comentario técnico: Si la orden no cambió ninguna fila, esa plantilla no existe.
            # Función técnica:    Cancelar la transacción y devolver NO_EXISTE.
            # Rol arquitectónico: Revisión de existencia después de escribir.
            # Diccionario:
            #   - rowcount: cantidad de filas que cambió la última orden.
            #   - rollback: cancela los cambios pendientes.
            #   - == 0: pregunta "¿es igual a cero?". Un solo signo = guarda un dato; dos signos == comparan.
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - cursor: objeto que envía las órdenes SQL a la base de datos y recibe sus respuestas.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
            #   - return: termina el método y entrega una respuesta a quien lo llamó.
            #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
            #   - NO_EXISTE: código que avisa que no se encontró la plantilla.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - variable: nombre que guarda un dato para usarlo después.
            #   - transacción: grupo de cambios en la información guardada que se confirman todos juntos o ninguno.
            # ───────────────────────────────────────────────────────────
            if cursor.rowcount == 0:
                conexion.rollback()
                return False, NO_EXISTE

            # ───────────────────────────────────────────────────────────
            # Elemento:           Paso 4: SELECT para sincronizar el objeto
            # Comentario técnico: Lee de nuevo nombre, versión y estado, y los copia al objeto.
            # Función técnica:    Que el objeto en memoria muestre el estado nuevo y no el viejo (RN56).
            # Rol arquitectónico: Mantiene el objeto igual que la base de datos.
            # Diccionario:
            #   - SELECT: orden SQL que lee datos sin cambiarlos.
            #   - fetchone: método del cursor que entrega la primera fila de la respuesta, o None si no hubo ninguna.
            #   - memoria: espacio temporal del computador donde el programa guarda sus datos mientras corre.
            #   - cursor: objeto que envía las órdenes SQL a la base de datos y recibe sus respuestas.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - execute: método del cursor que envía una orden SQL junto con los datos que reemplazan cada "?".
            #   - FROM: parte de la orden SQL que indica de qué tabla salen los datos.
            #   - WHERE: parte de la orden SQL que pone la condición que deben cumplir las filas.
            #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
            #   - id: número único que identifica a la plantilla.
            #   - fila: un registro, o renglón, devuelto por la base de datos; vale None si no se encontró.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - RN56: regla de negocio (norma que el sistema debe cumplir) número 56. Tras el cambio se muestra un mensaje y el listado actualizado, sin filtros. El cambio de estado no modifica los demás datos, los archivos ni las ventas ya realizadas.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
            #   - registro: datos guardados de un solo elemento.
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            # ───────────────────────────────────────────────────────────
            cursor.execute(
                "SELECT nombre, version, estado FROM plantillas WHERE id = ?",
                (self.id,)
            )
            fila = cursor.fetchone()
            # ───────────────────────────────────────────────────────────
            # Elemento:           if fila is not None: copiar los datos al objeto
            # Comentario técnico: Si la consulta trajo la plantilla, pasa tres columnas a los atributos.
            # Función técnica:    Actualizar nombre, versión y estado del objeto (RN56).
            # Rol arquitectónico: Sincronización del objeto con la base de datos.
            # Diccionario:
            #   - is not None: pregunta "¿llegó una fila?".
            #   - fila["estado"]: dato de la columna estado dentro de la fila.
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - self: significa "este mismo objeto", es decir, la plantilla con la que se está trabajando.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - nombre: dato con el nombre de la plantilla.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - version: dato con el número de edición del documento, como "1.0".
            #   - RN56: regla de negocio (norma que el sistema debe cumplir) número 56. Tras el cambio se muestra un mensaje y el listado actualizado, sin filtros. El cambio de estado no modifica los demás datos, los archivos ni las ventas ya realizadas.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - columna: cada encabezado de un cuadro de información, como nombre o precio.
            #   - consulta: pedido escrito que se envía al sistema que guarda la información, casi siempre para leer datos.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - atributo: dato propio de un elemento del programa, como su precio.
            # ───────────────────────────────────────────────────────────
            if fila is not None:
                self.nombre = fila["nombre"]
                self.version = fila["version"]
                self.estado = fila["estado"]

            # ───────────────────────────────────────────────────────────
            # Elemento:           Paso 5: commit y return True, None
            # Comentario técnico: Confirma los cambios y responde que todo salió bien.
            # Función técnica:    Volver permanente el cambio de estado.
            # Rol arquitectónico: Cierre exitoso de la transacción.
            # Diccionario:
            #   - commit: confirma los cambios de una transacción.
            #   - True: valor booleano "verdadero".
            #   - None: significa "nada", aquí "no hay código de error".
            #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - return: termina el método y entrega una respuesta a quien lo llamó.
            #   - except: bloque que se ejecuta solo si ocurrió un error dentro del try.
            #   - sqlite3: herramienta de Python para trabajar con la base de datos SQLite.
            #   - Error (sqlite3.Error): tipo de error general que avisa una falla de la base de datos.
            #   - as: le pone un nombre al error atrapado para poder usarlo.
            #   - error_bd: nombre que recibe el error atrapado; contiene la descripción de la falla.
            #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - variable: nombre que guarda un dato para usarlo después.
            #   - transacción: grupo de cambios en la información guardada que se confirman todos juntos o ninguno.
            # ───────────────────────────────────────────────────────────
            conexion.commit()
            return True, None

        except sqlite3.Error as error_bd:
            # ───────────────────────────────────────────────────────────
            # Elemento:           except sqlite3.Error
            # Comentario técnico: Atrapa cualquier error de la base de datos.
            # Función técnica:    Mostrar el error, cancelar los cambios y devolver ERROR_BD.
            # Rol arquitectónico: Manejo de errores técnicos.
            # Diccionario:
            #   - except: bloque que se ejecuta solo si hubo un error dentro del try.
            #   - rollback: cancela los cambios pendientes.
            #   - f"... {error_bd}": texto con una f delante; lo escrito entre llaves se cambia por el contenido de la variable.
            #   - # dentro de las comillas: forma parte del mensaje impreso; allí no funciona como comentario.
            #   - print: orden que escribe un texto en la consola, la ventana donde el programa muestra mensajes técnicos.
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
            #   - return: termina el método y entrega una respuesta a quien lo llamó.
            #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
            #   - ERROR_BD: código que avisa una falla al trabajar con la base de datos.
            #   - finally: bloque que se ejecuta siempre al terminar el try, haya o no error.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - variable: nombre que guarda un dato para usarlo después.
            #   - consola: ventana de texto donde el programa muestra mensajes técnicos.
            # ───────────────────────────────────────────────────────────
            print(f"# Error al cambiar estado de plantilla: {error_bd}")
            if conexion:
                conexion.rollback()
            return False, ERROR_BD

        finally:
            # ───────────────────────────────────────────────────────────
            # Elemento:           finally: conexion.close()
            # Comentario técnico: Bloque que se ejecuta siempre, haya o no error.
            # Función técnica:    Cerrar la conexión si se abrió.
            # Rol arquitectónico: Cierre seguro de recursos.
            # Diccionario:
            #   - finally: "al final, pase lo que pase".
            #   - close(): cierra la conexión con la base de datos.
            #   - if conexion: una conexión abierta cuenta como verdadero; None cuenta como falso.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            # ───────────────────────────────────────────────────────────
            if conexion:
                conexion.close()

    # ───────────────────────────────────────────────────────────
    # Elemento:           Método listar
    # Comentario técnico: Trae la lista de plantillas del catálogo, con filtros opcionales por nombre, categoría y estado.
    # Función técnica:    Devuelve las plantillas ordenadas de la más nueva a la más antigua, sin incluir el archivo Word (RN12, RN15, RN19, RN20).
    # Rol arquitectónico: Servicio que alimenta la pantalla del catálogo (resultado Tipo C).
    # Diccionario:
    #   - @staticmethod: marca que indica que este método se puede usar sin crear antes una plantilla; por eso no lleva self.
    #   - Tipo C: respuesta en forma de tupla (booleano, lista de resultados o código de error).
    #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
    #   - filtro: condición que deja pasar solo lo que cumple, como buscar solo las plantillas de "Salud".
    #   - LIKE: palabra SQL para buscar textos que contengan una parte, como "contra" dentro de "Contrato".
    #   - comodín: símbolo especial de LIKE. % significa "cualquier cantidad de caracteres" y _ significa "un solo carácter cualquiera".
    #   - ESCAPE: indica qué símbolo se antepone a un comodín para que se tome como un símbolo normal.
    #   - ORDER BY: orden SQL que ordena los resultados.
    #   - fetchall: trae todas las filas de la respuesta.
    #   - try / except / finally: try contiene instrucciones que pueden fallar; except se ejecuta si ocurre el error indicado, y así el programa no se detiene; finally se ejecuta siempre al terminar, haya o no error.
    #   - f-string: texto con una f delante que permite meter variables entre llaves.
    #   - nombre="", categoria="", estado="": valores por defecto; si no se envía un filtro, llega un texto vacío.
    #   - def: palabra que crea un método; le siguen su nombre, los datos que recibe entre paréntesis y dos puntos.
    #   - listar: método que entrega el catálogo con filtros opcionales.
    #   - RN12: regla de negocio (norma que el sistema debe cumplir) número 12. Al ingresar al módulo, el listado debe mostrar todas las plantillas registradas, sin importar su estado.
    #   - RN15: regla de negocio (norma que el sistema debe cumplir) número 15. Las plantillas se ordenan de la más recientemente registrada a la más antigua.
    #   - RN19: regla de negocio (norma que el sistema debe cumplir) número 19. Los filtros se combinan: solo se muestran las plantillas que cumplan todos los criterios indicados. Un filtro vacío, "Todas" o "Todos" no restringe.
    #   - RN20: regla de negocio (norma que el sistema debe cumplir) número 20. El filtro Nombre encuentra las plantillas cuyo nombre contenga el texto escrito en cualquier posición. No se distinguen mayúsculas de minúsculas en letras sin tilde; en letras con tilde sí se distinguen: "Educación" y "EDUCACIÓN" se consideran diferentes. Los espacios al inicio y al final se ignoran.
    #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
    #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
    #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
    #   - método: acción con nombre que sabe realizar un elemento del programa.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - catálogo: conjunto de plantillas que el sistema administra y muestra.
    #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
    # ───────────────────────────────────────────────────────────
    @staticmethod
    def listar(nombre="", categoria="", estado=""):
        # ───────────────────────────────────────────────────────────
        # Elemento:           from database.conexion import obtener_conexion
        # Comentario técnico: Trae, solo cuando se necesita, la función que abre la conexión con la base de datos.
        # Función técnica:    Evitar un "círculo" en el que dos archivos se piden cosas el uno al otro.
        # Rol arquitectónico: Unión entre el Modelo y la base de datos.
        # Diccionario:
        #   - importación local: traer una herramienta dentro de un método.
        #   - conexión: canal abierto para hablar con la base de datos.
        #   - from: indica de qué archivo se va a traer una pieza.
        #   - database.conexion: archivo conexion.py que está en la carpeta database.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
        #   - import: trae al programa una pieza ya escrita para poder usarla.
        #   - obtener_conexion: función que abre la conexión con la base de datos.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - capa Modelo: parte del programa que maneja los datos y las reglas del negocio.
        # ───────────────────────────────────────────────────────────
        from database.conexion import obtener_conexion

        # ───────────────────────────────────────────────────────────
        # Elemento:           conexion = None
        # Comentario técnico: Crea la variable de conexión sin valor, es decir, todavía sin conexión.
        # Función técnica:    Permitir que finally pregunte si hay una conexión que cerrar.
        # Rol arquitectónico: Apoyo para cerrar bien los recursos.
        # Diccionario:
        #   - variable: nombre que guarda un dato para usarlo después.
        #   - None: significa "nada".
        #   - try: abre una zona vigilada; si allí ocurre un error, Python salta al bloque except o finally.
        #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
        # ───────────────────────────────────────────────────────────
        conexion = None
        try:
            # ───────────────────────────────────────────────────────────
            # Elemento:           conexion y cursor
            # Comentario técnico: Abre la conexión con la base de datos y crea el cursor.
            # Función técnica:    Dejar listo el canal para enviar la consulta.
            # Rol arquitectónico: Acceso a la base de datos.
            # Diccionario:
            #   - cursor: objeto que envía las órdenes SQL y recibe las respuestas.
            #   - conexion: variable que guarda el canal abierto con la base de datos; vale None si no se ha abierto.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - obtener_conexion: función que abre la conexión con la base de datos.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - consulta: pedido escrito que se envía al sistema que guarda la información, casi siempre para leer datos.
            #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - variable: nombre que guarda un dato para usarlo después.
            # ───────────────────────────────────────────────────────────
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            # ───────────────────────────────────────────────────────────
            # Elemento:           sql, condiciones y parametros
            # Comentario técnico: Crea la consulta base y dos listas vacías para ir agregando los filtros.
            # Función técnica:    Pedir 8 columnas y dejar fuera archivo_word por seguridad (decisión D-5).
            # Rol arquitectónico: Punto de partida para armar la consulta paso a paso.
            # Diccionario:
            #   - lista: colección ordenada de valores entre corchetes. Se le pueden agregar elementos.
            #   - []: lista vacía.
            #   - D-5: decisión de diseño número 5: no mostrar el archivo Word en el listado.
            #   - sql: variable con el texto de la orden SQL que se va armando.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - SELECT: orden SQL que lee datos; después se escriben las columnas que se quieren obtener.
            #   - FROM: parte de la orden SQL que indica de qué tabla salen los datos.
            #   - condiciones: lista con las condiciones de búsqueda que se usarán.
            #   - parametros: lista con los datos que reemplazan cada "?", en el mismo orden.
            #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
            #   - columna: cada encabezado de un cuadro de información, como nombre o precio.
            #   - consulta: pedido escrito que se envía al sistema que guarda la información, casi siempre para leer datos.
            #   - variable: nombre que guarda un dato para usarlo después.
            # ───────────────────────────────────────────────────────────
            sql = "SELECT id, portada, nombre, version, categoria, precio, estado, fecha_registro FROM plantillas"
            condiciones = []
            parametros = []

            # ───────────────────────────────────────────────────────────
            # Elemento:           Filtro 1: nombre con LIKE
            # Comentario técnico: Si el usuario escribió algo en el nombre, agrega la condición de buscar ese texto en cualquier parte del nombre.
            # Función técnica:    Buscar coincidencias parciales y tratar \, % y _ como símbolos normales, no como comodines (RN20).
            # Rol arquitectónico: Filtro de búsqueda del catálogo.
            # Diccionario:
            #   - append: agrega un elemento al final de una lista.
            #   - replace: cambia una parte de un texto por otra.
            #   - %texto%: busca "texto" en cualquier parte, con cualquier cosa antes y después.
            #   - f-string: texto con una f delante que permite meter variables entre llaves.
            #   - len(nombre_limpio) > 0: pregunta "¿el texto tiene al menos un carácter?".
            #   - A if condición else B: elige A si la condición es verdadera y B si es falsa.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - nombre: texto del filtro por nombre recibido por listar; si está vacío no se filtra por él.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - strip: acción que entrega el texto sin los espacios del inicio y del final.
            #   - is: pregunta si dos nombres señalan exactamente al mismo objeto; en este archivo se usa para preguntar si un dato es None.
            #   - not: invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
            #   - None: valor que significa "nada" o "sin valor".
            #   - RN20: regla de negocio (norma que el sistema debe cumplir) número 20. El filtro Nombre encuentra las plantillas cuyo nombre contenga el texto escrito en cualquier posición. No se distinguen mayúsculas de minúsculas en letras sin tilde; en letras con tilde sí se distinguen: "Educación" y "EDUCACIÓN" se consideran diferentes. Los espacios al inicio y al final se ignoran.
            #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - variable: nombre que guarda un dato para usarlo después.
            #   - comodín: símbolo de búsqueda que representa otros: % cualquier cantidad de símbolos y _ uno solo.
            #   - catálogo: conjunto de plantillas que el sistema administra y muestra.
            #   - carácter: una letra, número, símbolo o espacio dentro de un texto.
            # ───────────────────────────────────────────────────────────
            nombre_limpio = nombre.strip() if nombre is not None else ""
            if len(nombre_limpio) > 0:
                # ───────────────────────────────────────────────────────────
                # Elemento:           condiciones.append("nombre LIKE ? ESCAPE '\\'")
                # Comentario técnico: Anota en la lista la condición de búsqueda por nombre.
                # Función técnica:    Indicar a SQLite que la barra invertida anula el efecto de un comodín.
                # Rol arquitectónico: Primera condición posible de la consulta.
                # Diccionario:
                #   - barra invertida (\): símbolo que en Python y en este SQL cambia la forma de leer lo que sigue.
                #   - '\\': en el código Python se escriben dos barras para que el texto contenga una sola.
                #   - comillas simples dentro de dobles: las dobles marcan el texto de Python; las simples, el texto de SQL.
                #   - condiciones: lista con las condiciones de búsqueda que se usarán.
                #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
                #   - append: agrega un elemento al final de una lista.
                #   - LIKE: comparación SQL que busca un texto según un modelo; con % encuentra coincidencias parciales.
                #   - ESCAPE: indica el símbolo que, antepuesto a % o _, hace que se tomen como símbolos normales.
                #   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
                #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
                #   - consulta: pedido escrito que se envía al sistema que guarda la información, casi siempre para leer datos.
                #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
                #   - comodín: símbolo de búsqueda que representa otros: % cualquier cantidad de símbolos y _ uno solo.
                # ───────────────────────────────────────────────────────────
                condiciones.append("nombre LIKE ? ESCAPE '\\'")
                # ───────────────────────────────────────────────────────────
                # Elemento:           nombre_escapado = ...replace(...).replace(...).replace(...)
                # Comentario técnico: Antepone una barra invertida a tres símbolos especiales del texto buscado.
                # Función técnica:    Lograr que al buscar "50%" el signo % se tome como símbolo normal y no como comodín.
                # Rol arquitectónico: Preparación segura del texto antes de la consulta (RN20).
                # Diccionario:
                #   - replace(a, b): entrega un texto nuevo en el que cada "a" se cambia por "b".
                #   - encadenar: cada replace trabaja sobre el resultado del anterior, de izquierda a derecha.
                #   - "\\" y "\\\\": en el código, dos barras representan una real y cuatro representan dos.
                #   - "\\%" y "\\_": representan una barra seguida del signo % o del guion bajo.
                #   - orden: la barra se reemplaza primero; al final dañaría las barras recién agregadas.
                #   - f"%{nombre_escapado}%": en la línea siguiente rodea el texto con % para buscarlo en cualquier parte.
                #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
                #   - nombre_limpio: variable con el nombre sin espacios en los extremos.
                #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
                #   - parametros: lista con los datos que reemplazan cada "?", en el mismo orden.
                #   - append: agrega un elemento al final de una lista.
                #   - RN20: regla de negocio (norma que el sistema debe cumplir) número 20. El filtro Nombre encuentra las plantillas cuyo nombre contenga el texto escrito en cualquier posición. No se distinguen mayúsculas de minúsculas en letras sin tilde; en letras con tilde sí se distinguen: "Educación" y "EDUCACIÓN" se consideran diferentes. Los espacios al inicio y al final se ignoran.
                #   - consulta: pedido escrito que se envía al sistema que guarda la información, casi siempre para leer datos.
                #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
                #   - variable: nombre que guarda un dato para usarlo después.
                #   - comodín: símbolo de búsqueda que representa otros: % cualquier cantidad de símbolos y _ uno solo.
                # ───────────────────────────────────────────────────────────
                nombre_escapado = nombre_limpio.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
                parametros.append(f"%{nombre_escapado}%")

            # ───────────────────────────────────────────────────────────
            # Elemento:           Filtro 2: categoría
            # Comentario técnico: Agrega la condición solo si la categoría es una de las permitidas.
            # Función técnica:    Si llega algo como "Todas" o un valor inválido, no se filtra por categoría (RN19).
            # Rol arquitectónico: Filtro de clasificación del catálogo.
            # Diccionario:
            #   - in: pregunta "¿este valor está dentro de este grupo?".
            #   - CATEGORIAS_VALIDAS: tupla con las seis categorías autorizadas.
            #   - append: agrega un elemento al final de una lista.
            #   - "= ?" dentro del texto SQL: compara si la columna es igual al dato; no guarda nada.
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - categoria: texto del filtro por categoría recibido por listar; si está vacío no se filtra por él.
            #   - condiciones: lista con las condiciones de búsqueda que se usarán.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - parametros: lista con los datos que reemplazan cada "?", en el mismo orden.
            #   - RN19: regla de negocio (norma que el sistema debe cumplir) número 19. Los filtros se combinan: solo se muestran las plantillas que cumplan todos los criterios indicados. Un filtro vacío, "Todas" o "Todos" no restringe.
            #   - columna: cada encabezado de un cuadro de información, como nombre o precio.
            #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
            #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
            #   - catálogo: conjunto de plantillas que el sistema administra y muestra.
            # ───────────────────────────────────────────────────────────
            if categoria in CATEGORIAS_VALIDAS:
                condiciones.append("categoria = ?")
                parametros.append(categoria)

            # ───────────────────────────────────────────────────────────
            # Elemento:           Filtro 3: estado
            # Comentario técnico: Agrega la condición solo si el estado es ACTIVO o INACTIVO.
            # Función técnica:    Si llega otro valor, no se filtra por estado (RN19).
            # Rol arquitectónico: Filtro de estado del catálogo.
            # Diccionario:
            #   - ESTADOS_VALIDOS: tupla con "ACTIVO" e "INACTIVO".
            #   - append: agrega un elemento al final de una lista.
            #   - "= ?" dentro del texto SQL: compara si la columna es igual al dato; no guarda nada.
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - estado: texto del filtro por estado recibido por listar; si está vacío no se filtra por él.
            #   - in: en una condición pregunta si un valor está dentro de un grupo; en un for indica de dónde se toman los elementos.
            #   - condiciones: lista con las condiciones de búsqueda que se usarán.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - parametros: lista con los datos que reemplazan cada "?", en el mismo orden.
            #   - RN19: regla de negocio (norma que el sistema debe cumplir) número 19. Los filtros se combinan: solo se muestran las plantillas que cumplan todos los criterios indicados. Un filtro vacío, "Todas" o "Todos" no restringe.
            #   - columna: cada encabezado de un cuadro de información, como nombre o precio.
            #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
            #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
            #   - catálogo: conjunto de plantillas que el sistema administra y muestra.
            # ───────────────────────────────────────────────────────────
            if estado in ESTADOS_VALIDOS:
                condiciones.append("estado = ?")
                parametros.append(estado)

            # ───────────────────────────────────────────────────────────
            # Elemento:           Armado de la cláusula WHERE
            # Comentario técnico: Si hay filtros, los une con AND y los pega al final de la consulta.
            # Función técnica:    Combinar todos los filtros activos en una sola consulta.
            # Rol arquitectónico: Armado dinámico de SQL con datos enviados de forma segura.
            # Diccionario:
            #   - WHERE: parte de la orden SQL que filtra filas.
            #   - AND: palabra SQL que significa "y": deben cumplirse todas las condiciones.
            #   - " AND ".join(lista): une los elementos de una lista poniendo " AND " entre ellos.
            #   - +=: agrega texto al final de una variable que ya tiene texto.
            #   - if condiciones: una lista con elementos cuenta como verdadero; una lista vacía, como falso.
            #   - sql: variable con el texto de la orden SQL que se va armando.
            #   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
            #   - consulta: pedido escrito que se envía al sistema que guarda la información, casi siempre para leer datos.
            #   - variable: nombre que guarda un dato para usarlo después.
            # ───────────────────────────────────────────────────────────
            if condiciones:
                sql += " WHERE " + " AND ".join(condiciones)

            # ───────────────────────────────────────────────────────────
            # Elemento:           ORDER BY fecha_registro DESC, id DESC
            # Comentario técnico: Agrega el orden de los resultados.
            # Función técnica:    Mostrar primero las plantillas más recientes; si hay empate de fecha, gana el id más alto (RN15).
            # Rol arquitectónico: Orden del catálogo.
            # Diccionario:
            #   - ORDER BY: indica por cuál columna ordenar.
            #   - DESC: orden descendente, de mayor a menor (lo más nuevo primero).
            #   - sql: variable con el texto de la orden SQL que se va armando.
            #   - +=: agrega el valor de la derecha al final de lo que ya tiene la variable.
            #   - RN15: regla de negocio (norma que el sistema debe cumplir) número 15. Las plantillas se ordenan de la más recientemente registrada a la más antigua.
            #   - columna: cada encabezado de un cuadro de información, como nombre o precio.
            #   - variable: nombre que guarda un dato para usarlo después.
            #   - catálogo: conjunto de plantillas que el sistema administra y muestra.
            # ───────────────────────────────────────────────────────────
            sql += " ORDER BY fecha_registro DESC, id DESC"

            # ───────────────────────────────────────────────────────────
            # Elemento:           cursor.execute(sql, tuple(parametros)) y fetchall
            # Comentario técnico: Envía la consulta con los datos de los filtros y trae todas las filas que respondió.
            # Función técnica:    Obtener las plantillas que cumplen los filtros.
            # Rol arquitectónico: Lectura principal de la operación.
            # Diccionario:
            #   - tuple(): convierte una lista en tupla.
            #   - fetchall: trae todas las filas de la respuesta.
            #   - fila: un registro (renglón) de la tabla.
            #   - execute(consulta, datos): método del cursor que envía la orden SQL junto con sus datos.
            #   - cursor: objeto que envía las órdenes SQL a la base de datos y recibe sus respuestas.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - sql: variable con el texto de la orden SQL que se va armando.
            #   - parametros: lista con los datos que reemplazan cada "?", en el mismo orden.
            #   - filas: lista con todos los registros devueltos por la consulta.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
            #   - registro: datos guardados de un solo elemento.
            #   - tupla: grupo ordenado de valores separados por comas, casi siempre entre paréntesis, que no se puede modificar después de creado.
            #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - objeto: elemento concreto creado a partir de un molde del programa, como una plantilla determinada.
            #   - variable: nombre que guarda un dato para usarlo después.
            # ───────────────────────────────────────────────────────────
            cursor.execute(sql, tuple(parametros))
            filas = cursor.fetchall()

            # ───────────────────────────────────────────────────────────
            # Elemento:           Conversión de filas a diccionarios
            # Comentario técnico: Recorre cada fila y arma un diccionario con sus datos.
            # Función técnica:    Entregar datos sencillos que el Controlador y la pantalla puedan usar sin conocer SQLite.
            # Rol arquitectónico: Traduce la respuesta de la base de datos a un formato estándar.
            # Diccionario:
            #   - for ... in: ciclo que repite lo de adentro una vez por cada elemento.
            #   - diccionario: colección de pares "clave: valor". Ejemplo: {"nombre": "Contrato", "precio": 5000}.
            #   - fila["nombre"]: busca el dato de la columna "nombre" dentro de la fila.
            #   - []: crea una lista vacía donde se guardarán los resultados.
            #   - append({...}): agrega al final de la lista un diccionario escrito entre llaves.
            #   - "id": fila["id"]: a la izquierda va la clave y a la derecha el dato que se guarda.
            #   - lista_resultado: lista que se entrega con un diccionario por cada plantilla.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - filas: lista con todos los registros devueltos por la consulta.
            #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - columna: cada encabezado de un cuadro de información, como nombre o precio.
            #   - consulta: pedido escrito que se envía al sistema que guarda la información, casi siempre para leer datos.
            #   - registro: datos guardados de un solo elemento.
            #   - clave: etiqueta con la que se busca un dato.
            #   - lista: grupo ordenado de valores que sí se puede modificar; en Python se escribe entre corchetes.
            #   - Controlador: parte del programa que recibe lo que hace el usuario y decide qué hacer.
            #   - ciclo: repetición de unas instrucciones.
            # ───────────────────────────────────────────────────────────
            lista_resultado = []
            for fila in filas:
                lista_resultado.append({
                    "id": fila["id"],
                    "portada": fila["portada"],
                    "nombre": fila["nombre"],
                    "version": fila["version"],
                    "categoria": fila["categoria"],
                    "precio": fila["precio"],
                    "estado": fila["estado"],
                    "fecha_registro": fila["fecha_registro"],
                })

            # ───────────────────────────────────────────────────────────
            # Elemento:           return True, lista_resultado
            # Comentario técnico: Respuesta con la lista de plantillas, que puede estar vacía.
            # Función técnica:    Entregar el catálogo filtrado al Controlador.
            # Rol arquitectónico: Respuesta de éxito (Tipo C).
            # Diccionario:
            #   - True: valor booleano "verdadero".
            #   - lista vacía: resultado válido cuando ninguna plantilla cumple los filtros.
            #   - return: termina el método y entrega una respuesta a quien lo llamó.
            #   - lista_resultado: lista que se entrega con un diccionario por cada plantilla.
            #   - except: bloque que se ejecuta solo si ocurrió un error dentro del try.
            #   - sqlite3: herramienta de Python para trabajar con la base de datos SQLite.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - Error (sqlite3.Error): tipo de error general que avisa una falla de la base de datos.
            #   - as: le pone un nombre al error atrapado para poder usarlo.
            #   - error_bd: nombre que recibe el error atrapado; contiene la descripción de la falla.
            #   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - diccionario: colección de pares formados por una etiqueta y el dato que le corresponde.
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - Controlador: parte del programa que recibe lo que hace el usuario y decide qué hacer.
            #   - catálogo: conjunto de plantillas que el sistema administra y muestra.
            #   - Tipo C: forma de respuesta con dos valores: True o False, y un resultado: None, una palabra especial o, en listar, las plantillas encontradas.
            # ───────────────────────────────────────────────────────────
            return True, lista_resultado

        except sqlite3.Error as error_bd:
            # ───────────────────────────────────────────────────────────
            # Elemento:           except sqlite3.Error
            # Comentario técnico: Atrapa cualquier error de la base de datos.
            # Función técnica:    Mostrar el error en la consola y devolver ERROR_BD.
            # Rol arquitectónico: Manejo de errores técnicos.
            # Diccionario:
            #   - except: bloque que se ejecuta solo si hubo un error dentro del try.
            #   - print: orden que escribe un texto en la consola, la ventana donde el programa muestra mensajes técnicos.
            #   - f"... {error_bd}": texto con una f delante; lo escrito entre llaves se cambia por el contenido de la variable.
            #   - # dentro de las comillas: forma parte del mensaje impreso; allí no funciona como comentario.
            #   - return: termina el método y entrega una respuesta a quien lo llamó.
            #   - False: valor booleano "falso"; aquí indica que la revisión o la operación no salió bien.
            #   - ERROR_BD: código que avisa una falla al trabajar con la base de datos.
            #   - finally: bloque que se ejecuta siempre al terminar el try, haya o no error.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            #   - booleano: valor que solo puede ser True (verdadero) o False (falso).
            #   - método: acción con nombre que sabe realizar un elemento del programa.
            #   - variable: nombre que guarda un dato para usarlo después.
            #   - consola: ventana de texto donde el programa muestra mensajes técnicos.
            # ───────────────────────────────────────────────────────────
            print(f"# Error al listar plantillas: {error_bd}")
            return False, ERROR_BD

        finally:
            # ───────────────────────────────────────────────────────────
            # Elemento:           finally: conexion.close()
            # Comentario técnico: Bloque que se ejecuta siempre, haya o no error.
            # Función técnica:    Cerrar la conexión si se abrió.
            # Rol arquitectónico: Cierre seguro de recursos.
            # Diccionario:
            #   - finally: "al final, pase lo que pase".
            #   - close(): cierra la conexión con la base de datos.
            #   - if conexion: una conexión abierta cuenta como verdadero; None cuenta como falso.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
            # ───────────────────────────────────────────────────────────
            if conexion:
                conexion.close()


    # >>> INICIO ADENDO INCREMENTO 5 — CU-05 Página Principal (listar plantillas activas)

    # ───────────────────────────────────────────────────────────
    # Elemento:           @staticmethod def listar_activas(nombre="", categoria="")
    # Comentario técnico: Método de clase que consulta únicamente las plantillas en estado ACTIVO para la Página Principal, filtrando por nombre y categoría oficial.
    # Función técnica:    Cumplir RN05 (solo estado ACTIVO), RN06 (incluir descripción y demás datos de tarjeta), RN08 (orden de la más reciente a la más antigua), RN13 (coincidencia parcial en nombre ignorando espacios extremos y respetando tildes) y RN14 (validar categoría contra las 6 oficiales; si no pertenece, tratar como "Todas").
    # Rol arquitectónico: Operación de consulta pública del Modelo Plantilla; conecta el catálogo gestionado en CU-04 con la Página Principal sin exponer plantillas inactivas ni usar código de Flask.
    # Diccionario:
    #   - @staticmethod: marca que permite llamar al método desde la clase (Plantilla.listar_activas()) sin crear antes un objeto.
    #   - def: palabra de Python que define un método o función.
    #   - nombre: texto opcional para buscar coincidencia parcial dentro del nombre de cada plantilla activa.
    #   - categoria: texto opcional con la categoría oficial seleccionada; si no está en CATEGORIAS_VALIDAS se ignora (equivale a "Todas").
    #   - ACTIVO: único estado permitido para mostrar plantillas al público en la Página Principal (RN05).
    #   - SQL parametrizado (?): consulta que envía los datos separados de la orden SQL para evitar inyección de código.
    #   - LIKE ... ESCAPE '\\': búsqueda parcial de texto en SQLite; no distingue mayúsculas en letras sin tilde y sí las distingue en letras con tilde (RN13).
    #   - ORDER BY fecha_registro DESC, id DESC: ordena las plantillas de la más recientemente registrada a la más antigua (RN08).
    #   - ERROR_BD: constante del Modelo que informa una falla técnica en la base de datos.
    # ───────────────────────────────────────────────────────────
    @staticmethod
    def listar_activas(nombre="", categoria=""):
        from database.conexion import obtener_conexion
        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            # ───────────────────────────────────────────────────────────
            # Elemento:           Consulta SQL base con filtro fijo estado = 'ACTIVO'
            # Comentario técnico: Selecciona únicamente las columnas públicas necesarias para cada tarjeta de la Página Principal, restringiendo siempre a plantillas activas.
            # Función técnica:    Garantizar desde la base de datos que ninguna plantilla INACTIVA se exponga al público (RN05) y traer la descripción requerida en la tarjeta (RN06).
            # Rol arquitectónico: Regla de integridad y seguridad en la capa Modelo.
            # Diccionario:
            #   - SELECT: orden SQL para leer columnas específicas de una tabla.
            #   - WHERE estado = 'ACTIVO': condición fija que excluye siempre las plantillas inactivas.
            #   - condiciones: lista donde se acumulan los filtros opcionales que se unirán con AND.
            #   - parametros: lista con los valores que reemplazarán cada signo ? de forma segura.
            # ───────────────────────────────────────────────────────────
            sql = (
                "SELECT id, portada, nombre, version, descripcion, categoria, precio, fecha_registro "
                "FROM plantillas"
            )
            # ───────────────────────────────────────────────────────────
            # Elemento:           condiciones = ["estado = 'ACTIVO'"] y parametros = []
            # Comentario técnico: "condiciones" guarda la lista de filtros SQL iniciando con el texto fijo "estado = 'ACTIVO'"; "parametros" guarda la lista vacía de valores para los signos "?".
            # Función técnica:    Asegurar que la consulta siempre filtre únicamente plantillas activas antes de agregar cualquier filtro opcional del usuario (RN05).
            # Rol arquitectónico: Base de construcción segura de consultas dinámicas en la capa Modelo.
            # Diccionario:
            #   - lista ([]): colección ordenada de elementos que puede crecer con append().
            #   - estado = 'ACTIVO': condición SQL fija que impide exponer plantillas inactivas.
            #   - parametros: lista de datos que SQLite inserta de forma segura en cada "?".
            # ───────────────────────────────────────────────────────────
            condiciones = ["estado = 'ACTIVO'"]
            parametros = []

            # ───────────────────────────────────────────────────────────
            # Elemento:           nombre_limpio = nombre.strip() if nombre is not None else ""
            # Comentario técnico: "nombre.strip()" quita espacios al inicio y al final; "if nombre is not None else ''" evita errores si llega un valor vacío (None).
            # Función técnica:    Ignorar espacios accidentales al inicio y al final del texto digitado en la barra de búsqueda (RN13, RNF13).
            # Rol arquitectónico: Normalización de entrada antes de armar la consulta SQL en el Modelo.
            # Diccionario:
            #   - strip(): método de texto que elimina espacios sobrantes en ambos extremos.
            #   - None: valor de Python que representa ausencia de dato.
            # ───────────────────────────────────────────────────────────
            nombre_limpio = nombre.strip() if nombre is not None else ""

            # ───────────────────────────────────────────────────────────
            # Elemento:           if len(nombre_limpio) > 0: condiciones.append("nombre LIKE ? ESCAPE '\\'")
            # Comentario técnico: "len(nombre_limpio) > 0" comprueba si quedó texto; "append" agrega el filtro LIKE con carácter de escape "\" y guarda "%texto%" en "parametros".
            # Función técnica:    Buscar coincidencia parcial en cualquier posición del nombre sin distinguir mayúsculas en letras sin tilde y respetando mayúsculas en letras con tilde (RN13).
            # Rol arquitectónico: Filtro seguro por nombre en la capa Modelo.
            # Diccionario:
            #   - len(): devuelve la cantidad de caracteres de un texto.
            #   - LIKE: operador SQL que busca un patrón dentro de un texto.
            #   - ESCAPE '\\': indica que la barra invertida protege los símbolos "%" y "_" para que se busquen como letras normales.
            # ───────────────────────────────────────────────────────────
            if len(nombre_limpio) > 0:
                condiciones.append("nombre LIKE ? ESCAPE '\\'")
                nombre_escapado = (
                    nombre_limpio
                    .replace("\\", "\\\\")
                    .replace("%", "\\%")
                    .replace("_", "\\_")
                )
                parametros.append(f"%{nombre_escapado}%")

            # ───────────────────────────────────────────────────────────
            # Elemento:           if categoria in CATEGORIAS_VALIDAS: condiciones.append("categoria = ?")
            # Comentario técnico: "in" verifica si "categoria" está dentro de la lista cerrada CATEGORIAS_VALIDAS; si sí, agrega "categoria = ?" y su valor.
            # Función técnica:    Aplicar el filtro de categoría solo cuando corresponde a una de las 6 categorías oficiales; cualquier otro valor se ignora como "Todas" (RN14, paso 24.1).
            # Rol arquitectónico: Validación en servidor de la lista cerrada de categorías.
            # Diccionario:
            #   - in: operador de Python que comprueba si un valor pertenece a una lista.
            #   - CATEGORIAS_VALIDAS: constante del Modelo con las 6 categorías oficiales de Legalis.
            # ───────────────────────────────────────────────────────────
            if categoria in CATEGORIAS_VALIDAS:
                condiciones.append("categoria = ?")
                parametros.append(categoria)

            # ───────────────────────────────────────────────────────────
            # Elemento:           sql += " WHERE " + " AND ".join(condiciones) y sql += " ORDER BY fecha_registro DESC, id DESC"
            # Comentario técnico: "AND".join(condiciones) une todos los filtros con la palabra AND; "ORDER BY ... DESC" ordena de mayor a menor.
            # Función técnica:    Combinar estado ACTIVO, nombre y categoría en una sola consulta SQL y ordenar las plantillas de la más reciente a la más antigua (RN08, RN13, RN14).
            # Rol arquitectónico: Ensamblaje final de la consulta parametrizada en el Modelo.
            # Diccionario:
            #   - join(): une varios textos de una lista poniendo un separador entre ellos.
            #   - WHERE: cláusula SQL que indica qué filas cumplen las condiciones.
            #   - ORDER BY ... DESC: orden descendente (lo más reciente aparece primero).
            # ───────────────────────────────────────────────────────────
            sql += " WHERE " + " AND ".join(condiciones)
            sql += " ORDER BY fecha_registro DESC, id DESC"

            # ───────────────────────────────────────────────────────────
            # Elemento:           cursor.execute(sql, tuple(parametros)) y filas = cursor.fetchall()
            # Comentario técnico: "cursor.execute" envía la consulta SQL y la tupla de parámetros a SQLite; "fetchall()" trae todas las filas encontradas.
            # Función técnica:    Ejecutar la consulta parametrizada sin límite ni paginación y recuperar los registros activos coincidentes (RN05, RNF05).
            # Rol arquitectónico: Ejecución de lectura segura contra la base de datos SQLite.
            # Diccionario:
            #   - cursor: objeto que ejecuta órdenes SQL y recorre los resultados.
            #   - tuple(): convierte una lista en tupla (colección inmutable requerida por sqlite3).
            #   - fetchall(): devuelve todas las filas obtenidas por el SELECT.
            # ───────────────────────────────────────────────────────────
            cursor.execute(sql, tuple(parametros))
            filas = cursor.fetchall()

            # ───────────────────────────────────────────────────────────
            # Elemento:           for fila in filas: lista_resultado.append({...}) y return True, lista_resultado
            # Comentario técnico: Recorre cada fila recuperada y la convierte en un diccionario con las 8 columnas públicas de la tarjeta; luego devuelve éxito (True) y la lista.
            # Función técnica:    Entregar al Controlador una estructura simple y limpia con los datos exactos de cada plantilla activa (RN06).
            # Rol arquitectónico: Transformación de salida del Modelo hacia el Controlador.
            # Diccionario:
            #   - for ... in ...: ciclo que repite un bloque por cada elemento de una colección.
            #   - diccionario ({}): estructura de pares "clave: valor".
            #   - return: finaliza el método y entrega el resultado a quien lo llamó.
            # ───────────────────────────────────────────────────────────
            lista_resultado = []
            for fila in filas:
                lista_resultado.append({
                    "id": fila["id"],
                    "portada": fila["portada"],
                    "nombre": fila["nombre"],
                    "version": fila["version"],
                    "descripcion": fila["descripcion"],
                    "categoria": fila["categoria"],
                    "precio": fila["precio"],
                    "fecha_registro": fila["fecha_registro"],
                })

            return True, lista_resultado

        except sqlite3.Error as error_bd:
            print(f"# Error al listar plantillas activas: {error_bd}")
            return False, ERROR_BD

        finally:
            if conexion:
                conexion.close()

    # <<< FIN ADENDO INCREMENTO 5

    # >>> INICIO ADENDO INCREMENTO 5 (PARTE 2) — CU-05 Iniciar compra (RN16, RN17)

    # ───────────────────────────────────────────────────────────
    # Elemento:           @staticmethod def verificar_disponibilidad_compra(id_plantilla)
    # Comentario técnico: Comprueba en la base de datos que la plantilla solicitada exista y conserve el estado ACTIVO antes de abrir el módulo de compra.
    # Función técnica:    Cumplir RN16 (existencia en BD) y RN17 (estado ACTIVO vigente) directamente en la capa Modelo.
    # Rol arquitectónico: Validación de disponibilidad de compra en el Modelo Plantilla; nunca depende de datos del navegador ni importa Flask.
    # Diccionario:
    #   - @staticmethod: permite invocar Plantilla.verificar_disponibilidad_compra(id) sin instanciar un objeto previo.
    #   - id_plantilla: número entero identificador de la plantilla seleccionada en la tarjeta.
    #   - NO_EXISTE: constante del Modelo que indica que el registro no existe en la tabla plantillas.
    #   - INACTIVA: código interno devuelto cuando la plantilla existe pero su estado ya no es ACTIVO.
    #   - ERROR_BD: constante del Modelo que informa una falla técnica al consultar SQLite.
    # ───────────────────────────────────────────────────────────
    @staticmethod
    def verificar_disponibilidad_compra(id_plantilla):
        from database.conexion import obtener_conexion
        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            # ───────────────────────────────────────────────────────────
            # Elemento:           cursor.execute("SELECT id, estado FROM plantillas WHERE id = ?", (id_plantilla,))
            # Comentario técnico: Envía a SQLite la consulta que busca una sola plantilla por su id usando parámetro seguro "?".
            # Función técnica:    Recuperar la fila de la plantilla para comprobar su existencia y su estado actual en base de datos (RN16, RN17).
            # Rol arquitectónico: Consulta parametrizada de verificación previa a la compra en el Modelo.
            # Diccionario:
            #   - SELECT id, estado: lee únicamente el identificador y el estado de la plantilla.
            #   - WHERE id = ?: filtra por el identificador exacto recibido como parámetro.
            #   - fetchone(): devuelve la primera fila encontrada o None si no existe.
            # ───────────────────────────────────────────────────────────
            cursor.execute(
                "SELECT id, estado FROM plantillas WHERE id = ?",
                (id_plantilla,),
            )
            fila = cursor.fetchone()

            # ───────────────────────────────────────────────────────────
            # Elemento:           if fila is None: return False, NO_EXISTE / if fila["estado"] != "ACTIVO": return False, "INACTIVA"
            # Comentario técnico: Primero comprueba si la fila no existe (None); después comprueba si su columna "estado" es distinta (!=) de "ACTIVO".
            # Función técnica:    Impedir que el Controlador abra la compra sobre una plantilla eliminada o inactivada (RN16, RN17, pasos 28.1 y 29.1).
            # Rol arquitectónico: Reglas de negocio de disponibilidad de compra en la capa Modelo.
            # Diccionario:
            #   - is None: comprueba si no se encontró ningún registro.
            #   - !=: operador de comparación que significa "es distinto de".
            #   - True, None: par que confirma que la plantilla existe y sigue ACTIVO.
            # ───────────────────────────────────────────────────────────
            if fila is None:
                return False, NO_EXISTE

            if fila["estado"] != "ACTIVO":
                return False, "INACTIVA"

            return True, None

        except sqlite3.Error as error_bd:
            print(f"# Error al verificar disponibilidad de compra: {error_bd}")
            return False, ERROR_BD

        finally:
            if conexion:
                conexion.close()

    # <<< FIN ADENDO INCREMENTO 5 (PARTE 2)

    # >>> INICIO ADENDO INCREMENTO 6 — Página de Documento (consultar_plantilla_por_id)

    # ───────────────────────────────────────────────────────────
    # Elemento:           @staticmethod def consultar_plantilla_por_id(id_plantilla)
    # Comentario técnico: Método estático que consulta en la tabla plantillas una plantilla por su id, verifica existencia y estado ACTIVO, y devuelve únicamente los 7 datos públicos autorizados.
    # Función técnica:    Cumplir RN03 (consulta parametrizada y manejo de ERROR_BD), RN04 (verificar existencia), RN05 (solo estado ACTIVO) y RN07 (excluir archivo_word para mantenerlo protegido).
    # Rol arquitectónico: Consulta de lectura del Modelo Plantilla para la Página de Documento (sin dependencia de Flask).
    # Diccionario:
    #   - @staticmethod: permite llamar Plantilla.consultar_plantilla_por_id(id) sin crear un objeto previo.
    #   - id_plantilla: número entero positivo validado previamente por el Controlador (RN02).
    #   - NO_EXISTE / INACTIVA / ERROR_BD: códigos que informan al Controlador qué aviso mostrar.
    # ───────────────────────────────────────────────────────────
    @staticmethod
    def consultar_plantilla_por_id(id_plantilla):
        from database.conexion import obtener_conexion
        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            # ───────────────────────────────────────────────────────────
            # Elemento:           cursor.execute("SELECT id, portada, nombre, version, descripcion, categoria, precio, estado, fecha_registro FROM plantillas WHERE id = ?", (id_plantilla,))
            # Comentario técnico: Ejecuta una consulta SQL parametrizada (?) que selecciona únicamente las columnas públicas de la plantilla (omitiendo archivo_word) filtrando por id.
            # Función técnica:    Recuperar los datos de la plantilla desde SQLite en máximo 2 segundos sin exponer el archivo Word privado (RN03, RN07, RNF03, RNF07).
            # Rol arquitectónico: Lectura segura en la capa Modelo.
            # Diccionario:
            #   - SELECT ... FROM plantillas WHERE id = ?: trae únicamente la fila cuyo id coincide.
            #   - fetchone(): devuelve la fila encontrada o None si no existe.
            # ───────────────────────────────────────────────────────────
            cursor.execute(
                "SELECT id, portada, nombre, version, descripcion, categoria, precio, estado, fecha_registro "
                "FROM plantillas WHERE id = ?",
                (id_plantilla,),
            )
            fila = cursor.fetchone()

            # ───────────────────────────────────────────────────────────
            # Elemento:           if fila is None: return False, NO_EXISTE / if fila["estado"] != "ACTIVO": return False, "INACTIVA"
            # Comentario técnico: Comprueba primero si no se encontró registro (None) y luego si su estado es distinto (!=) de 'ACTIVO'.
            # Función técnica:    Impedir mostrar plantillas inexistentes (RN04, paso 4.1) o inactivas (RN05, paso 5.1).
            # Rol arquitectónico: Reglas de existencia y visibilidad en la capa Modelo.
            # Diccionario:
            #   - is None: verifica si la consulta no devolvió ninguna fila.
            #   - !=: operador de comparación que significa "es distinto de".
            # ───────────────────────────────────────────────────────────
            if fila is None:
                return False, NO_EXISTE

            if fila["estado"] != "ACTIVO":
                return False, "INACTIVA"

            # ───────────────────────────────────────────────────────────
            # Elemento:           return True, { ... }
            # Comentario técnico: Entrega True y un diccionario con el id y los 7 datos públicos autorizados de la plantilla activa.
            # Función técnica:    Proveer al Controlador los datos listos para formatear y mostrar en detalle.html sin exponer archivo_word (RN07).
            # Rol arquitectónico: Respuesta de éxito del Modelo hacia el Controlador.
            # Diccionario:
            #   - diccionario ({}): colección de pares "clave: valor".
            # ───────────────────────────────────────────────────────────
            return True, {
                "id": fila["id"],
                "portada": fila["portada"],
                "nombre": fila["nombre"],
                "version": fila["version"],
                "descripcion": fila["descripcion"],
                "categoria": fila["categoria"],
                "precio": fila["precio"],
                "fecha_registro": fila["fecha_registro"],
            }

        except sqlite3.Error as error_bd:
            print(f"# Error al consultar plantilla por id: {error_bd}")
            return False, ERROR_BD

        finally:
            if conexion:
                conexion.close()

    # <<< FIN ADENDO INCREMENTO 6

    # >>> INICIO ADENDO ELIMINAR PLANTILLA (RN57)
    # ───────────────────────────────────────────────────────────
    # Elemento:           TIENE_COMPRAS = "TIENE_COMPRAS"
    # Comentario técnico: Constante de clase que identifica el rechazo cuando una plantilla ya tiene registros asociados en la tabla compras.
    # Función técnica:    Permite al Controlador distinguir entre un error técnico (ERROR_BD), una plantilla inexistente (NO_EXISTE) y una plantilla protegida por compras (TIENE_COMPRAS).
    # Rol arquitectónico: Contrato de retorno entre la capa Modelo (logic/plantilla.py) y el Controlador (controllers/catalogo.py) para RN57.
    # Diccionario:        Código interno que avisa que una plantilla no puede eliminarse porque un cliente ya la compró.
    # ───────────────────────────────────────────────────────────
    TIENE_COMPRAS = "TIENE_COMPRAS"

    # ───────────────────────────────────────────────────────────
    # Elemento:           @staticmethod def tiene_compras(id_plantilla)
    # Comentario técnico: Método estático que ejecuta una consulta SQL parametrizada sobre la tabla compras buscando al menos una fila con plantilla_id igual al id recibido.
    # Función técnica:    Cuando SQLite ejecuta SELECT 1 FROM compras WHERE plantilla_id = ? LIMIT 1, devuelve (True, True) si existe alguna compra o (True, False) si está libre.
    # Rol arquitectónico: Determina en el servidor si el botón «Eliminar» puede habilitarse en gestionar_catalogo.html y valida RN57 antes de borrar.
    # Diccionario:        Consulta rápida que comprueba si algún cliente ya compró la plantilla indicada.
    # ───────────────────────────────────────────────────────────
    @staticmethod
    def tiene_compras(id_plantilla):
        from database.conexion import obtener_conexion

        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute(
                "SELECT 1 FROM compras WHERE plantilla_id = ? LIMIT 1",
                (id_plantilla,),
            )
            return True, (cursor.fetchone() is not None)
        except sqlite3.Error as error_bd:
            print(f"# Error al verificar compras de plantilla: {error_bd}")
            return False, ERROR_BD
        finally:
            if conexion:
                conexion.close()

    # ───────────────────────────────────────────────────────────
    # Elemento:           def eliminar(self)
    # Comentario técnico: Método de instancia que verifica existencia y ausencia de compras en SQLite antes de ejecutar DELETE FROM plantillas WHERE id = ?.
    # Función técnica:    Si no existen compras para self.id, borra la fila en plantillas y confirma con commit(); si ya fue comprada, rechaza devolviendo (False, TIENE_COMPRAS).
    # Rol arquitectónico: Garantiza en la capa Modelo el cumplimiento definitivo de RN57 y protege la integridad referencial con la tabla compras.
    # Diccionario:        Operación del Modelo que elimina una plantilla solo cuando ningún cliente la ha comprado.
    # ───────────────────────────────────────────────────────────
    def eliminar(self):
        from database.conexion import obtener_conexion

        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute(
                "SELECT id, nombre, version, archivo_word, portada FROM plantillas WHERE id = ?",
                (self.id,),
            )
            fila = cursor.fetchone()
            if fila is None:
                return False, NO_EXISTE

            cursor.execute(
                "SELECT 1 FROM compras WHERE plantilla_id = ? LIMIT 1",
                (self.id,),
            )
            if cursor.fetchone() is not None:
                return False, Plantilla.TIENE_COMPRAS

            self.nombre = fila["nombre"]
            self.version = fila["version"]
            self.archivo_word = fila["archivo_word"]
            self.portada = fila["portada"]

            cursor.execute("DELETE FROM plantillas WHERE id = ?", (self.id,))
            conexion.commit()
            return True, None
        except sqlite3.Error as error_bd:
            print(f"# Error al eliminar plantilla: {error_bd}")
            return False, ERROR_BD
        finally:
            if conexion:
                conexion.close()
    # <<< FIN ADENDO ELIMINAR PLANTILLA (RN57)

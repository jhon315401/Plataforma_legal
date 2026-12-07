# ═══════════════════════════════════════════════════════════
# ARCHIVO:    catalogo.py
# FUNCIÓN:    Controlador del CU-04 Gestionar catálogo (grupo de rutas catalogo)
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.1 (Incremento 4, comentado en lenguaje sencillo para aprendizaje)
# ═══════════════════════════════════════════════════════════
#
# ¿Qué hace este archivo?
# Recibe lo que el Administrador hace en la pantalla del catálogo (ver la lista,
# registrar una plantilla, editarla o activarla/desactivarla), le pide al Modelo
# (la clase Plantilla) que revise y guarde los datos, y devuelve la pantalla
# que corresponde. Es el "coordinador" entre la pantalla y la base de datos.
#
# Siglas que aparecen en los comentarios:
#   - CU: caso de uso, una tarea que el sistema permite hacer. CU-04 = Gestionar catálogo.
#   - RN: regla de negocio, una norma que el sistema debe cumplir (ejemplo: RN38 = tope del precio).
#   - FA: flujo alterno, lo que pasa cuando algo sale mal (ejemplo: FA-23 = plantilla repetida).
#   - FP: flujo principal, lo que pasa cuando todo sale bien (ejemplo: FP-01 = registro exitoso).
#   - DD-C: decisión de diseño del Controlador, una decisión que el equipo tomó y documentó.
#   - MVC: forma de organizar un programa en tres partes: Modelo (datos y reglas),
#          Vista (lo que se ve en pantalla) y Controlador (coordina las dos anteriores).
# ═══════════════════════════════════════════════════════════

# ───────────────────────────────────────────────────────────
# Elemento:           import os
# Comentario técnico: Trae la herramienta de Python para trabajar con carpetas, archivos y rutas del computador.
# Función técnica:    Permite unir rutas, crear carpetas, borrar archivos y medir el tamaño de un archivo.
# Rol arquitectónico: Dependencia del Controlador para manejar los archivos del catálogo.
# Diccionario:
#   - import: palabra de Python que significa "traer una herramienta ya hecha para usarla aquí".
#   - os: herramienta de Python para conectarse con el sistema operativo (Windows, por ejemplo).
#   - ruta: dirección de un archivo o carpeta. Ejemplo: C:\Plataforma_Legal_Ag_IA\static.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
# ───────────────────────────────────────────────────────────
import os

# ───────────────────────────────────────────────────────────
# Elemento:           import uuid
# Comentario técnico: Trae la herramienta de Python que fabrica códigos únicos.
# Función técnica:    Permite ponerle a cada archivo guardado un nombre que nunca se repite.
# Rol arquitectónico: Dependencia del Controlador para nombrar los archivos del catálogo.
# Diccionario:
#   - uuid: herramienta de Python que genera identificadores únicos. Ejemplo de resultado: 3f2a9c1e5b7d4a8f9c0e1d2b3a4f5e6d.
#   - identificador único: código que no se repite, como una cédula.
#   - import: trae al programa una pieza ya escrita para poder usarla.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
# ───────────────────────────────────────────────────────────
import uuid

# ───────────────────────────────────────────────────────────
# Elemento:           import traceback
# Comentario técnico: Trae la herramienta de Python que escribe en la consola el detalle de un error.
# Función técnica:    Permite ver exactamente en qué línea y por qué falló algo inesperado.
# Rol arquitectónico: Dependencia del Controlador para diagnosticar errores.
# Diccionario:
#   - traceback (traza): lista de los pasos que llevaron al error, de la causa hasta donde se detuvo el programa.
#   - consola: ventana de texto donde el programa muestra mensajes técnicos.
#   - error inesperado: un problema que no estaba previsto.
#   - import: trae al programa una pieza ya escrita para poder usarla.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - lista: grupo ordenado de valores que sí se puede modificar.
# ───────────────────────────────────────────────────────────
import traceback

# ───────────────────────────────────────────────────────────
# Elemento:           from flask import Blueprint, flash, make_response, redirect, render_template, request, session, url_for
# Comentario técnico: Trae ocho herramientas de Flask, el programa que convierte este proyecto en una página web.
# Función técnica:    Dar al Controlador lo necesario para recibir peticiones, mostrar pantallas, enviar avisos y redirigir.
# Rol arquitectónico: Dependencia principal de la parte web del Controlador.
# Diccionario:
#   - Flask: herramienta de Python para crear páginas web.
#   - Blueprint: "grupo de rutas" que se arma en un archivo aparte y luego se conecta a la aplicación.
#   - flash: guarda un aviso corto (éxito o error) para mostrarlo en la siguiente pantalla.
#   - make_response: convierte una pantalla ya armada en una respuesta que se puede modificar.
#   - redirect: ordena al navegador ir a otra dirección.
#   - render_template: arma una pantalla HTML combinando un molde con datos.
#   - request: contiene todo lo que el navegador envió (formulario, archivos, parámetros).
#   - session: memoria temporal de cada usuario que inició sesión.
#   - url_for: calcula la dirección web de una función, sin escribirla a mano.
#   - HTML: lenguaje con el que se escriben las páginas web.
#   - navegador: programa para ver páginas web, como Chrome.
#   - from: indica de qué archivo se va a traer una pieza.
#   - flask: herramienta de Python para crear páginas web.
#   - import: trae al programa una pieza ya escrita para poder usarla.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
#   - ruta: dirección de un archivo o dirección web que atiende el sistema.
# ───────────────────────────────────────────────────────────
from flask import Blueprint, flash, make_response, redirect, render_template, request, session, url_for

# ───────────────────────────────────────────────────────────
# Elemento:           from auxiliares_controlador import requiere_rol
# Comentario técnico: Trae la función que comprueba que haya una sesión iniciada y que el usuario tenga el rol pedido.
# Función técnica:    Proteger cada acción del catálogo para que solo la use un Administrador.
# Rol arquitectónico: Dependencia de seguridad del Controlador.
# Diccionario:
#   - auxiliares_controlador: archivo del proyecto con funciones de apoyo para los controladores.
#   - requiere_rol: función que devuelve una respuesta de rechazo si el usuario no tiene el rol, o None (nada) si sí lo tiene.
#   - rol: tipo de usuario, como ADMINISTRADOR o CLIENTE; define lo que puede hacer.
#   - sesión: el periodo en que un usuario permanece identificado en el sistema.
#   - from: indica de qué archivo se va a traer una pieza.
#   - import: trae al programa una pieza ya escrita para poder usarla.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
# ───────────────────────────────────────────────────────────
from auxiliares_controlador import requiere_rol

# ───────────────────────────────────────────────────────────
# Elemento:           from database.config import RUTA_PORTADAS, RUTA_WORD_PRIVADA
# Comentario técnico: Trae dos constantes con las rutas de las carpetas donde se guardan los archivos.
# Función técnica:    Saber en qué carpeta se guardan las portadas (públicas) y los archivos Word (privados).
# Rol arquitectónico: Une el Controlador con la configuración central del proyecto.
# Diccionario:
#   - from ... import ...: traer una pieza específica de otro archivo.
#   - constante: dato en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - RUTA_PORTADAS: carpeta static/plantillas, donde el navegador puede ver las imágenes.
#   - RUTA_WORD_PRIVADA: carpeta almacen_privado/plantillas_word, que el navegador no puede abrir directamente.
#   - database: carpeta con los archivos de la base de datos.
#   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
#   - config: archivo config.py, con las rutas del proyecto.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - navegador: programa para ver páginas web, como Chrome o Edge.
#   - base de datos: lugar organizado donde se guarda la información.
#   - ruta: dirección de un archivo o dirección web que atiende el sistema.
# ───────────────────────────────────────────────────────────
from database.config import RUTA_PORTADAS, RUTA_WORD_PRIVADA

# ───────────────────────────────────────────────────────────
# Elemento:           from logic.plantilla import Plantilla
# Comentario técnico: Trae la clase Plantilla, que es el Modelo de las plantillas legales.
# Función técnica:    Usar sus validaciones y su guardado en la base de datos desde este Controlador.
# Rol arquitectónico: Une el Controlador con el Modelo (arquitectura MVC).
# Diccionario:
#   - clase: molde para crear objetos. La clase Plantilla es el molde de una plantilla legal.
#   - objeto: una "copia real" creada a partir de un molde.
#   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
#   - from: indica de qué archivo se va a traer una pieza.
#   - logic: carpeta que contiene el Modelo.
#   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
#   - plantilla: objeto de la clase Plantilla con el que se trabaja.
#   - import: trae al programa una pieza ya escrita para poder usarla.
#   - Plantilla: clase del Modelo que representa una plantilla legal.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - base de datos: lugar organizado donde se guarda la información.
# ───────────────────────────────────────────────────────────
from logic.plantilla import Plantilla


# ───────────────────────────────────────────────────────────
# Elemento:           Blueprint catalogo_bp
# Comentario técnico: Crea el grupo de rutas del catálogo, todas con el prefijo /gestionar-catalogo.
# Función técnica:    Mantener las rutas del catálogo en este archivo y no mezcladas con las de app.py.
# Rol arquitectónico: Enrutador del Controlador: conecta cada dirección web con la función que la atiende.
# Diccionario:
#   - Blueprint: grupo de rutas que se arma en un archivo aparte y luego se conecta a la aplicación principal.
#   - catalogo_bp: variable que guarda ese grupo; "bp" significa "blueprint".
#   - 'catalogo': nombre interno del grupo; se usa en url_for('catalogo.listado').
#   - __name__: variable especial de Python con el nombre del módulo actual.
#   - url_prefix: texto que se pone al inicio de todas las direcciones del grupo. Ejemplo: /gestionar-catalogo/registrar.
#   - ruta web: dirección que se escribe en el navegador para pedir una pantalla o enviar datos.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - navegador: programa para ver páginas web, como Chrome o Edge.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
#   - variable: nombre que guarda un dato.
# ───────────────────────────────────────────────────────────
catalogo_bp = Blueprint('catalogo', __name__, url_prefix='/gestionar-catalogo')


# ───────────────────────────────────────────────────────────
# Elemento:           Constantes de mensajes del CU-04 (MSJ_FA01 a MSJ_FA28 y MSJ_FP01 a MSJ_FP03)
# Comentario técnico: Guardan los textos de error (FA) y de éxito (FP) que se le muestran al usuario.
# Función técnica:    Escribir cada mensaje una sola vez y usar siempre el mismo texto en todo el archivo.
# Rol arquitectónico: Capa de mensajes para hablar con el usuario desde el Controlador.
# Diccionario:
#   - MSJ: abreviatura de "mensaje".
#   - MSJ_FAxx: mensaje de un flujo alterno, es decir, de algo que salió mal.
#   - MSJ_FPxx: mensaje de un flujo principal, es decir, de algo que salió bien.
#   - constante: dato en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - cadena de texto: dato escrito entre comillas.
#   - {nombre}, {version}, {estado}: huecos dentro del texto que se llenan después con .format().
#   - MSJ_FA01: constante con el mensaje "No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte".
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - MSJ_FA02: constante con el mensaje "No fue posible consultar las plantillas. Intente nuevamente o comuníquese con soporte".
#   - MSJ_FA22: constante con el mensaje "Vuelva a seleccionar el archivo".
#   - MSJ_FA23: constante con el mensaje "Ya existe una plantilla con ese nombre y esa versión. Cambie el nombre o la versión".
#   - MSJ_FA24: constante con el mensaje "No fue posible guardar la plantilla. Intente nuevamente o comuníquese con soporte".
#   - MSJ_FA25: constante con el mensaje "La plantilla solicitada no existe".
#   - MSJ_FA26: constante con el mensaje "No fue posible guardar los cambios. Intente nuevamente o comuníquese con soporte".
#   - MSJ_FA27: constante con el mensaje "La plantilla solicitada no existe".
#   - MSJ_FA28: constante con el mensaje "No fue posible cambiar el estado. Intente nuevamente o comuníquese con soporte".
#   - MSJ_FP01: constante con el mensaje "Plantilla registrada correctamente".
#   - MSJ_FP02: constante con el mensaje "Plantilla actualizada correctamente".
#   - MSJ_FP03: constante con el mensaje "La plantilla {nombre} versión {version} cambió su estado a {estado}".
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - CU-04: caso de uso número 4, Gestionar catálogo.
# ───────────────────────────────────────────────────────────

# FA-01: error inesperado o falla de base de datos al abrir la edición.
MSJ_FA01 = "No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte"
# FA-02: falla de base de datos al consultar las plantillas del catálogo.
MSJ_FA02 = "No fue posible consultar las plantillas. Intente nuevamente o comuníquese con soporte"
# FA-22: aviso para volver a seleccionar los archivos cuando el formulario fue rechazado (el navegador no los conserva).
MSJ_FA22 = "Vuelva a seleccionar el archivo"
# FA-23: ya existe otra plantilla con el mismo nombre y la misma versión.
MSJ_FA23 = "Ya existe una plantilla con ese nombre y esa versión. Cambie el nombre o la versión"
# FA-24: falla de base de datos o de guardado de archivos al registrar una plantilla.
MSJ_FA24 = "No fue posible guardar la plantilla. Intente nuevamente o comuníquese con soporte"
# FA-25: la plantilla no se encontró al abrir o guardar una edición.
MSJ_FA25 = "La plantilla solicitada no existe"
# FA-26: falla de base de datos o de guardado de archivos al guardar los cambios de una edición.
MSJ_FA26 = "No fue posible guardar los cambios. Intente nuevamente o comuníquese con soporte"
# FA-27: la plantilla no se encontró al intentar cambiar su estado.
MSJ_FA27 = "La plantilla solicitada no existe"
# FA-28: falla de base de datos al intentar cambiar el estado.
MSJ_FA28 = "No fue posible cambiar el estado. Intente nuevamente o comuníquese con soporte"
# FP-01: confirmación de que la plantilla nueva quedó registrada.
MSJ_FP01 = "Plantilla registrada correctamente"
# FP-02: confirmación de que los datos de la plantilla quedaron actualizados.
MSJ_FP02 = "Plantilla actualizada correctamente"
# FP-03: confirmación del cambio de estado, con el nombre, la versión y el nuevo estado.
MSJ_FP03 = "La plantilla {nombre} versión {version} cambió su estado a {estado}"


# ───────────────────────────────────────────────────────────
# Elemento:           Función de apoyo _convertir_id
# Comentario técnico: Convierte el texto de un identificador a número entero, solo si tiene de 1 a 9 dígitos del 0 al 9.
# Función técnica:    Revisar el identificador que llega en la dirección web para que no entren valores peligrosos o rotos (DD-C3).
# Rol arquitectónico: Función auxiliar de limpieza y revisión de datos en el Controlador.
# Diccionario:
#   - función de apoyo: función pequeña que ayuda a otras; el guion bajo (_) al inicio indica "uso interno de este archivo".
#   - texto: dato escrito entre comillas, como "15".
#   - identificador (id): número que identifica a una plantilla, como una cédula.
#   - int(): convierte un texto como "15" en el número entero 15.
#   - DD-C3: decisión de diseño del Controlador número 3.
#   - inyección: ataque que consiste en enviar datos manipulados para engañar al sistema.
#   - def: palabra que crea una función; le siguen su nombre, los datos que recibe y dos puntos.
#   - _convertir_id: función que convierte el identificador en número.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
# ───────────────────────────────────────────────────────────
def _convertir_id(texto):
    # ───────────────────────────────────────────────────────────
    # Elemento:           if texto is None: return None
    # Comentario técnico: Pregunta si no llegó ningún texto.
    # Función técnica:    Devolver None (nada) de inmediato si no hay identificador.
    # Rol arquitectónico: Primera revisión de la función.
    # Diccionario:
    #   - if: palabra que significa "si". Ejecuta lo de adentro solo si la condición es verdadera.
    #   - is None: pregunta "¿no hay nada?".
    #   - None: valor que significa "nada" o "sin valor".
    #   - return: orden que termina la función y entrega un resultado.
    #   - texto: texto que recibe la función.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    # ───────────────────────────────────────────────────────────
    if texto is None:
        return None

    # ───────────────────────────────────────────────────────────
    # Elemento:           if len(texto) < 1 or len(texto) > 9: return None
    # Comentario técnico: Revisa que el texto tenga entre 1 y 9 caracteres.
    # Función técnica:    Rechazar textos vacíos o demasiado largos para ser un identificador razonable.
    # Rol arquitectónico: Segunda revisión de la función.
    # Diccionario:
    #   - len(): cuenta cuántos caracteres tiene un texto.
    #   - <: significa "menor que". >: significa "mayor que".
    #   - or: palabra que significa "o"; basta con que una de las dos condiciones sea verdadera.
    #   - carácter: una letra, número o símbolo dentro de un texto.
    #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    #   - texto: texto que recibe la función.
    #   - >: significa "mayor que".
    #   - return: termina la función y entrega un resultado a quien la llamó.
    #   - None: valor que significa "nada".
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    # ───────────────────────────────────────────────────────────
    if len(texto) < 1 or len(texto) > 9:
        return None

    # ───────────────────────────────────────────────────────────
    # Elemento:           for caracter in texto: if caracter not in "0123456789": return None
    # Comentario técnico: Recorre el texto carácter por carácter y comprueba que cada uno sea un dígito del 0 al 9.
    # Función técnica:    Rechazar cualquier letra, símbolo o espacio, por ejemplo "12a" o "-5".
    # Rol arquitectónico: Tercera revisión de la función.
    # Diccionario:
    #   - for ... in: ciclo que repite lo de adentro una vez por cada elemento.
    #   - not in: pregunta "¿este valor NO está dentro de este grupo?".
    #   - dígito: cada uno de los símbolos 0, 1, 2, 3, 4, 5, 6, 7, 8, 9.
    #   - caracter: cada símbolo del texto que se revisa.
    #   - texto: texto que recibe la función.
    #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    #   - return: termina la función y entrega un resultado a quien la llamó.
    #   - None: valor que significa "nada".
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    # ───────────────────────────────────────────────────────────
    for caracter in texto:
        if caracter not in "0123456789":
            return None

    # ───────────────────────────────────────────────────────────
    # Elemento:           return int(texto)
    # Comentario técnico: Convierte el texto ya revisado a número entero y lo entrega.
    # Función técnica:    Entregar un identificador numérico seguro para buscar en la base de datos.
    # Rol arquitectónico: Resultado final de la función.
    # Diccionario:
    #   - int(): convierte un texto como "15" en el número entero 15.
    #   - entero: número sin decimales.
    #   - return: termina la función y entrega un resultado a quien la llamó.
    #   - texto: texto que recibe la función.
    #   - base de datos: lugar organizado donde se guarda la información.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    # ───────────────────────────────────────────────────────────
    return int(texto)


# ───────────────────────────────────────────────────────────
# Elemento:           Función de apoyo _leer_formulario
# Comentario técnico: Lee los seis campos de texto del formulario tal como el usuario los escribió, sin cambiar mayúsculas ni espacios.
# Función técnica:    Entregar los datos "en bruto" al Modelo, que es quien los limpia y valida (RN46).
# Rol arquitectónico: Función auxiliar que recoge los datos que envía el navegador.
# Diccionario:
#   - request: objeto de Flask con todo lo que el navegador envió.
#   - request.form: los campos del formulario enviados con el método POST.
#   - POST: forma de enviar datos de un formulario al servidor.
#   - .get('nombre', ''): busca el campo "nombre"; si no llegó, devuelve '' (texto vacío).
#   - diccionario: colección de pares "clave: valor". Ejemplo: {'nombre': 'Contrato'}.
#   - en bruto: sin modificar.
#   - def: palabra que crea una función; le siguen su nombre, los datos que recibe y dos puntos.
#   - _leer_formulario: función que lee los campos de texto.
#   - RN46: regla de negocio (norma que el sistema debe cumplir) número 46. La combinación Nombre + Versión no puede repetirse entre plantillas. No se distinguen mayúsculas de minúsculas en letras sin tilde; en letras con tilde sí se distinguen: "Educación" y "EDUCACIÓN" se consideran diferentes. Se ignoran los espacios al inicio y al final. El mismo nombre con otra versión es válido.
#   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
#   - navegador: programa para ver páginas web, como Chrome o Edge.
#   - servidor: computador donde corre el sistema.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
#   - método: acción con nombre que sabe realizar un elemento del programa.
#   - objeto: elemento concreto creado a partir de un molde.
#   - clave: etiqueta con la que se busca un dato.
# ───────────────────────────────────────────────────────────
def _leer_formulario():
    # ───────────────────────────────────────────────────────────
    # Elemento:           return { ... } con los seis campos
    # Comentario técnico: Arma y entrega un diccionario con nombre, versión, descripción, categoría, precio y estado.
    # Función técnica:    Reunir en un solo paquete los datos escritos por el usuario.
    # Rol arquitectónico: Resultado de la función; luego lo usa _aplicar_datos.
    # Diccionario:
    #   - clave: la "etiqueta" con la que se busca un dato dentro de un diccionario.
    #   - request.form.get(...): lee un campo del formulario.
    #   - return: termina la función y entrega un resultado a quien la llamó.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    #   - diccionario: colección de pares formados por una etiqueta y su dato.
    # ───────────────────────────────────────────────────────────
    return {
        'nombre': request.form.get('nombre', ''),
        'version': request.form.get('version', ''),
        'descripcion': request.form.get('descripcion', ''),
        'categoria': request.form.get('categoria', ''),
        'precio': request.form.get('precio', ''),
        'estado': request.form.get('estado', '')
    }


# ───────────────────────────────────────────────────────────
# Elemento:           Función de apoyo _aplicar_datos
# Comentario técnico: Pasa los seis datos leídos del formulario a los atributos de una plantilla.
# Función técnica:    Evitar repetir las mismas seis asignaciones en registrar y en guardar_edicion.
# Rol arquitectónico: Función auxiliar que traslada datos de la pantalla al Modelo.
# Diccionario:
#   - parámetro: dato que una función recibe al ser llamada. Aquí: plantilla y datos.
#   - plantilla: objeto de la clase Plantilla que recibirá los datos.
#   - datos: diccionario con los seis valores del formulario.
#   - atributo: dato que pertenece a un objeto. Ejemplo: plantilla.nombre.
#   - def: palabra que crea una función; le siguen su nombre, los datos que recibe y dos puntos.
#   - _aplicar_datos: función que copia los datos a la plantilla.
#   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
#   - clase: molde que describe datos y acciones.
#   - objeto: elemento concreto creado a partir de un molde.
#   - diccionario: colección de pares formados por una etiqueta y su dato.
# ───────────────────────────────────────────────────────────
def _aplicar_datos(plantilla, datos):
    # ───────────────────────────────────────────────────────────
    # Elemento:           Las seis asignaciones plantilla.campo = datos['campo']
    # Comentario técnico: Copia cada valor del diccionario al atributo que se llama igual en la plantilla.
    # Función técnica:    Dejar la plantilla cargada con lo que escribió el usuario, lista para validar.
    # Rol arquitectónico: Cuerpo de la función.
    # Diccionario:
    #   - =: signo que significa "guarda el valor de la derecha en lo de la izquierda".
    #   - datos['nombre']: busca la clave 'nombre' dentro del diccionario datos.
    #   - plantilla: objeto de la clase Plantilla con el que se trabaja.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - version: dato con la versión de la plantilla.
    #   - descripcion: dato con la descripción.
    #   - categoria: dato con la categoría.
    #   - precio: dato con el precio.
    #   - estado: dato con el estado ACTIVO o INACTIVO.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    #   - clase: molde que describe datos y acciones.
    #   - objeto: elemento concreto creado a partir de un molde.
    #   - atributo: dato propio de un elemento del programa.
    #   - diccionario: colección de pares formados por una etiqueta y su dato.
    #   - clave: etiqueta con la que se busca un dato.
    #   - lista: grupo ordenado de valores que sí se puede modificar.
    # ───────────────────────────────────────────────────────────
    plantilla.nombre = datos['nombre']
    plantilla.version = datos['version']
    plantilla.descripcion = datos['descripcion']
    plantilla.categoria = datos['categoria']
    plantilla.precio = datos['precio']
    plantilla.estado = datos['estado']


# ───────────────────────────────────────────────────────────
# Elemento:           Función de apoyo _leer_archivo
# Comentario técnico: Toma el archivo adjunto del formulario y mide cuántos bytes pesa, sin cargarlo completo en memoria.
# Función técnica:    Obtener el nombre y el peso del archivo para que el Modelo los valide (RN51, DD-C7).
# Rol arquitectónico: Función auxiliar que recoge y mide los archivos que sube el usuario.
# Diccionario:
#   - parámetro campo: nombre del campo del formulario donde viene el archivo. Ejemplo: 'archivo_word'.
#   - request.files: los archivos adjuntos enviados en el formulario.
#   - byte: unidad más pequeña para medir el tamaño de un archivo.
#   - stream: el "flujo" de bytes del archivo, que se puede recorrer como una cinta.
#   - seek: mueve la posición de lectura de la cinta a un punto indicado.
#   - tell: dice en qué posición está la lectura de la cinta.
#   - tupla: grupo de valores entre paréntesis que no se puede modificar. Ejemplo: (None, None).
#   - memoria: espacio temporal del computador donde el programa guarda sus datos mientras corre.
#   - def: palabra que crea una función; le siguen su nombre, los datos que recibe y dos puntos.
#   - _leer_archivo: función que lee y mide un archivo.
#   - RN51: regla de negocio (norma que el sistema debe cumplir) número 51. En la edición, el archivo Word y la portada son opcionales. Si no se selecciona uno, se conserva el actual. Si se selecciona, reemplaza al actual.
#   - DD-C7: decisión de diseño del Controlador número 7: leer cada archivo adjunto y medir su peso sin cargarlo completo.
#   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
# ───────────────────────────────────────────────────────────
def _leer_archivo(campo):
    # ───────────────────────────────────────────────────────────
    # Elemento:           archivo = request.files.get(campo)
    # Comentario técnico: Busca el archivo adjunto en el campo indicado.
    # Función técnica:    Obtener el archivo, o None (nada) si el usuario no adjuntó ninguno.
    # Rol arquitectónico: Paso 1: lectura del archivo.
    # Diccionario:
    #   - .get(): busca un valor; si no existe devuelve None.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - archivo: archivo adjunto enviado en el formulario.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - request: lo que envió el navegador.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - files: archivos enviados en el formulario.
    #   - campo: nombre del campo del formulario.
    #   - navegador: programa para ver páginas web, como Chrome o Edge.
    # ───────────────────────────────────────────────────────────
    archivo = request.files.get(campo)

    # ───────────────────────────────────────────────────────────
    # Elemento:           if archivo is None or not archivo.filename or archivo.filename.strip() == "": return (None, None)
    # Comentario técnico: Pregunta si no hay archivo, si no tiene nombre o si el nombre está en blanco.
    # Función técnica:    Responder (None, None) cuando el usuario no seleccionó ningún archivo.
    # Rol arquitectónico: Paso 2: caso "no se adjuntó archivo".
    # Diccionario:
    #   - filename: nombre original del archivo, tal como lo tenía el usuario.
    #   - not: invierte una condición. "not archivo.filename" es verdadero si el nombre está vacío.
    #   - strip(): borra los espacios del inicio y del final de un texto.
    #   - (None, None): tupla de dos valores vacíos; significa "no hay archivo ni datos del archivo".
    #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    #   - archivo: archivo adjunto enviado en el formulario.
    #   - is: pregunta si un dato es exactamente cierto valor; se usa sobre todo con None.
    #   - or: basta con que una de las condiciones sea verdadera.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - == (dos signos igual): pregunta si dos valores son iguales.
    #   - return: termina la función y entrega un resultado a quien la llamó.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    #   - tupla: grupo ordenado de valores que no se puede modificar.
    # ───────────────────────────────────────────────────────────
    if archivo is None or not archivo.filename or archivo.filename.strip() == "":
        return (None, None)

    # ───────────────────────────────────────────────────────────
    # Elemento:           archivo.stream.seek(0, os.SEEK_END) y tamano = archivo.stream.tell()
    # Comentario técnico: Se mueve al final del archivo y lee en qué posición quedó.
    # Función técnica:    Esa posición es el peso del archivo en bytes, sin tener que cargarlo completo.
    # Rol arquitectónico: Paso 3: medir el peso.
    # Diccionario:
    #   - os.SEEK_END: constante que significa "desde el final del archivo".
    #   - seek(0, os.SEEK_END): ir a "cero pasos desde el final", es decir, al final.
    #   - tell(): devuelve la posición actual; al estar al final, es el tamaño total.
    #   - archivo: archivo adjunto enviado en el formulario.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - stream: flujo de bytes del archivo.
    #   - tamano: peso del archivo en bytes.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - constante: dato en MAYÚSCULAS que no debe cambiar.
    # ───────────────────────────────────────────────────────────
    archivo.stream.seek(0, os.SEEK_END)
    tamano = archivo.stream.tell()

    # ───────────────────────────────────────────────────────────
    # Elemento:           archivo.stream.seek(0)
    # Comentario técnico: Regresa la posición de lectura al principio del archivo.
    # Función técnica:    Dejar el archivo listo para poder guardarlo completo más adelante.
    # Rol arquitectónico: Paso 4: reiniciar la posición.
    # Diccionario:
    #   - seek(0): ir a la posición cero, el inicio del archivo.
    #   - Observación: si no se regresara al inicio, el archivo se guardaría vacío.
    #   - archivo: archivo adjunto enviado en el formulario.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - stream: flujo de bytes del archivo.
    # ───────────────────────────────────────────────────────────
    archivo.stream.seek(0)

    # ───────────────────────────────────────────────────────────
    # Elemento:           return (archivo, (archivo.filename, tamano))
    # Comentario técnico: Entrega el archivo y una tupla con su nombre original y su peso.
    # Función técnica:    El archivo sirve para guardarlo; la tupla (nombre, peso) sirve para que el Modelo lo valide.
    # Rol arquitectónico: Resultado de la función.
    # Diccionario:
    #   - tupla: grupo de valores entre paréntesis. Ejemplo: ("contrato.docx", 20480).
    #   - tamano: peso del archivo en bytes.
    #   - return: termina la función y entrega un resultado a quien la llamó.
    #   - archivo: archivo adjunto enviado en el formulario.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - filename: nombre original del archivo.
    #   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    # ───────────────────────────────────────────────────────────
    return (archivo, (archivo.filename, tamano))


# ───────────────────────────────────────────────────────────
# Elemento:           Función de apoyo _nombre_unico
# Comentario técnico: Inventa un nombre de archivo único y le agrega la extensión original en minúsculas.
# Función técnica:    Evitar que dos archivos se llamen igual y que el nombre que escribió el usuario llegue al disco (RN47, DD-C5).
# Rol arquitectónico: Función auxiliar de seguridad y orden de los archivos guardados.
# Diccionario:
#   - nombre_original: nombre que el usuario le puso al archivo. Ejemplo: "Contrato Final.DOCX".
#   - uuid4().hex: código aleatorio único de 32 caracteres: dígitos del 0 al 9 y letras de la a a la f. Ejemplo: 3f2a9c1e5b7d4a8f9c0e1d2b3a4f5e6d.
#   - os.path.splitext(): separa un nombre en dos partes: "Contrato Final" y ".DOCX".
#   - [1]: toma la segunda parte (la extensión).
#   - .lower(): convierte un texto a minúsculas.
#   - extensión: parte final del nombre de un archivo, desde el último punto, que indica su tipo, como .docx o .png.
#   - colisión: que dos archivos tengan el mismo nombre y uno borre al otro.
#   - def: palabra que crea una función; le siguen su nombre, los datos que recibe y dos puntos.
#   - _nombre_unico: función que crea un nombre de archivo único.
#   - RN47: regla de negocio (norma que el sistema debe cumplir) número 47. Los archivos se guardan con un nombre generado por el Sistema, no con el nombre original. El Word va en una carpeta privada del servidor, inaccesible desde el navegador. La portada va en la carpeta pública de imágenes de plantillas.
#   - DD-C5: decisión de diseño del Controlador número 5: guardar cada archivo con un nombre único generado por el sistema.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - navegador: programa para ver páginas web, como Chrome o Edge.
#   - servidor: computador donde corre el sistema.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
# ───────────────────────────────────────────────────────────
def _nombre_unico(nombre_original):
    # ───────────────────────────────────────────────────────────
    # Elemento:           return uuid.uuid4().hex + os.path.splitext(nombre_original)[1].lower()
    # Comentario técnico: Une el código aleatorio con la extensión del archivo original en minúsculas.
    # Función técnica:    Entregar un nombre como 3f2a9c1e5b7d4a8f9c0e1d2b3a4f5e6d.docx.
    # Rol arquitectónico: Resultado de la función.
    # Diccionario:
    #   - +: une dos textos uno detrás del otro.
    #   - [1]: toma el segundo elemento del par que devuelve splitext.
    #   - return: termina la función y entrega un resultado a quien la llamó.
    #   - uuid: herramienta que genera códigos únicos.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - uuid4: genera un código único aleatorio.
    #   - hex: escribe el código con dígitos y letras de la a a la f.
    #   - os: herramienta de Python para archivos y rutas.
    #   - path: parte de os dedicada a las rutas.
    #   - splitext: separa un nombre en nombre y extensión.
    #   - nombre_original: nombre que tenía el archivo del usuario.
    #   - lower: convierte a minúsculas.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    #   - ruta: dirección de un archivo o dirección web que atiende el sistema.
    # ───────────────────────────────────────────────────────────
    return uuid.uuid4().hex + os.path.splitext(nombre_original)[1].lower()


# ───────────────────────────────────────────────────────────
# Elemento:           Función de apoyo _guardar_archivo
# Comentario técnico: Guarda el archivo en la carpeta indicada, creándola si no existe.
# Función técnica:    Escribir el archivo en el disco y avisar si salió bien (True) o mal (False) (RN47, DD-C6).
# Rol arquitectónico: Función auxiliar que guarda archivos en el computador servidor.
# Diccionario:
#   - parámetros archivo, carpeta y nombre_final: el archivo a guardar, dónde guardarlo y con qué nombre.
#   - makedirs: crea una carpeta (y las que falten).
#   - save: orden del archivo de Flask que lo escribe en el disco.
#   - OSError: error del sistema operativo, por ejemplo disco lleno o sin permiso.
#   - True / False: valores booleanos; verdadero ("salió bien") y falso ("salió mal").
#   - try / except: "intenta esto; si falla, haz esto otro" sin que el programa se detenga.
#   - servidor: computador donde corre el sistema.
#   - def: palabra que crea una función; le siguen su nombre, los datos que recibe y dos puntos.
#   - _guardar_archivo: función que guarda un archivo y avisa si salió bien.
#   - RN47: regla de negocio (norma que el sistema debe cumplir) número 47. Los archivos se guardan con un nombre generado por el Sistema, no con el nombre original. El Word va en una carpeta privada del servidor, inaccesible desde el navegador. La portada va en la carpeta pública de imágenes de plantillas.
#   - DD-C6: decisión de diseño del Controlador número 6: el guardado de archivos crea la carpeta si falta y avisa si salió bien o mal.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - navegador: programa para ver páginas web, como Chrome o Edge.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
# ───────────────────────────────────────────────────────────
def _guardar_archivo(archivo, carpeta, nombre_final):
    # ───────────────────────────────────────────────────────────
    # Elemento:           try:
    # Comentario técnico: Abre un bloque protegido para el guardado.
    # Función técnica:    Si el sistema operativo reporta un error al escribir en disco, el programa pasa al bloque except.
    # Rol arquitectónico: Manejo de errores del guardado.
    # Diccionario:
    #   - try: "intenta hacer esto".
    # ───────────────────────────────────────────────────────────
    try:
        # ───────────────────────────────────────────────────────────
        # Elemento:           os.makedirs(carpeta, exist_ok=True)
        # Comentario técnico: Crea la carpeta de destino si todavía no existe.
        # Función técnica:    Evitar un error por falta de carpeta al guardar el primer archivo.
        # Rol arquitectónico: Paso 1 del guardado.
        # Diccionario:
        #   - exist_ok=True: significa "si la carpeta ya existe, no lances error".
        #   - os: herramienta de Python para archivos y rutas.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - makedirs: crea una carpeta y las que falten.
        #   - carpeta: carpeta donde se guarda o se borra.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - ruta: dirección de un archivo o dirección web que atiende el sistema.
        # ───────────────────────────────────────────────────────────
        os.makedirs(carpeta, exist_ok=True)

        # ───────────────────────────────────────────────────────────
        # Elemento:           archivo.save(os.path.join(carpeta, nombre_final))
        # Comentario técnico: Escribe el archivo en el disco con la ruta completa carpeta + nombre.
        # Función técnica:    Dejar el archivo guardado de forma permanente.
        # Rol arquitectónico: Paso 2 del guardado.
        # Diccionario:
        #   - os.path.join(): une partes de una ruta poniendo el separador correcto (\ en Windows).
        #   - save: escribe el contenido del archivo en el disco.
        #   - archivo: archivo adjunto enviado en el formulario.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - carpeta: carpeta donde se guarda o se borra.
        #   - nombre_final: nombre con el que se guarda el archivo.
        #   - ruta: dirección de un archivo o dirección web que atiende el sistema.
        # ───────────────────────────────────────────────────────────
        archivo.save(os.path.join(carpeta, nombre_final))

        # ───────────────────────────────────────────────────────────
        # Elemento:           return True
        # Comentario técnico: Responde que el guardado salió bien.
        # Función técnica:    Informar a quien llamó la función que puede continuar.
        # Rol arquitectónico: Respuesta de éxito.
        # Diccionario:
        #   - True: valor booleano "verdadero".
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - except: bloque que se ejecuta solo si ocurrió un error dentro del try.
        #   - OSError: error que reporta el sistema operativo, como disco lleno o falta de permiso.
        #   - as: le pone un nombre al error atrapado.
        #   - error: nombre que recibe el error atrapado.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        # ───────────────────────────────────────────────────────────
        return True
    except OSError as error:
        # ───────────────────────────────────────────────────────────
        # Elemento:           except OSError as error: (print, traceback.print_exc, return False)
        # Comentario técnico: Atrapa el error del sistema operativo, lo escribe en la consola y responde False.
        # Función técnica:    Dejar registro del problema para el instructor y avisar que el guardado falló.
        # Rol arquitectónico: Respuesta de error; quien la llama deberá deshacer lo que ya hizo (compensación).
        # Diccionario:
        #   - except: bloque que solo se ejecuta si hubo un error.
        #   - as error: le pone el nombre "error" al error atrapado.
        #   - print: escribe un texto en la consola.
        #   - traceback.print_exc(): escribe en la consola la traza completa del error.
        #   - compensación: deshacer lo que ya se había hecho cuando un paso posterior falla.
        #   - False: valor booleano "falso".
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - consola: ventana de texto donde el programa muestra mensajes técnicos.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - traza: lista de los pasos que llevaron a un error.
        # ───────────────────────────────────────────────────────────
        print("# Error al guardar archivo:", error)
        traceback.print_exc()
        return False


# ───────────────────────────────────────────────────────────
# Elemento:           Función de apoyo _borrar_archivo
# Comentario técnico: Borra un archivo del disco sin detener el programa si no puede hacerlo.
# Función técnica:    Limpiar archivos que sobran: los de un registro que falló o los que fueron reemplazados (RN53, DD-C8).
# Rol arquitectónico: Función auxiliar de limpieza y compensación.
# Diccionario:
#   - parámetros carpeta y nombre: dónde está el archivo y cómo se llama.
#   - os.path.basename(): deja solo el nombre final de una ruta, sin carpetas. Ejemplo: "C:\x\y\a.docx" queda "a.docx".
#   - os.remove(): borra un archivo del disco.
#   - FileNotFoundError: error que aparece cuando el archivo que se quiere borrar no existe.
#   - compensación: deshacer lo que ya se había hecho cuando un paso posterior falla.
#   - try / except: "intenta esto; si falla, haz esto otro".
#   - def: palabra que crea una función; le siguen su nombre, los datos que recibe y dos puntos.
#   - _borrar_archivo: función que borra un archivo.
#   - RN53: regla de negocio (norma que el sistema debe cumplir) número 53. Si se reemplaza un archivo, el anterior se elimina del servidor solo después de actualizar los datos con éxito. La fecha de registro original no cambia.
#   - DD-C8: decisión de diseño del Controlador número 8: el borrado de archivos no detiene el programa ni sale de su carpeta.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - servidor: computador donde corre el sistema.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
#   - ruta: dirección de un archivo o dirección web que atiende el sistema.
# ───────────────────────────────────────────────────────────
def _borrar_archivo(carpeta, nombre):
    # ───────────────────────────────────────────────────────────
    # Elemento:           if not nombre: return
    # Comentario técnico: Pregunta si no hay nombre de archivo (None o texto vacío).
    # Función técnica:    No hacer nada cuando no hay archivo que borrar.
    # Rol arquitectónico: Primera revisión de la función.
    # Diccionario:
    #   - not: invierte una condición. "not nombre" es verdadero si el nombre está vacío o es None.
    #   - return sin valor: termina la función sin entregar nada.
    #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    #   - nombre: dato con un nombre: de la plantilla, del filtro o del archivo, según el lugar.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    # ───────────────────────────────────────────────────────────
    if not nombre:
        return

    # ───────────────────────────────────────────────────────────
    # Elemento:           ruta = os.path.join(carpeta, os.path.basename(nombre))
    # Comentario técnico: Arma la ruta completa usando solo el nombre final del archivo.
    # Función técnica:    Impedir que un nombre con carpetas (como ..\otra) haga borrar algo fuera de la carpeta indicada.
    # Rol arquitectónico: Protección de seguridad antes de borrar.
    # Diccionario:
    #   - basename: deja solo el nombre final, sin carpetas.
    #   - ruta: dirección completa del archivo.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - os: herramienta de Python para archivos y rutas.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - path: parte de os dedicada a las rutas.
    #   - join: une partes de una ruta.
    #   - carpeta: carpeta donde se guarda o se borra.
    #   - nombre: dato con un nombre: de la plantilla, del filtro o del archivo, según el lugar.
    # ───────────────────────────────────────────────────────────
    ruta = os.path.join(carpeta, os.path.basename(nombre))

    # ───────────────────────────────────────────────────────────
    # Elemento:           try: os.remove(ruta) / except FileNotFoundError / except OSError
    # Comentario técnico: Intenta borrar el archivo; si no existe no hace nada, y si falla por otra causa lo escribe en la consola.
    # Función técnica:    Que un error del sistema operativo al borrar no detenga el programa.
    # Rol arquitectónico: Limpieza segura de archivos.
    # Diccionario:
    #   - os.remove(): borra un archivo del disco.
    #   - FileNotFoundError: el archivo no existe; aquí no es un problema.
    #   - pass: orden de Python que significa "no hagas nada".
    #   - OSError: cualquier otro error del sistema operativo.
    #   - print: escribe un texto en la consola.
    #   - try: abre una zona vigilada; si allí ocurre un error, Python salta al bloque except.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - ruta: dirección completa de un archivo.
    #   - except: bloque que se ejecuta solo si ocurrió un error dentro del try.
    #   - as: le pone un nombre al error atrapado.
    #   - error: nombre que recibe el error atrapado.
    #   - consola: ventana de texto donde el programa muestra mensajes técnicos.
    # ───────────────────────────────────────────────────────────
    try:
        os.remove(ruta)
    except FileNotFoundError:
        pass
    except OSError as error:
        print("# Error al borrar archivo:", error)


# ───────────────────────────────────────────────────────────
# Elemento:           Función de apoyo _cargar_listado
# Comentario técnico: Consulta las plantillas con los filtros y le agrega a cada una el precio y la fecha ya con formato.
# Función técnica:    Dejar los datos listos para mostrarlos en la tabla del catálogo (RN12, RN14, RN19).
# Rol arquitectónico: Función auxiliar que prepara los datos para la Vista.
# Diccionario:
#   - Vista: parte del programa que se ve en pantalla (el HTML).
#   - parámetro filtros: diccionario con 'nombre', 'categoria' y 'estado' escritos por el usuario para filtrar.
#   - listar: método del Modelo Plantilla que trae las plantillas de la base de datos.
#   - format(precio, ','): escribe el número con comas de miles. Ejemplo: 5000 queda "5,000".
#   - replace(',', '.'): cambia las comas por puntos. Ejemplo: "5,000" queda "5.000".
#   - isfile: pregunta si un archivo existe en el disco.
#   - tupla: grupo de valores entre paréntesis. La función devuelve (lista, mensaje de error o None).
#   - def: palabra que crea una función; le siguen su nombre, los datos que recibe y dos puntos.
#   - _cargar_listado: función que consulta y prepara el listado.
#   - RN12: regla de negocio (norma que el sistema debe cumplir) número 12. Al ingresar al módulo, el listado debe mostrar todas las plantillas registradas, sin importar su estado.
#   - RN14: regla de negocio (norma que el sistema debe cumplir) número 14. El precio se muestra con el símbolo $ y separador de miles, por ejemplo $ 25.000. La fecha se muestra como DD/MM/AAAA. El estado se muestra como el texto ACTIVO o INACTIVO, con color distintivo.
#   - RN19: regla de negocio (norma que el sistema debe cumplir) número 19. Los filtros se combinan: solo se muestran las plantillas que cumplan todos los criterios indicados. Un filtro vacío, "Todas" o "Todos" no restringe.
#   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
#   - base de datos: lugar organizado donde se guarda la información.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
#   - método: acción con nombre que sabe realizar un elemento del programa.
#   - diccionario: colección de pares formados por una etiqueta y su dato.
#   - lista: grupo ordenado de valores que sí se puede modificar.
# ───────────────────────────────────────────────────────────
def _cargar_listado(filtros):
    # ───────────────────────────────────────────────────────────
    # Elemento:           try: ... except Exception:
    # Comentario técnico: Protege todo el proceso del listado contra cualquier error inesperado.
    # Función técnica:    Si algo falla, el programa no se cae: se muestra el mensaje FA-01 y una lista vacía.
    # Rol arquitectónico: Manejo de errores del listado.
    # Diccionario:
    #   - Exception: tipo de error más general de Python; atrapa casi cualquier fallo.
    #   - lista vacía: lista sin elementos, que se escribe [].
    #   - try: abre una zona vigilada; si allí ocurre un error, Python salta al bloque except.
    #   - FA-01: flujo alterno (caso en que algo sale mal) número 1; mensaje "No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte".
    # ───────────────────────────────────────────────────────────
    try:
        # ───────────────────────────────────────────────────────────
        # Elemento:           resultado, datos = Plantilla.listar(...)
        # Comentario técnico: Le pide al Modelo las plantillas que cumplan los filtros.
        # Función técnica:    Obtener la lista de plantillas, o saber que la base de datos falló.
        # Rol arquitectónico: Llamada del Controlador al Modelo.
        # Diccionario:
        #   - resultado: True si la consulta salió bien, False si falló.
        #   - datos: la lista de plantillas (si salió bien) o un código de error (si falló).
        #   - desempaquetar: sacar cada valor de una tupla y guardarlo en su propia variable.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - Plantilla: clase del Modelo que representa una plantilla legal.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - listar: método del Modelo que consulta las plantillas.
        #   - filtros: diccionario con lo que se busca.
        #   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
        #   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
        #   - base de datos: lugar organizado donde se guarda la información.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - clase: molde que describe datos y acciones.
        #   - diccionario: colección de pares formados por una etiqueta y su dato.
        #   - tupla: grupo ordenado de valores que no se puede modificar.
        #   - lista: grupo ordenado de valores que sí se puede modificar.
        #   - variable: nombre que guarda un dato.
        # ───────────────────────────────────────────────────────────
        resultado, datos = Plantilla.listar(filtros['nombre'], filtros['categoria'], filtros['estado'])

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not resultado: return ([], MSJ_FA02)
        # Comentario técnico: Si la consulta falló, devuelve una lista vacía y el mensaje FA-02.
        # Función técnica:    Mostrar "No fue posible consultar las plantillas" en lugar de la tabla.
        # Rol arquitectónico: Respuesta de error de la consulta.
        # Diccionario:
        #   - not: invierte una condición. "not resultado" es verdadero si resultado es False.
        #   - FA-02: flujo alterno 02, falla al consultar el catálogo.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - resultado: True si la consulta salió bien.
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - MSJ_FA02: constante con el mensaje "No fue posible consultar las plantillas. Intente nuevamente o comuníquese con soporte".
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - lista: grupo ordenado de valores que sí se puede modificar.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        # ───────────────────────────────────────────────────────────
        if not resultado:
            return ([], MSJ_FA02)

        # ───────────────────────────────────────────────────────────
        # Elemento:           filas_procesadas = [] y for fila in datos: nueva_fila = dict(fila)
        # Comentario técnico: Crea una lista nueva y recorre las plantillas, trabajando con una copia de cada una.
        # Función técnica:    Poder agregarle datos extra a cada plantilla sin dañar los originales.
        # Rol arquitectónico: Inicio de la preparación de datos para la Vista.
        # Diccionario:
        #   - lista: colección ordenada de valores entre corchetes.
        #   - for ... in: ciclo que repite lo de adentro una vez por cada elemento.
        #   - dict(): crea una copia de un diccionario.
        #   - diccionario: colección de pares "clave: valor".
        #   - filas_procesadas: lista de plantillas ya preparadas.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - fila: cada plantilla de la consulta.
        #   - datos: valores que se leyeron o que se van a mostrar.
        #   - nueva_fila: copia de la plantilla con datos de presentación.
        #   - Vista: parte del programa que se ve en pantalla.
        #   - clave: etiqueta con la que se busca un dato.
        # ───────────────────────────────────────────────────────────
        filas_procesadas = []
        for fila in datos:
            nueva_fila = dict(fila)

            # ───────────────────────────────────────────────────────────
            # Elemento:           precio_valor y nueva_fila['precio_texto']
            # Comentario técnico: Convierte el precio a entero y arma un texto con el símbolo $ y puntos de miles.
            # Función técnica:    Mostrar el precio como "$ 5.000" en la tabla.
            # Rol arquitectónico: Formato de presentación del precio.
            # Diccionario:
            #   - int(): convierte un valor en número entero.
            #   - .get('precio', 0): lee la clave 'precio'; si no existe, usa 0.
            #   - format(valor, ','): escribe el número con comas de miles.
            #   - replace: cambia una parte del texto por otra.
            #   - precio_valor: precio convertido en número entero.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - nueva_fila: copia de la plantilla con datos de presentación.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - +: une dos textos uno detrás del otro.
            #   - clave: etiqueta con la que se busca un dato.
            # ───────────────────────────────────────────────────────────
            precio_valor = int(nueva_fila.get('precio', 0))
            nueva_fila['precio_texto'] = "$ " + format(precio_valor, ',').replace(',', '.')

            # ───────────────────────────────────────────────────────────
            # Elemento:           fecha_raw y nueva_fila['fecha_texto']
            # Comentario técnico: Toma la fecha guardada (AAAA-MM-DD ...) y la reordena como DD/MM/AAAA.
            # Función técnica:    Mostrar la fecha en el orden habitual en Colombia; si es muy corta, deja un texto vacío.
            # Rol arquitectónico: Formato de presentación de la fecha.
            # Diccionario:
            #   - str(): convierte un valor en texto.
            #   - fecha_raw[8:10]: toma los caracteres de la posición 8 a la 9 (el día).
            #   - fecha_raw[5:7]: toma el mes. fecha_raw[0:4]: toma el año.
            #   - segmento [inicio:fin]: forma de cortar un pedazo de un texto; el fin no se incluye.
            #   - Ejemplo: "2026-03-15 10:20:00" queda "15/03/2026".
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - nueva_fila: copia de la plantilla con datos de presentación.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - get: busca un valor y, si no existe, entrega el valor indicado o None.
            #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
            #   - len: cuenta los elementos o caracteres.
            #   - >=: significa "mayor o igual que".
            #   - +: une dos textos uno detrás del otro.
            #   - else: lo que se hace cuando la condición del if no se cumple.
            # ───────────────────────────────────────────────────────────
            fecha_raw = str(nueva_fila.get('fecha_registro', ''))
            if len(fecha_raw) >= 10:
                nueva_fila['fecha_texto'] = fecha_raw[8:10] + "/" + fecha_raw[5:7] + "/" + fecha_raw[0:4]
            else:
                nueva_fila['fecha_texto'] = ""

            # ───────────────────────────────────────────────────────────
            # Elemento:           nombre_portada, ruta_portada y nueva_fila['portada_existe']
            # Comentario técnico: Arma la ruta de la imagen de portada y comprueba si el archivo existe en el disco.
            # Función técnica:    Que la Vista muestre la imagen solo si existe, y evite un cuadro roto si falta.
            # Rol arquitectónico: Verificación de archivos para la Vista.
            # Diccionario:
            #   - os.path.basename(): deja solo el nombre final, sin carpetas.
            #   - os.path.isfile(): responde True si el archivo existe y False si no.
            #   - RUTA_PORTADAS: carpeta donde se guardan las portadas.
            #   - nombre_portada: nombre del archivo de la portada.
            #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
            #   - str: convierte un valor en texto.
            #   - nueva_fila: copia de la plantilla con datos de presentación.
            #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
            #   - get: busca un valor y, si no existe, entrega el valor indicado o None.
            #   - ruta_portada: dirección completa de la imagen.
            #   - join: une partes de una ruta.
            #   - filas_procesadas: lista de plantillas ya preparadas.
            #   - append: agrega un elemento al final de una lista.
            #   - Vista: parte del programa que se ve en pantalla.
            #   - lista: grupo ordenado de valores que sí se puede modificar.
            #   - ruta: dirección de un archivo o dirección web que atiende el sistema.
            # ───────────────────────────────────────────────────────────
            nombre_portada = str(nueva_fila.get('portada', ''))
            ruta_portada = os.path.join(RUTA_PORTADAS, os.path.basename(nombre_portada))
            nueva_fila['portada_existe'] = os.path.isfile(ruta_portada)
            # >>> INICIO ADENDO ELIMINAR PLANTILLA (RN57)
            # ───────────────────────────────────────────────────────────
            # Elemento:           ok_comp, comprada = Plantilla.tiene_compras(nueva_fila.get('id')) y nueva_fila['puede_eliminar']
            # Comentario técnico: Consulta en el Modelo si la plantilla tiene compras asociadas y guarda un booleano en nueva_fila['puede_eliminar'].
            # Función técnica:    Asigna True solo cuando la consulta fue exitosa y ningún cliente ha comprado esa plantilla; ante compras existentes o error, queda en False.
            # Rol arquitectónico: Prepara para gestionar_catalogo.html la bandera que activa o deshabilita el botón «Eliminar» según RN57.
            # Diccionario:        Indicador lógico que informa a la pantalla si una plantilla puede eliminarse o debe permanecer bloqueada.
            # ───────────────────────────────────────────────────────────
            ok_comp, comprada = Plantilla.tiene_compras(nueva_fila.get('id'))
            nueva_fila['puede_eliminar'] = bool(ok_comp and not comprada)
            # <<< FIN ADENDO ELIMINAR PLANTILLA (RN57)
            filas_procesadas.append(nueva_fila)

        # ───────────────────────────────────────────────────────────
        # Elemento:           return (filas_procesadas, None)
        # Comentario técnico: Entrega la lista terminada y None como mensaje de error.
        # Función técnica:    Informar que todo salió bien: lista con datos y sin mensaje de error.
        # Rol arquitectónico: Respuesta de éxito.
        # Diccionario:
        #   - None: significa "nada"; aquí, "no hay error".
        #   - append: agrega un elemento al final de una lista.
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - filas_procesadas: lista de plantillas ya preparadas.
        #   - except: bloque que se ejecuta solo si ocurrió un error dentro del try.
        #   - Exception: tipo de error más general; atrapa casi cualquier fallo.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - lista: grupo ordenado de valores que sí se puede modificar.
        # ───────────────────────────────────────────────────────────
        return (filas_procesadas, None)
    except Exception:
        # ───────────────────────────────────────────────────────────
        # Elemento:           except Exception: (print, traceback.print_exc, return)
        # Comentario técnico: Atrapa cualquier error inesperado, lo escribe en la consola y responde con el mensaje FA-01.
        # Función técnica:    Mostrar un mensaje amable al usuario y dejar la traza técnica para el instructor.
        # Rol arquitectónico: Respuesta de error general del listado.
        # Diccionario:
        #   - traceback.print_exc(): escribe en la consola la traza completa del error.
        #   - FA-01: flujo alterno 01, no fue posible cargar el módulo.
        #   - print: escribe un texto en la consola.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - MSJ_FA01: constante con el mensaje "No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte".
        #   - consola: ventana de texto donde el programa muestra mensajes técnicos.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        #   - traza: lista de los pasos que llevaron a un error.
        # ───────────────────────────────────────────────────────────
        print("# Error inesperado al cargar el listado")
        traceback.print_exc()
        return ([], MSJ_FA01)


# ───────────────────────────────────────────────────────────
# Elemento:           Función de apoyo _sin_cache
# Comentario técnico: Agrega a una respuesta tres encabezados que le piden al navegador no guardar la página.
# Función técnica:    Evitar que, después de cerrar sesión, alguien use el botón Atrás y vea datos del catálogo (RN11, DD-C16).
# Rol arquitectónico: Función auxiliar de seguridad que controla los encabezados de la respuesta.
# Diccionario:
#   - respuesta: la página que se le entrega al navegador.
#   - encabezado (header): dato extra que viaja junto con la página y le da instrucciones al navegador.
#   - caché: copia de una página que el navegador guarda para no pedirla otra vez.
#   - Cache-Control: encabezado moderno que controla la caché.
#   - Pragma: encabezado antiguo, para navegadores viejos.
#   - Expires: fecha en que la página caduca; '0' significa "ya caducó".
#   - HTTP: reglas con las que el navegador y el servidor se comunican.
#   - def: palabra que crea una función; le siguen su nombre, los datos que recibe y dos puntos.
#   - _sin_cache: función que pide no guardar copia de la página.
#   - RN11: regla de negocio (norma que el sistema debe cumplir) número 11. Después de cerrar sesión, las páginas del módulo no deben mostrarse desde la memoria del navegador.
#   - DD-C16: decisión de diseño del Controlador número 16: pedir al navegador que no guarde copia de las páginas del catálogo.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - navegador: programa para ver páginas web, como Chrome o Edge.
#   - servidor: computador donde corre el sistema.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
# ───────────────────────────────────────────────────────────
def _sin_cache(respuesta):
    # ───────────────────────────────────────────────────────────
    # Elemento:           Las tres líneas respuesta.headers[...] = ...
    # Comentario técnico: Escriben los encabezados Cache-Control, Pragma y Expires en la respuesta.
    # Función técnica:    Decirle al navegador: "no guardes esta página y pídela de nuevo cada vez".
    # Rol arquitectónico: Seguridad de la respuesta HTTP.
    # Diccionario:
    #   - no-store, no-cache, must-revalidate, max-age=0: órdenes que significan "no guardar", "no reutilizar", "volver a pedir" y "duración cero".
    #   - headers: diccionario de encabezados de la respuesta.
    #   - respuesta: respuesta que se enviará al navegador, o el rechazo.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - navegador: programa para ver páginas web, como Chrome o Edge.
    #   - diccionario: colección de pares formados por una etiqueta y su dato.
    # ───────────────────────────────────────────────────────────
    respuesta.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    respuesta.headers['Pragma'] = 'no-cache'
    respuesta.headers['Expires'] = '0'

    # ───────────────────────────────────────────────────────────
    # Elemento:           return respuesta
    # Comentario técnico: Entrega la misma respuesta, ya con los encabezados.
    # Función técnica:    Permitir usar la función así: return _sin_cache(respuesta).
    # Rol arquitectónico: Resultado de la función.
    # Diccionario:
    #   - return: termina la función y entrega un resultado.
    #   - respuesta: respuesta que se enviará al navegador, o el rechazo.
    #   - navegador: programa para ver páginas web, como Chrome o Edge.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    # ───────────────────────────────────────────────────────────
    return respuesta


# ───────────────────────────────────────────────────────────
# Elemento:           Función de apoyo _preparar_pagina
# Comentario técnico: Arma y entrega la pantalla del catálogo con todos los datos que la Vista necesita.
# Función técnica:    Que todas las acciones (listado, registrar, editar) muestren la pantalla con los mismos datos.
# Rol arquitectónico: Punto único donde se arma la pantalla en el Controlador.
# Diccionario:
#   - parámetros con =None: datos opcionales; si no se envían, valen None (nada).
#   - filtros: lo que el usuario escribió para buscar (nombre, categoría, estado).
#   - popup: indica si la Vista debe abrir una ventana emergente: 'nueva' (registrar) o 'editar'.
#   - datos: lo que el usuario escribió en el formulario, para volver a mostrarlo si hubo errores.
#   - errores: diccionario con el mensaje de error de cada campo.
#   - aviso_archivo: mensaje que pide volver a seleccionar los archivos.
#   - edicion: datos de la plantilla que se está editando (id y nombres de archivos).
#   - render_template: arma una pantalla HTML combinando un molde con datos.
#   - make_response: convierte la pantalla en una respuesta que se puede modificar.
#   - ventana modal: ventana emergente que aparece encima de la página.
#   - def: palabra que crea una función; le siguen su nombre, los datos que recibe y dos puntos.
#   - _preparar_pagina: función que arma la pantalla del catálogo.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - Vista: parte del programa que se ve en pantalla.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
#   - diccionario: colección de pares formados por una etiqueta y su dato.
# ───────────────────────────────────────────────────────────
def _preparar_pagina(filtros=None, popup=None, datos=None, errores=None, aviso_archivo=None, edicion=None):
    # ───────────────────────────────────────────────────────────
    # Elemento:           if filtros is None: filtros = {...}
    # Comentario técnico: Si no se enviaron filtros, crea unos en blanco.
    # Función técnica:    Mostrar el catálogo completo, sin filtrar.
    # Rol arquitectónico: Valor por defecto de los filtros.
    # Diccionario:
    #   - is None: pregunta "¿no hay nada?".
    #   - por defecto: valor que se usa cuando no se indica otro.
    #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    #   - filtros: diccionario con lo que se busca.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - diccionario: colección de pares formados por una etiqueta y su dato.
    # ───────────────────────────────────────────────────────────
    if filtros is None:
        filtros = {'nombre': '', 'categoria': '', 'estado': ''}

    # ───────────────────────────────────────────────────────────
    # Elemento:           plantillas, error_listado = _cargar_listado(filtros)
    # Comentario técnico: Llama a la función que consulta y formatea las plantillas.
    # Función técnica:    Obtener la lista para la tabla y un posible mensaje de error.
    # Rol arquitectónico: Paso 1: datos de la tabla.
    # Diccionario:
    #   - desempaquetar: sacar cada valor de una tupla y guardarlo en su propia variable.
    #   - plantillas: lista de plantillas para la tabla.
    #   - error_listado: mensaje de error del listado, o None.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - _cargar_listado: función que consulta y prepara el listado.
    #   - filtros: diccionario con lo que se busca.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    #   - diccionario: colección de pares formados por una etiqueta y su dato.
    #   - tupla: grupo ordenado de valores que no se puede modificar.
    #   - lista: grupo ordenado de valores que sí se puede modificar.
    #   - variable: nombre que guarda un dato.
    # ───────────────────────────────────────────────────────────
    plantillas, error_listado = _cargar_listado(filtros)

    # ───────────────────────────────────────────────────────────
    # Elemento:           hay_filtros = any(bool(valor) for valor in filtros.values())
    # Comentario técnico: Pregunta si alguno de los filtros tiene algo escrito.
    # Función técnica:    Que la Vista sepa si debe mostrar el mensaje "sin resultados" o "catálogo vacío".
    # Rol arquitectónico: Paso 2: dato de apoyo para la Vista.
    # Diccionario:
    #   - any(): responde True si al menos un elemento es verdadero.
    #   - bool(): convierte un valor en verdadero o falso; un texto vacío es falso.
    #   - filtros.values(): los valores del diccionario, sin las claves.
    #   - hay_filtros: True si se usó algún filtro.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - valor: cada valor de los filtros.
    #   - for: ciclo que repite su contenido una vez por cada elemento.
    #   - in: pregunta si un valor está dentro de un grupo; en un for indica de dónde se toman los elementos.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - Vista: parte del programa que se ve en pantalla.
    #   - diccionario: colección de pares formados por una etiqueta y su dato.
    #   - clave: etiqueta con la que se busca un dato.
    # ───────────────────────────────────────────────────────────
    hay_filtros = any(bool(valor) for valor in filtros.values())

    # ───────────────────────────────────────────────────────────
    # Elemento:           respuesta = make_response(render_template('gestionar_catalogo.html', ...))
    # Comentario técnico: Arma la pantalla gestionar_catalogo.html con todos los datos y la convierte en una respuesta.
    # Función técnica:    Entregarle a la Vista las plantillas, los filtros, las listas de opciones, los errores y la ventana a abrir.
    # Rol arquitectónico: Paso 3: construcción de la pantalla.
    # Diccionario:
    #   - gestionar_catalogo.html: archivo de la carpeta templates que es el molde de la pantalla.
    #   - list(Plantilla.CATEGORIAS_VALIDAS): convierte la tupla de categorías en lista para la Vista.
    #   - (datos or {}): usa datos; si es None, usa un diccionario vacío.
    #   - or: palabra que significa "o".
    #   - respuesta: respuesta que se enviará al navegador, o el rechazo.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - make_response: convierte una pantalla en una respuesta modificable.
    #   - render_template: arma una pantalla HTML con un molde y datos.
    #   - plantillas: lista de plantillas para la tabla.
    #   - error_listado: mensaje de error del listado, o None.
    #   - filtros: diccionario con lo que se busca.
    #   - hay_filtros: True si se usó algún filtro.
    #   - categorias: lista de categorías para la Vista.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - estados: lista de estados para la Vista.
    #   - ESTADOS_VALIDOS: los estados permitidos.
    #   - popup: indica qué ventana abrir: nueva, editar o ninguna.
    #   - errores: diccionario con los mensajes de error.
    #   - aviso_archivo: aviso para volver a seleccionar los archivos.
    #   - edicion: datos de apoyo de la plantilla que se edita.
    #   - Vista: parte del programa que se ve en pantalla.
    #   - navegador: programa para ver páginas web, como Chrome o Edge.
    #   - diccionario: colección de pares formados por una etiqueta y su dato.
    #   - tupla: grupo ordenado de valores que no se puede modificar.
    #   - lista: grupo ordenado de valores que sí se puede modificar.
    # ───────────────────────────────────────────────────────────
    respuesta = make_response(
        render_template(
            'gestionar_catalogo.html',
            plantillas=plantillas,
            error_listado=error_listado,
            filtros=filtros,
            hay_filtros=hay_filtros,
            categorias=list(Plantilla.CATEGORIAS_VALIDAS),
            estados=list(Plantilla.ESTADOS_VALIDOS),
            popup=popup,
            datos=(datos or {}),
            errores=(errores or {}),
            aviso_archivo=aviso_archivo,
            edicion=edicion
        )
    )

    # ───────────────────────────────────────────────────────────
    # Elemento:           return _sin_cache(respuesta)
    # Comentario técnico: Aplica los encabezados de "no guardar en caché" y entrega la respuesta.
    # Función técnica:    Que el navegador no conserve la pantalla del catálogo.
    # Rol arquitectónico: Paso 4: seguridad de la respuesta.
    # Diccionario:
    #   - caché: copia de una página que el navegador guarda.
    #   - return: termina la función y entrega un resultado a quien la llamó.
    #   - _sin_cache: función que pide no guardar copia de la página.
    #   - respuesta: respuesta que se enviará al navegador, o el rechazo.
    #   - navegador: programa para ver páginas web, como Chrome o Edge.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    # ───────────────────────────────────────────────────────────
    return _sin_cache(respuesta)


# ───────────────────────────────────────────────────────────
# Elemento:           Función de apoyo _error_inesperado
# Comentario técnico: Escribe el detalle técnico del error en la consola y lleva al usuario al listado con el mensaje FA-01.
# Función técnica:    No mostrarle al usuario detalles técnicos ante un fallo no previsto (DD-C9).
# Rol arquitectónico: Función auxiliar de manejo general de errores en el Controlador.
# Diccionario:
#   - traceback.print_exc(): escribe en la consola la traza completa del error.
#   - flash: guarda un aviso corto para mostrarlo en la siguiente pantalla.
#   - 'excepcion': tipo de aviso; la Vista lo usa para mostrar el mensaje como error.
#   - redirect: ordena al navegador ir a otra dirección.
#   - url_for('catalogo.listado'): calcula la dirección de la función listado del grupo catalogo.
#   - excepción: error que interrumpe el programa si nadie lo atrapa.
#   - def: palabra que crea una función; le siguen su nombre, los datos que recibe y dos puntos.
#   - _error_inesperado: función que atiende un error no previsto.
#   - DD-C9: decisión de diseño del Controlador número 9: ante un error no previsto se muestra un mensaje general y no los detalles técnicos.
#   - FA-01: flujo alterno (caso en que algo sale mal) número 1; mensaje "No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte".
#   - Vista: parte del programa que se ve en pantalla.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - navegador: programa para ver páginas web, como Chrome o Edge.
#   - consola: ventana de texto donde el programa muestra mensajes técnicos.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
#   - traza: lista de los pasos que llevaron a un error.
# ───────────────────────────────────────────────────────────
def _error_inesperado():
    # ───────────────────────────────────────────────────────────
    # Elemento:           print("# Error inesperado en el catálogo")
    # Comentario técnico: Escribe en la consola un título que identifica el error.
    # Función técnica:    Que el instructor encuentre fácil el error entre los demás mensajes.
    # Rol arquitectónico: Paso 1: registro del error.
    # Diccionario:
    #   - print: escribe un texto en la consola.
    #   - consola: ventana de texto donde el programa muestra mensajes técnicos.
    # ───────────────────────────────────────────────────────────
    print("# Error inesperado en el catálogo")

    # ───────────────────────────────────────────────────────────
    # Elemento:           traceback.print_exc()
    # Comentario técnico: Escribe en la consola la traza completa del error que acaba de ocurrir.
    # Función técnica:    Mostrar en qué línea y por qué falló, para poder corregirlo.
    # Rol arquitectónico: Paso 2: diagnóstico.
    # Diccionario:
    #   - traza: lista de los pasos que llevaron al error.
    #   - traceback: herramienta que escribe el detalle de un error.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - print_exc: escribe en la consola la traza del error.
    #   - consola: ventana de texto donde el programa muestra mensajes técnicos.
    #   - lista: grupo ordenado de valores que sí se puede modificar.
    # ───────────────────────────────────────────────────────────
    traceback.print_exc()

    # ───────────────────────────────────────────────────────────
    # Elemento:           flash(MSJ_FA01, 'excepcion')
    # Comentario técnico: Guarda el mensaje FA-01 para mostrarlo en la siguiente pantalla.
    # Función técnica:    Avisar al usuario con un mensaje general, sin mostrar detalles técnicos.
    # Rol arquitectónico: Paso 3: aviso al usuario.
    # Diccionario:
    #   - flash: guarda un aviso temporal.
    #   - 'excepcion': tipo de aviso para mostrarlo como error.
    #   - MSJ_FA01: constante con el mensaje "No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte".
    #   - FA-01: flujo alterno (caso en que algo sale mal) número 1; mensaje "No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte".
    #   - constante: dato en MAYÚSCULAS que no debe cambiar.
    # ───────────────────────────────────────────────────────────
    flash(MSJ_FA01, 'excepcion')

    # ───────────────────────────────────────────────────────────
    # Elemento:           return redirect(url_for('catalogo.listado'))
    # Comentario técnico: Ordena al navegador ir a la pantalla principal del catálogo.
    # Función técnica:    Sacar al usuario del punto donde falló y mostrarle el listado con el aviso.
    # Rol arquitectónico: Paso 4: salida del flujo con error.
    # Diccionario:
    #   - redirect: ordena al navegador ir a otra dirección.
    #   - url_for: calcula la dirección de una función.
    #   - return: termina la función y entrega un resultado a quien la llamó.
    #   - navegador: programa para ver páginas web, como Chrome o Edge.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    # ───────────────────────────────────────────────────────────
    return redirect(url_for('catalogo.listado'))


# ───────────────────────────────────────────────────────────
# Elemento:           Acción listado
# Comentario técnico: Atiende las peticiones GET a /gestionar-catalogo/ y muestra el catálogo con filtros opcionales.
# Función técnica:    Mostrar la lista de plantillas al Administrador (RN01 a RN03, RN08 y RN09).
# Rol arquitectónico: Acción del Controlador para consultar el catálogo.
# Diccionario:
#   - acción: función que atiende una dirección web.
#   - @catalogo_bp.route('/', methods=['GET']): decorador que conecta la dirección "/" con la función de abajo.
#   - decorador: línea que empieza con @ y le agrega un comportamiento a la función que está debajo.
#   - GET: forma de pedir una pantalla al servidor, sin enviar datos para guardar.
#   - request.args: parámetros escritos en la dirección, después del signo ?. Ejemplo: ?nombre=contrato.
#   - query string: nombre que recibe esa parte de la dirección.
#   - strip(): borra los espacios del inicio y del final de un texto.
#   - @ (decorador): línea que agrega un comportamiento a la función que está debajo.
#   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - def: palabra que crea una función; le siguen su nombre, los datos que recibe y dos puntos.
#   - listado: función que muestra el catálogo.
#   - RN1: regla de negocio (norma que el sistema debe cumplir) número 1. Solo puede acceder a la gestión del catálogo el usuario que tenga una sesión iniciada.
#   - RN2: regla de negocio (norma que el sistema debe cumplir) número 2. Solo el usuario cuyo rol sea exactamente ADMINISTRADOR puede gestionar el catálogo.
#   - RN3: regla de negocio (norma que el sistema debe cumplir) número 3. La validación debe repetirse en cada solicitud: haber sido autorizado antes no autoriza solicitudes posteriores.
#   - RN8: regla de negocio (norma que el sistema debe cumplir) número 8. La página solo se entrega tras aprobar la validación de sesión y rol, sin importar cómo llegó el usuario: menú, dirección digitada, favoritos o historial.
#   - RN9: regla de negocio (norma que el sistema debe cumplir) número 9. Cada acción del módulo (filtrar, registrar, abrir la edición, editar, cambiar estado) es una solicitud independiente y debe protegerse igual que la página.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - servidor: computador donde corre el sistema.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
#   - lista: grupo ordenado de valores que sí se puede modificar.
# ───────────────────────────────────────────────────────────
@catalogo_bp.route('/', methods=['GET'])
def listado():
    # ───────────────────────────────────────────────────────────
    # Elemento:           respuesta = requiere_rol('ADMINISTRADOR') y if respuesta: return respuesta
    # Comentario técnico: Pregunta si el usuario inició sesión y es Administrador; si no, devuelve el rechazo.
    # Función técnica:    Impedir que alguien sin permiso vea el catálogo. Este mismo patrón se repite en las cinco acciones.
    # Rol arquitectónico: Seguridad: primera instrucción de toda acción.
    # Diccionario:
    #   - requiere_rol: devuelve una respuesta de rechazo si el usuario no cumple, o None (nada) si sí cumple.
    #   - if respuesta: un valor con contenido cuenta como "verdadero"; None cuenta como "falso".
    #   - return respuesta: termina la acción y envía el rechazo al navegador.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - navegador: programa para ver páginas web, como Chrome o Edge.
    # ───────────────────────────────────────────────────────────
    respuesta = requiere_rol('ADMINISTRADOR')
    if respuesta:
        return respuesta

    # ───────────────────────────────────────────────────────────
    # Elemento:           nombre = request.args.get('nombre', '').strip()
    # Comentario técnico: Lee el texto de búsqueda de la dirección y le quita los espacios de los extremos.
    # Función técnica:    Obtener el nombre que el usuario quiere buscar.
    # Rol arquitectónico: Paso 1: lectura del filtro de nombre.
    # Diccionario:
    #   - request.args.get(...): lee un parámetro de la dirección; si no existe, usa ''.
    #   - strip(): borra los espacios del inicio y del final.
    #   - nombre: dato con un nombre: de la plantilla, del filtro o del archivo, según el lugar.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    # ───────────────────────────────────────────────────────────
    nombre = request.args.get('nombre', '').strip()

    # ───────────────────────────────────────────────────────────
    # Elemento:           categoria = request.args.get('categoria', '') y su revisión
    # Comentario técnico: Lee la categoría de la dirección y la descarta si no es una de las permitidas.
    # Función técnica:    Impedir que alguien escriba a mano una categoría inventada en la dirección.
    # Rol arquitectónico: Paso 2: lectura segura del filtro de categoría.
    # Diccionario:
    #   - not in: pregunta "¿este valor NO está dentro de este grupo?".
    #   - Plantilla.CATEGORIAS_VALIDAS: tupla con las seis categorías autorizadas.
    #   - '' (texto vacío): significa "sin filtro".
    #   - categoria: dato con la categoría.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - request: lo que envió el navegador.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - args: parámetros escritos en la dirección.
    #   - get: busca un valor y, si no existe, entrega el valor indicado o None.
    #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    #   - navegador: programa para ver páginas web, como Chrome o Edge.
    #   - tupla: grupo ordenado de valores que no se puede modificar.
    # ───────────────────────────────────────────────────────────
    categoria = request.args.get('categoria', '')
    if categoria not in Plantilla.CATEGORIAS_VALIDAS:
        categoria = ''

    # ───────────────────────────────────────────────────────────
    # Elemento:           estado = request.args.get('estado', '') y su revisión
    # Comentario técnico: Lee el estado de la dirección y lo descarta si no es ACTIVO ni INACTIVO.
    # Función técnica:    Impedir que alguien escriba a mano un estado inventado en la dirección.
    # Rol arquitectónico: Paso 3: lectura segura del filtro de estado.
    # Diccionario:
    #   - Plantilla.ESTADOS_VALIDOS: tupla con "ACTIVO" e "INACTIVO".
    #   - '' (texto vacío): significa "sin filtro".
    #   - estado: dato con el estado ACTIVO o INACTIVO.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - request: lo que envió el navegador.
    #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    #   - args: parámetros escritos en la dirección.
    #   - get: busca un valor y, si no existe, entrega el valor indicado o None.
    #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    #   - not: invierte una condición.
    #   - in: pregunta si un valor está dentro de un grupo; en un for indica de dónde se toman los elementos.
    #   - navegador: programa para ver páginas web, como Chrome o Edge.
    #   - tupla: grupo ordenado de valores que no se puede modificar.
    # ───────────────────────────────────────────────────────────
    estado = request.args.get('estado', '')
    if estado not in Plantilla.ESTADOS_VALIDOS:
        estado = ''

    # ───────────────────────────────────────────────────────────
    # Elemento:           return _preparar_pagina(filtros={...})
    # Comentario técnico: Arma la pantalla del catálogo usando los tres filtros ya revisados.
    # Función técnica:    Entregar al navegador la lista de plantillas filtrada.
    # Rol arquitectónico: Paso 4: respuesta final de la acción.
    # Diccionario:
    #   - _preparar_pagina: función de apoyo que arma la pantalla.
    #   - filtros={...}: diccionario con 'nombre', 'categoria' y 'estado'.
    #   - return: termina la función y entrega un resultado a quien la llamó.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - nombre: dato con un nombre: de la plantilla, del filtro o del archivo, según el lugar.
    #   - categoria: dato con la categoría.
    #   - estado: dato con el estado ACTIVO o INACTIVO.
    #   - navegador: programa para ver páginas web, como Chrome o Edge.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    #   - diccionario: colección de pares formados por una etiqueta y su dato.
    #   - lista: grupo ordenado de valores que sí se puede modificar.
    # ───────────────────────────────────────────────────────────
    return _preparar_pagina(filtros={'nombre': nombre, 'categoria': categoria, 'estado': estado})


# ───────────────────────────────────────────────────────────
# Elemento:           Acción registrar
# Comentario técnico: Atiende las peticiones POST a /gestionar-catalogo/registrar para crear una plantilla nueva.
# Función técnica:    Validar los datos, guardar los dos archivos y guardar la plantilla en la base de datos (RN45 a RN49).
# Rol arquitectónico: Acción del Controlador para crear registros.
# Diccionario:
#   - POST: forma de enviar datos de un formulario al servidor para guardarlos.
#   - session: memoria temporal de cada usuario que inició sesión.
#   - validar_todo: método del Modelo que revisa todos los datos y archivos sin guardar nada.
#   - registrar: método del Modelo que inserta la plantilla en la base de datos.
#   - compensación: si un paso falla, deshacer los anteriores (aquí, borrar los archivos ya guardados).
#   - FA-22, FA-23, FA-24, FP-01: mensajes de flujos alternos y principal del CU-04.
#   - @ (decorador): línea que agrega un comportamiento a la función que está debajo.
#   - catalogo_bp: grupo de rutas del catálogo.
#   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
#   - route: conecta una dirección con la función de abajo.
#   - methods: formas de envío que acepta la ruta: GET o POST.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - def: palabra que crea una función; le siguen su nombre, los datos que recibe y dos puntos.
#   - RN45: regla de negocio (norma que el sistema debe cumplir) número 45. Las validaciones de las Actividades 9 a 15 se ejecutan primero en el navegador, cuando este puede comprobarlas, para responder de inmediato, y se repiten en el servidor, que es quien decide.
#   - RN46: regla de negocio (norma que el sistema debe cumplir) número 46. La combinación Nombre + Versión no puede repetirse entre plantillas. No se distinguen mayúsculas de minúsculas en letras sin tilde; en letras con tilde sí se distinguen: "Educación" y "EDUCACIÓN" se consideran diferentes. Se ignoran los espacios al inicio y al final. El mismo nombre con otra versión es válido.
#   - RN47: regla de negocio (norma que el sistema debe cumplir) número 47. Los archivos se guardan con un nombre generado por el Sistema, no con el nombre original. El Word va en una carpeta privada del servidor, inaccesible desde el navegador. La portada va en la carpeta pública de imágenes de plantillas.
#   - RN48: regla de negocio (norma que el sistema debe cumplir) número 48. Cada plantilla se registra con: Nombre, Versión, Descripción, Categoría, Precio, el Estado elegido por el Administrador, la referencia al archivo Word, la referencia a la portada, y la fecha y hora de registro asignadas por el Sistema. Los textos se guardan sin espacios al inicio ni al final.
#   - RN49: regla de negocio (norma que el sistema debe cumplir) número 49. Tras registrar, el Administrador debe ver un mensaje de confirmación y el listado actualizado con la nueva plantilla, sin filtros aplicados.
#   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - navegador: programa para ver páginas web, como Chrome o Edge.
#   - servidor: computador donde corre el sistema.
#   - base de datos: lugar organizado donde se guarda la información.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
#   - método: acción con nombre que sabe realizar un elemento del programa.
#   - ruta: dirección de un archivo o dirección web que atiende el sistema.
#   - CU-04: caso de uso número 4, Gestionar catálogo.
# ───────────────────────────────────────────────────────────
@catalogo_bp.route('/registrar', methods=['POST'])
def registrar():
    # ───────────────────────────────────────────────────────────
    # Elemento:           respuesta = requiere_rol('ADMINISTRADOR') y if respuesta: return respuesta
    # Comentario técnico: Comprueba que el usuario sea Administrador; si no, devuelve el rechazo.
    # Función técnica:    Impedir que alguien sin permiso registre plantillas.
    # Rol arquitectónico: Seguridad: primera instrucción de la acción.
    # Diccionario:
    #   - requiere_rol: devuelve un rechazo si el usuario no cumple, o None (nada) si sí cumple.
    #   - respuesta: respuesta que se enviará al navegador, o el rechazo.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    #   - return: termina la función y entrega un resultado a quien la llamó.
    #   - navegador: programa para ver páginas web, como Chrome o Edge.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    # ───────────────────────────────────────────────────────────
    respuesta = requiere_rol('ADMINISTRADOR')
    if respuesta:
        return respuesta

    # ───────────────────────────────────────────────────────────
    # Elemento:           nombre_word = None y nombre_portada = None
    # Comentario técnico: Crea dos variables vacías para los nombres de los archivos que se guardarán.
    # Función técnica:    Que el bloque except pueda borrar los archivos guardados si ocurre un error en cualquier punto.
    # Rol arquitectónico: Preparación de la compensación.
    # Diccionario:
    #   - None: significa "nada", todavía no hay archivo guardado.
    #   - variable: nombre que guarda un dato para usarlo después.
    #   - nombre_word: nombre único con el que se guarda el Word.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - nombre_portada: nombre del archivo de la portada.
    #   - compensación: deshacer lo ya hecho cuando un paso posterior falla.
    # ───────────────────────────────────────────────────────────
    nombre_word = None
    nombre_portada = None

    # ───────────────────────────────────────────────────────────
    # Elemento:           try:
    # Comentario técnico: Abre el bloque protegido de todo el proceso de registro.
    # Función técnica:    Si algo falla de forma inesperada, pasa al except en vez de dejar caer el programa.
    # Rol arquitectónico: Manejo de errores de la acción.
    # Diccionario:
    #   - try: "intenta hacer esto".
    # ───────────────────────────────────────────────────────────
    try:
        # ───────────────────────────────────────────────────────────
        # Elemento:           datos, archivo_word/pareja_word y archivo_portada/pareja_portada
        # Comentario técnico: Lee los seis campos de texto y los dos archivos del formulario.
        # Función técnica:    Reunir todo lo que el usuario envió.
        # Rol arquitectónico: Paso 1: lectura de la entrada.
        # Diccionario:
        #   - pareja: tupla (nombre original, peso en bytes) del archivo, o None si no se adjuntó.
        #   - _leer_formulario: lee los campos de texto. _leer_archivo: lee y mide un archivo.
        #   - datos: valores que se leyeron o que se van a mostrar.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - archivo_word: el archivo Word recibido, o el dato con su nombre.
        #   - pareja_word: par (nombre original, peso) del Word, o None.
        #   - _leer_archivo: función que lee y mide un archivo.
        #   - archivo_portada: archivo de imagen recibido.
        #   - pareja_portada: par (nombre original, peso) de la portada, o None.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - tupla: grupo ordenado de valores que no se puede modificar.
        # ───────────────────────────────────────────────────────────
        datos = _leer_formulario()
        archivo_word, pareja_word = _leer_archivo('archivo_word')
        archivo_portada, pareja_portada = _leer_archivo('portada')

        # ───────────────────────────────────────────────────────────
        # Elemento:           plantilla = Plantilla() y asignaciones
        # Comentario técnico: Crea una plantilla vacía, le asigna los datos y guarda quién la registra.
        # Función técnica:    Dejar la plantilla lista para validar.
        # Rol arquitectónico: Paso 2: preparación del Modelo.
        # Diccionario:
        #   - Plantilla(): crea un objeto de la clase Plantilla.
        #   - session.get('cliente_id'): lee de la sesión el número del usuario que inició sesión.
        #   - registrado_por: atributo que guarda quién creó la plantilla.
        #   - plantilla: objeto de la clase Plantilla con el que se trabaja.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - _aplicar_datos: función que copia los datos a la plantilla.
        #   - datos: valores que se leyeron o que se van a mostrar.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - clase: molde que describe datos y acciones.
        #   - objeto: elemento concreto creado a partir de un molde.
        #   - atributo: dato propio de un elemento del programa.
        #   - lista: grupo ordenado de valores que sí se puede modificar.
        # ───────────────────────────────────────────────────────────
        plantilla = Plantilla()
        _aplicar_datos(plantilla, datos)
        plantilla.registrado_por = session.get('cliente_id')

        # ───────────────────────────────────────────────────────────
        # Elemento:           valido, errores = plantilla.validar_todo(...)
        # Comentario técnico: Le pide al Modelo que revise todos los datos y los archivos, sin guardar nada.
        # Función técnica:    Saber si todo cumple las reglas y, si no, qué campo falló.
        # Rol arquitectónico: Paso 3: validación.
        # Diccionario:
        #   - es_edicion=False: indica que es una plantilla nueva, así que los dos archivos son obligatorios.
        #   - valido: True si todo está bien, False si no.
        #   - errores: diccionario con el mensaje de cada campo que falló.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - plantilla: objeto de la clase Plantilla con el que se trabaja.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - validar_todo: método del Modelo que revisa datos y archivos.
        #   - archivo_word: el archivo Word recibido, o el dato con su nombre.
        #   - pareja_word: par (nombre original, peso) del Word, o None.
        #   - portada: nombre del campo o del dato de la imagen de portada.
        #   - pareja_portada: par (nombre original, peso) de la portada, o None.
        #   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - clase: molde que describe datos y acciones.
        #   - objeto: elemento concreto creado a partir de un molde.
        #   - diccionario: colección de pares formados por una etiqueta y su dato.
        # ───────────────────────────────────────────────────────────
        valido, errores = plantilla.validar_todo(es_edicion=False, archivo_word=pareja_word, portada=pareja_portada)

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not valido: ... return _preparar_pagina(popup='nueva', ...)
        # Comentario técnico: Si la validación falló, vuelve a mostrar la ventana de registro con lo escrito y los errores.
        # Función técnica:    Dejar que el usuario corrija sin perder lo que escribió; si el fallo fue técnico, usa el mensaje FA-24.
        # Rol arquitectónico: Paso 4: salida por error de validación.
        # Diccionario:
        #   - 'servidor' in errores: pregunta si existe la clave 'servidor', que indica un fallo técnico.
        #   - popup='nueva': pide a la Vista abrir la ventana de registro.
        #   - aviso_archivo: recuerda al usuario volver a seleccionar los archivos (el navegador no los conserva).
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - not: invierte una condición.
        #   - valido: True si la validación pasó.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - MSJ_FA24: constante con el mensaje "No fue posible guardar la plantilla. Intente nuevamente o comuníquese con soporte".
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - _preparar_pagina: función que arma la pantalla del catálogo.
        #   - datos: valores que se leyeron o que se van a mostrar.
        #   - MSJ_FA22: constante con el mensaje "Vuelva a seleccionar el archivo".
        #   - FA-24: flujo alterno (caso en que algo sale mal) número 24; mensaje "No fue posible guardar la plantilla. Intente nuevamente o comuníquese con soporte".
        #   - Vista: parte del programa que se ve en pantalla.
        #   - navegador: programa para ver páginas web, como Chrome o Edge.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - clave: etiqueta con la que se busca un dato.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        # ───────────────────────────────────────────────────────────
        if not valido:
            if 'servidor' in errores:
                errores = {'servidor': MSJ_FA24}
            return _preparar_pagina(popup='nueva', datos=datos, errores=errores, aviso_archivo=MSJ_FA22)

        # ───────────────────────────────────────────────────────────
        # Elemento:           nombre_word = _nombre_unico(...) y nombre_portada = _nombre_unico(...)
        # Comentario técnico: Genera un nombre único para cada archivo usando la extensión del original.
        # Función técnica:    Evitar nombres repetidos y no usar los nombres que escribió el usuario.
        # Rol arquitectónico: Paso 5: nombres seguros.
        # Diccionario:
        #   - pareja_word[0]: el primer valor de la tupla, es decir, el nombre original.
        #   - nombre_word: nombre único con el que se guarda el Word.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - _nombre_unico: función que crea un nombre de archivo único.
        #   - nombre_portada: nombre del archivo de la portada.
        #   - pareja_portada: par (nombre original, peso) de la portada, o None.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - tupla: grupo ordenado de valores que no se puede modificar.
        # ───────────────────────────────────────────────────────────
        nombre_word = _nombre_unico(pareja_word[0])
        nombre_portada = _nombre_unico(pareja_portada[0])

        # ───────────────────────────────────────────────────────────
        # Elemento:           guardado de los dos archivos (guardado_word y guardado_portada)
        # Comentario técnico: Guarda primero el Word; solo si salió bien, guarda la portada.
        # Función técnica:    No guardar la portada si el Word ya falló.
        # Rol arquitectónico: Paso 6: escritura de archivos.
        # Diccionario:
        #   - guardado_word / guardado_portada: True si el guardado salió bien, False si no.
        #   - RUTA_WORD_PRIVADA: carpeta privada del Word. RUTA_PORTADAS: carpeta pública de portadas.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - _guardar_archivo: función que guarda un archivo y avisa si salió bien.
        #   - archivo_word: el archivo Word recibido, o el dato con su nombre.
        #   - nombre_word: nombre único con el que se guarda el Word.
        #   - False: valor "falso"; aquí significa que algo no salió bien.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - archivo_portada: archivo de imagen recibido.
        #   - RUTA_PORTADAS: carpeta pública de las portadas.
        #   - nombre_portada: nombre del archivo de la portada.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        # ───────────────────────────────────────────────────────────
        guardado_word = _guardar_archivo(archivo_word, RUTA_WORD_PRIVADA, nombre_word)
        guardado_portada = False
        if guardado_word:
            guardado_portada = _guardar_archivo(archivo_portada, RUTA_PORTADAS, nombre_portada)

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not guardado_word or not guardado_portada: ... return _preparar_pagina(...)
        # Comentario técnico: Si alguno de los dos archivos falló, borra lo que alcanzó a guardarse y muestra el mensaje FA-24.
        # Función técnica:    No dejar archivos sueltos en el disco sin plantilla asociada (compensación).
        # Rol arquitectónico: Paso 7: salida por error al guardar archivos.
        # Diccionario:
        #   - _borrar_archivo: borra un archivo y no falla si no existe.
        #   - or: palabra que significa "o".
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - not: invierte una condición.
        #   - guardado_word: True si el Word se guardó.
        #   - guardado_portada: True si la portada se guardó.
        #   - RUTA_WORD_PRIVADA: carpeta privada de los archivos Word.
        #   - nombre_word: nombre único con el que se guarda el Word.
        #   - RUTA_PORTADAS: carpeta pública de las portadas.
        #   - nombre_portada: nombre del archivo de la portada.
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - _preparar_pagina: función que arma la pantalla del catálogo.
        #   - popup: indica qué ventana abrir: nueva, editar o ninguna.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - datos: valores que se leyeron o que se van a mostrar.
        #   - errores: diccionario con los mensajes de error.
        #   - MSJ_FA24: constante con el mensaje "No fue posible guardar la plantilla. Intente nuevamente o comuníquese con soporte".
        #   - aviso_archivo: aviso para volver a seleccionar los archivos.
        #   - MSJ_FA22: constante con el mensaje "Vuelva a seleccionar el archivo".
        #   - FA-24: flujo alterno (caso en que algo sale mal) número 24; mensaje "No fue posible guardar la plantilla. Intente nuevamente o comuníquese con soporte".
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - diccionario: colección de pares formados por una etiqueta y su dato.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        #   - compensación: deshacer lo ya hecho cuando un paso posterior falla.
        # ───────────────────────────────────────────────────────────
        if not guardado_word or not guardado_portada:
            _borrar_archivo(RUTA_WORD_PRIVADA, nombre_word)
            _borrar_archivo(RUTA_PORTADAS, nombre_portada)
            return _preparar_pagina(popup='nueva', datos=datos, errores={'servidor': MSJ_FA24}, aviso_archivo=MSJ_FA22)

        # ───────────────────────────────────────────────────────────
        # Elemento:           plantilla.archivo_word, plantilla.portada y plantilla.registrar()
        # Comentario técnico: Pone los nombres únicos en la plantilla y le pide al Modelo que la guarde en la base de datos.
        # Función técnica:    Registrar la plantilla; el resultado dice si salió bien y, si no, por qué.
        # Rol arquitectónico: Paso 8: escritura en la base de datos.
        # Diccionario:
        #   - ok: True si se guardó, False si no.
        #   - codigo: código de control cuando falla, por ejemplo DUPLICADA o ERROR_BD.
        #   - plantilla: objeto de la clase Plantilla con el que se trabaja.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - archivo_word: el archivo Word recibido, o el dato con su nombre.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - nombre_word: nombre único con el que se guarda el Word.
        #   - portada: nombre del campo o del dato de la imagen de portada.
        #   - nombre_portada: nombre del archivo de la portada.
        #   - registrar: función o método que guarda una plantilla nueva.
        #   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
        #   - base de datos: lugar organizado donde se guarda la información.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - clase: molde que describe datos y acciones.
        #   - objeto: elemento concreto creado a partir de un molde.
        # ───────────────────────────────────────────────────────────
        plantilla.archivo_word = nombre_word
        plantilla.portada = nombre_portada
        ok, codigo = plantilla.registrar()

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not ok: ... return _preparar_pagina(...)
        # Comentario técnico: Si la base de datos no guardó, borra los dos archivos y muestra el mensaje que corresponde.
        # Función técnica:    Mostrar FA-23 si la plantilla estaba repetida, o FA-24 si fue otra falla.
        # Rol arquitectónico: Paso 9: salida por error de base de datos.
        # Diccionario:
        #   - Plantilla.DUPLICADA: código que significa "ya existe una plantilla con ese nombre y versión".
        #   - compensación: deshacer lo ya hecho (borrar los archivos) cuando un paso posterior falla.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - not: invierte una condición.
        #   - ok: True si la operación salió bien.
        #   - _borrar_archivo: función que borra un archivo.
        #   - RUTA_WORD_PRIVADA: carpeta privada de los archivos Word.
        #   - nombre_word: nombre único con el que se guarda el Word.
        #   - RUTA_PORTADAS: carpeta pública de las portadas.
        #   - nombre_portada: nombre del archivo de la portada.
        #   - codigo: palabra que explica por qué falló una operación.
        #   - == (dos signos igual): pregunta si dos valores son iguales.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - errores: diccionario con los mensajes de error.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - MSJ_FA23: constante con el mensaje "Ya existe una plantilla con ese nombre y esa versión. Cambie el nombre o la versión".
        #   - else: lo que se hace cuando la condición del if no se cumple.
        #   - MSJ_FA24: constante con el mensaje "No fue posible guardar la plantilla. Intente nuevamente o comuníquese con soporte".
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - _preparar_pagina: función que arma la pantalla del catálogo.
        #   - popup: indica qué ventana abrir: nueva, editar o ninguna.
        #   - datos: valores que se leyeron o que se van a mostrar.
        #   - aviso_archivo: aviso para volver a seleccionar los archivos.
        #   - MSJ_FA22: constante con el mensaje "Vuelva a seleccionar el archivo".
        #   - FA-23: flujo alterno (caso en que algo sale mal) número 23; mensaje "Ya existe una plantilla con ese nombre y esa versión. Cambie el nombre o la versión".
        #   - FA-24: flujo alterno (caso en que algo sale mal) número 24; mensaje "No fue posible guardar la plantilla. Intente nuevamente o comuníquese con soporte".
        #   - base de datos: lugar organizado donde se guarda la información.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - diccionario: colección de pares formados por una etiqueta y su dato.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        # ───────────────────────────────────────────────────────────
        if not ok:
            _borrar_archivo(RUTA_WORD_PRIVADA, nombre_word)
            _borrar_archivo(RUTA_PORTADAS, nombre_portada)
            if codigo == Plantilla.DUPLICADA:
                errores = {'version': MSJ_FA23}
            else:
                errores = {'servidor': MSJ_FA24}
            return _preparar_pagina(popup='nueva', datos=datos, errores=errores, aviso_archivo=MSJ_FA22)

        # ───────────────────────────────────────────────────────────
        # Elemento:           flash(MSJ_FP01, 'exito') y return redirect(...)
        # Comentario técnico: Guarda el aviso de éxito y lleva al usuario al listado del catálogo.
        # Función técnica:    Confirmar "Plantilla registrada correctamente" y mostrar la lista actualizada.
        # Rol arquitectónico: Paso 10: respuesta de éxito.
        # Diccionario:
        #   - flash: guarda un aviso temporal para la siguiente pantalla.
        #   - 'exito': tipo de aviso para mostrarlo como éxito.
        #   - redirect: ordena al navegador ir a otra dirección.
        #   - url_for('catalogo.listado'): calcula la dirección del listado.
        #   - MSJ_FP01: constante con el mensaje "Plantilla registrada correctamente".
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - except: bloque que se ejecuta solo si ocurrió un error dentro del try.
        #   - Exception: tipo de error más general; atrapa casi cualquier fallo.
        #   - navegador: programa para ver páginas web, como Chrome o Edge.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - lista: grupo ordenado de valores que sí se puede modificar.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        # ───────────────────────────────────────────────────────────
        flash(MSJ_FP01, 'exito')
        return redirect(url_for('catalogo.listado'))
    except Exception:
        # ───────────────────────────────────────────────────────────
        # Elemento:           except Exception: (borrados y _error_inesperado)
        # Comentario técnico: Atrapa cualquier error imprevisto, borra los archivos que se hayan guardado y llama al manejador general.
        # Función técnica:    Dejar el disco limpio y mostrar el mensaje FA-01.
        # Rol arquitectónico: Salida por error inesperado.
        # Diccionario:
        #   - Exception: tipo de error más general; atrapa casi cualquier fallo.
        #   - _error_inesperado: función de apoyo que escribe la traza y redirige al listado.
        #   - _borrar_archivo: función que borra un archivo.
        #   - RUTA_WORD_PRIVADA: carpeta privada de los archivos Word.
        #   - nombre_word: nombre único con el que se guarda el Word.
        #   - RUTA_PORTADAS: carpeta pública de las portadas.
        #   - nombre_portada: nombre del archivo de la portada.
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - FA-01: flujo alterno (caso en que algo sale mal) número 1; mensaje "No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte".
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - traza: lista de los pasos que llevaron a un error.
        # ───────────────────────────────────────────────────────────
        _borrar_archivo(RUTA_WORD_PRIVADA, nombre_word)
        _borrar_archivo(RUTA_PORTADAS, nombre_portada)
        return _error_inesperado()



# >>> INICIO ADENDO ELIMINAR PLANTILLA (RN57)
# ───────────────────────────────────────────────────────────
# Elemento:           @catalogo_bp.route('/eliminar/<id_texto>', methods=['POST']) y def eliminar(id_texto)
# Comentario técnico: Ruta POST exclusiva del Administrador que recibe el identificador de la plantilla, valida permisos/ID y delega la eliminación en Plantilla.eliminar().
# Función técnica:    Rechaza la eliminación si un cliente ya compró la plantilla (TIENE_COMPRAS); si el borrado en BD tiene éxito, elimina también el archivo Word y la portada en disco.
# Rol arquitectónico: Acción del Controlador que materializa RN57 con protección definitiva en el servidor y limpieza de archivos sin huérfanos.
# Diccionario:        Ruta administrativa que elimina una plantilla únicamente cuando ningún cliente la ha comprado.
# ───────────────────────────────────────────────────────────
@catalogo_bp.route('/eliminar/<id_texto>', methods=['POST'])
def eliminar(id_texto):
    respuesta = requiere_rol('ADMINISTRADOR')
    if respuesta:
        return respuesta

    try:
        id_plantilla = _convertir_id(id_texto)
        if id_plantilla is None:
            flash(MSJ_FA27, 'excepcion')
            return _sin_cache(make_response(redirect(url_for('catalogo.listado'))))

        plantilla = Plantilla()
        plantilla.id = id_plantilla
        ok, codigo = plantilla.eliminar()

        if not ok:
            if codigo == Plantilla.NO_EXISTE:
                flash(MSJ_FA27, 'excepcion')
            elif codigo == Plantilla.TIENE_COMPRAS:
                flash(
                    'No es posible eliminar esta plantilla porque ya tiene compras registradas. Solo puede cambiar su estado.',
                    'excepcion',
                )
            else:
                flash(
                    'No fue posible eliminar la plantilla. Intente nuevamente o comuníquese con soporte',
                    'excepcion',
                )
            return _sin_cache(make_response(redirect(url_for('catalogo.listado'))))

        _borrar_archivo(RUTA_WORD_PRIVADA, plantilla.archivo_word)
        _borrar_archivo(RUTA_PORTADAS, plantilla.portada)
        flash(
            f'La plantilla {plantilla.nombre} versión {plantilla.version} fue eliminada correctamente',
            'exito',
        )
        return _sin_cache(make_response(redirect(url_for('catalogo.listado'))))
    except Exception:
        return _error_inesperado()
# <<< FIN ADENDO ELIMINAR PLANTILLA (RN57)


# ───────────────────────────────────────────────────────────
# Elemento:           Acción abrir_edicion
# Comentario técnico: Atiende las peticiones GET a /gestionar-catalogo/editar/<id_texto> y abre la ventana de edición con los datos cargados.
# Función técnica:    Buscar la plantilla pedida y mostrarla lista para editar (RN50).
# Rol arquitectónico: Acción del Controlador que prepara la pantalla de edición.
# Diccionario:
#   - <id_texto>: parte variable de la dirección; si se pide /editar/15, id_texto vale "15".
#   - cargar_por_id: método del Modelo que busca una plantilla por su número y copia sus datos al objeto.
#   - ok: True si la plantilla se cargó, False si no.
#   - codigo: código de control cuando falla; por ejemplo NO_EXISTE.
#   - @ (decorador): línea que agrega un comportamiento a la función que está debajo.
#   - catalogo_bp: grupo de rutas del catálogo.
#   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
#   - route: conecta una dirección con la función de abajo.
#   - methods: formas de envío que acepta la ruta: GET o POST.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - def: palabra que crea una función; le siguen su nombre, los datos que recibe y dos puntos.
#   - abrir_edicion: función que abre la edición.
#   - RN50: regla de negocio (norma que el sistema debe cumplir) número 50. Cada fila del listado debe tener el botón "Editar", que abre el formulario emergente con el título "Editar plantilla" y los datos actuales de esa plantilla.
#   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
#   - método: acción con nombre que sabe realizar un elemento del programa.
#   - objeto: elemento concreto creado a partir de un molde.
#   - lista: grupo ordenado de valores que sí se puede modificar.
#   - variable: nombre que guarda un dato.
#   - ruta: dirección de un archivo o dirección web que atiende el sistema.
# ───────────────────────────────────────────────────────────
@catalogo_bp.route('/editar/<id_texto>', methods=['GET'])
def abrir_edicion(id_texto):
    # ───────────────────────────────────────────────────────────
    # Elemento:           respuesta = requiere_rol('ADMINISTRADOR') y if respuesta: return respuesta
    # Comentario técnico: Comprueba que el usuario sea Administrador; si no, devuelve el rechazo.
    # Función técnica:    Impedir que alguien sin permiso abra la edición.
    # Rol arquitectónico: Seguridad: primera instrucción de la acción.
    # Diccionario:
    #   - requiere_rol: devuelve un rechazo si el usuario no cumple, o None (nada) si sí cumple.
    #   - respuesta: respuesta que se enviará al navegador, o el rechazo.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    #   - return: termina la función y entrega un resultado a quien la llamó.
    #   - navegador: programa para ver páginas web, como Chrome o Edge.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    # ───────────────────────────────────────────────────────────
    respuesta = requiere_rol('ADMINISTRADOR')
    if respuesta:
        return respuesta

    # ───────────────────────────────────────────────────────────
    # Elemento:           try:
    # Comentario técnico: Abre el bloque protegido de la acción.
    # Función técnica:    Si algo falla de forma inesperada, pasa al except.
    # Rol arquitectónico: Manejo de errores de la acción.
    # Diccionario:
    #   - try: "intenta hacer esto".
    # ───────────────────────────────────────────────────────────
    try:
        # ───────────────────────────────────────────────────────────
        # Elemento:           id_plantilla = _convertir_id(id_texto) y su revisión
        # Comentario técnico: Convierte el texto del identificador a número; si no es válido, avisa con FA-25 y vuelve al listado.
        # Función técnica:    Evitar buscar en la base de datos con un identificador raro.
        # Rol arquitectónico: Paso 1: revisión del identificador.
        # Diccionario:
        #   - _convertir_id: devuelve un número entero, o None si el texto no es válido.
        #   - FA-25: flujo alterno 25, la plantilla no existe.
        #   - id_plantilla: identificador ya convertido en número.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - id_texto: identificador que llega como texto en la dirección.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - is: pregunta si un dato es exactamente cierto valor; se usa sobre todo con None.
        #   - None: valor que significa "nada".
        #   - flash: guarda un aviso para la siguiente pantalla.
        #   - MSJ_FA25: constante con el mensaje "La plantilla solicitada no existe".
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - redirect: ordena al navegador ir a otra dirección.
        #   - url_for: calcula la dirección de una función.
        #   - navegador: programa para ver páginas web, como Chrome o Edge.
        #   - base de datos: lugar organizado donde se guarda la información.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        # ───────────────────────────────────────────────────────────
        id_plantilla = _convertir_id(id_texto)
        if id_plantilla is None:
            flash(MSJ_FA25, 'excepcion')
            return redirect(url_for('catalogo.listado'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           plantilla = Plantilla() y plantilla.cargar_por_id(id_plantilla)
        # Comentario técnico: Crea una plantilla vacía y le pide al Modelo que cargue la que tiene ese número.
        # Función técnica:    Obtener los datos guardados de la plantilla que se va a editar.
        # Rol arquitectónico: Paso 2: consulta al Modelo.
        # Diccionario:
        #   - ok, codigo: se obtienen al desempaquetar la tupla que devuelve el método.
        #   - plantilla: objeto de la clase Plantilla con el que se trabaja.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - Plantilla: clase del Modelo que representa una plantilla legal.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - cargar_por_id: método del Modelo que busca una plantilla por su número.
        #   - id_plantilla: identificador ya convertido en número.
        #   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - clase: molde que describe datos y acciones.
        #   - objeto: elemento concreto creado a partir de un molde.
        #   - tupla: grupo ordenado de valores que no se puede modificar.
        # ───────────────────────────────────────────────────────────
        plantilla = Plantilla()
        ok, codigo = plantilla.cargar_por_id(id_plantilla)

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not ok: ... flash(...) ... return redirect(...)
        # Comentario técnico: Si no se pudo cargar, avisa FA-25 (no existe) o FA-01 (falla de base de datos) y vuelve al listado.
        # Función técnica:    Informar al usuario la causa del problema con un mensaje claro.
        # Rol arquitectónico: Paso 3: salida por error.
        # Diccionario:
        #   - Plantilla.NO_EXISTE: código que significa "no se encontró ese registro".
        #   - flash: guarda un aviso temporal para la siguiente pantalla.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - not: invierte una condición.
        #   - ok: True si la operación salió bien.
        #   - codigo: palabra que explica por qué falló una operación.
        #   - == (dos signos igual): pregunta si dos valores son iguales.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - MSJ_FA25: constante con el mensaje "La plantilla solicitada no existe".
        #   - else: lo que se hace cuando la condición del if no se cumple.
        #   - MSJ_FA01: constante con el mensaje "No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte".
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - redirect: ordena al navegador ir a otra dirección.
        #   - url_for: calcula la dirección de una función.
        #   - FA-01: flujo alterno (caso en que algo sale mal) número 1; mensaje "No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte".
        #   - FA-25: flujo alterno (caso en que algo sale mal) número 25; mensaje "La plantilla solicitada no existe".
        #   - navegador: programa para ver páginas web, como Chrome o Edge.
        #   - base de datos: lugar organizado donde se guarda la información.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        # ───────────────────────────────────────────────────────────
        if not ok:
            if codigo == Plantilla.NO_EXISTE:
                flash(MSJ_FA25, 'excepcion')
            else:
                flash(MSJ_FA01, 'excepcion')
            return redirect(url_for('catalogo.listado'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           datos = {...} y edicion = {...}
        # Comentario técnico: Arma dos diccionarios: uno con los datos para llenar el formulario y otro con el id y los nombres de los archivos.
        # Función técnica:    Mostrar el formulario ya lleno y recordar qué archivos tiene la plantilla ahora.
        # Rol arquitectónico: Paso 4: datos para la Vista.
        # Diccionario:
        #   - str(plantilla.precio): convierte el precio (número) en texto para el campo del formulario.
        #   - edicion: datos de apoyo de la edición; no se muestran como campos.
        #   - datos: valores que se leyeron o que se van a mostrar.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - nombre: dato con un nombre: de la plantilla, del filtro o del archivo, según el lugar.
        #   - version: dato con la versión de la plantilla.
        #   - descripcion: dato con la descripción.
        #   - categoria: dato con la categoría.
        #   - estado: dato con el estado ACTIVO o INACTIVO.
        #   - id: número que identifica a la plantilla.
        #   - archivo_word: el archivo Word recibido, o el dato con su nombre.
        #   - portada: nombre del campo o del dato de la imagen de portada.
        #   - Vista: parte del programa que se ve en pantalla.
        #   - diccionario: colección de pares formados por una etiqueta y su dato.
        # ───────────────────────────────────────────────────────────
        datos = {
            'nombre': plantilla.nombre,
            'version': plantilla.version,
            'descripcion': plantilla.descripcion,
            'categoria': plantilla.categoria,
            'precio': str(plantilla.precio),
            'estado': plantilla.estado
        }
        edicion = {
            'id': plantilla.id,
            'archivo_word': plantilla.archivo_word,
            'portada': plantilla.portada
        }

        # ───────────────────────────────────────────────────────────
        # Elemento:           return _preparar_pagina(popup='editar', datos=datos, edicion=edicion)
        # Comentario técnico: Arma la pantalla del catálogo con la ventana de edición abierta y los datos cargados.
        # Función técnica:    Entregar al navegador la pantalla lista para editar.
        # Rol arquitectónico: Paso 5: respuesta final de la acción.
        # Diccionario:
        #   - popup='editar': pide a la Vista abrir la ventana de edición.
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - _preparar_pagina: función que arma la pantalla del catálogo.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - datos: valores que se leyeron o que se van a mostrar.
        #   - edicion: datos de apoyo de la plantilla que se edita.
        #   - except: bloque que se ejecuta solo si ocurrió un error dentro del try.
        #   - Exception: tipo de error más general; atrapa casi cualquier fallo.
        #   - Vista: parte del programa que se ve en pantalla.
        #   - navegador: programa para ver páginas web, como Chrome o Edge.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - lista: grupo ordenado de valores que sí se puede modificar.
        # ───────────────────────────────────────────────────────────
        return _preparar_pagina(popup='editar', datos=datos, edicion=edicion)
    except Exception:
        # ───────────────────────────────────────────────────────────
        # Elemento:           except Exception: return _error_inesperado()
        # Comentario técnico: Atrapa cualquier error imprevisto y llama al manejador general.
        # Función técnica:    Mostrar el mensaje FA-01 y dejar la traza en la consola.
        # Rol arquitectónico: Salida por error inesperado.
        # Diccionario:
        #   - Exception: tipo de error más general; atrapa casi cualquier fallo.
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - _error_inesperado: función que atiende un error no previsto.
        #   - FA-01: flujo alterno (caso en que algo sale mal) número 1; mensaje "No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte".
        #   - consola: ventana de texto donde el programa muestra mensajes técnicos.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - traza: lista de los pasos que llevaron a un error.
        # ───────────────────────────────────────────────────────────
        return _error_inesperado()



# >>> INICIO ADENDO ELIMINAR PLANTILLA (RN57)
# ───────────────────────────────────────────────────────────
# Elemento:           @catalogo_bp.route('/eliminar/<id_texto>', methods=['POST']) y def eliminar(id_texto)
# Comentario técnico: Ruta POST exclusiva del Administrador que recibe el identificador de la plantilla, valida permisos/ID y delega la eliminación en Plantilla.eliminar().
# Función técnica:    Rechaza la eliminación si un cliente ya compró la plantilla (TIENE_COMPRAS); si el borrado en BD tiene éxito, elimina también el archivo Word y la portada en disco.
# Rol arquitectónico: Acción del Controlador que materializa RN57 con protección definitiva en el servidor y limpieza de archivos sin huérfanos.
# Diccionario:        Ruta administrativa que elimina una plantilla únicamente cuando ningún cliente la ha comprado.
# ───────────────────────────────────────────────────────────
@catalogo_bp.route('/eliminar/<id_texto>', methods=['POST'])
def eliminar(id_texto):
    respuesta = requiere_rol('ADMINISTRADOR')
    if respuesta:
        return respuesta

    try:
        id_plantilla = _convertir_id(id_texto)
        if id_plantilla is None:
            flash(MSJ_FA27, 'excepcion')
            return _sin_cache(make_response(redirect(url_for('catalogo.listado'))))

        plantilla = Plantilla()
        plantilla.id = id_plantilla
        ok, codigo = plantilla.eliminar()

        if not ok:
            if codigo == Plantilla.NO_EXISTE:
                flash(MSJ_FA27, 'excepcion')
            elif codigo == Plantilla.TIENE_COMPRAS:
                flash(
                    'No es posible eliminar esta plantilla porque ya tiene compras registradas. Solo puede cambiar su estado.',
                    'excepcion',
                )
            else:
                flash(
                    'No fue posible eliminar la plantilla. Intente nuevamente o comuníquese con soporte',
                    'excepcion',
                )
            return _sin_cache(make_response(redirect(url_for('catalogo.listado'))))

        _borrar_archivo(RUTA_WORD_PRIVADA, plantilla.archivo_word)
        _borrar_archivo(RUTA_PORTADAS, plantilla.portada)
        flash(
            f'La plantilla {plantilla.nombre} versión {plantilla.version} fue eliminada correctamente',
            'exito',
        )
        return _sin_cache(make_response(redirect(url_for('catalogo.listado'))))
    except Exception:
        return _error_inesperado()
# <<< FIN ADENDO ELIMINAR PLANTILLA (RN57)


# ───────────────────────────────────────────────────────────
# Elemento:           Acción guardar_edicion
# Comentario técnico: Atiende las peticiones POST a /gestionar-catalogo/editar/<id_texto>/guardar para guardar los cambios de una plantilla.
# Función técnica:    Validar, reemplazar los archivos si el usuario subió nuevos, actualizar la base de datos y limpiar si algo falla (RN51 a RN54).
# Rol arquitectónico: Acción del Controlador para actualizar registros.
# Diccionario:
#   - POST: forma de enviar datos de un formulario al servidor para guardarlos.
#   - actualizar: método del Modelo que guarda los cambios de la plantilla en la base de datos.
#   - word_anterior / portada_anterior: nombres de los archivos que tenía la plantilla antes de la edición.
#   - nuevo_word / nuevo_portada: nombres de los archivos nuevos, si el usuario subió otros.
#   - compensación: deshacer lo ya hecho cuando un paso posterior falla.
#   - Importante: los archivos viejos solo se borran al final, cuando la base de datos ya confirmó el cambio.
#   - @ (decorador): línea que agrega un comportamiento a la función que está debajo.
#   - catalogo_bp: grupo de rutas del catálogo.
#   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
#   - route: conecta una dirección con la función de abajo.
#   - methods: formas de envío que acepta la ruta: GET o POST.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - def: palabra que crea una función; le siguen su nombre, los datos que recibe y dos puntos.
#   - guardar_edicion: función que guarda la edición.
#   - id_texto: identificador que llega como texto en la dirección.
#   - RN51: regla de negocio (norma que el sistema debe cumplir) número 51. En la edición, el archivo Word y la portada son opcionales. Si no se selecciona uno, se conserva el actual. Si se selecciona, reemplaza al actual.
#   - RN52: regla de negocio (norma que el sistema debe cumplir) número 52. Al editar se aplican las validaciones de las Actividades 9 a 17, con dos diferencias: los archivos solo se validan si se seleccionan, y la unicidad de Nombre + Versión excluye a la propia plantilla.
#   - RN53: regla de negocio (norma que el sistema debe cumplir) número 53. Si se reemplaza un archivo, el anterior se elimina del servidor solo después de actualizar los datos con éxito. La fecha de registro original no cambia.
#   - RN54: regla de negocio (norma que el sistema debe cumplir) número 54. Tras guardar, el Administrador debe ver un mensaje de confirmación y el listado actualizado, sin filtros aplicados.
#   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - servidor: computador donde corre el sistema.
#   - base de datos: lugar organizado donde se guarda la información.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
#   - método: acción con nombre que sabe realizar un elemento del programa.
#   - ruta: dirección de un archivo o dirección web que atiende el sistema.
# ───────────────────────────────────────────────────────────
@catalogo_bp.route('/editar/<id_texto>/guardar', methods=['POST'])
def guardar_edicion(id_texto):
    # ───────────────────────────────────────────────────────────
    # Elemento:           respuesta = requiere_rol('ADMINISTRADOR') y if respuesta: return respuesta
    # Comentario técnico: Comprueba que el usuario sea Administrador; si no, devuelve el rechazo.
    # Función técnica:    Impedir que alguien sin permiso guarde cambios.
    # Rol arquitectónico: Seguridad: primera instrucción de la acción.
    # Diccionario:
    #   - requiere_rol: devuelve un rechazo si el usuario no cumple, o None (nada) si sí cumple.
    #   - respuesta: respuesta que se enviará al navegador, o el rechazo.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    #   - return: termina la función y entrega un resultado a quien la llamó.
    #   - navegador: programa para ver páginas web, como Chrome o Edge.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    # ───────────────────────────────────────────────────────────
    respuesta = requiere_rol('ADMINISTRADOR')
    if respuesta:
        return respuesta

    # ───────────────────────────────────────────────────────────
    # Elemento:           nuevo_word = None y nuevo_portada = None
    # Comentario técnico: Crea dos variables vacías para los nombres de archivos nuevos.
    # Función técnica:    Que el bloque except sepa qué archivos nuevos borrar si algo falla.
    # Rol arquitectónico: Preparación de la compensación.
    # Diccionario:
    #   - None: significa "nada", todavía no se subió archivo nuevo.
    #   - nuevo_word: nombre único del Word nuevo, o None.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - nuevo_portada: nombre único de la portada nueva, o None.
    #   - variable: nombre que guarda un dato.
    #   - compensación: deshacer lo ya hecho cuando un paso posterior falla.
    # ───────────────────────────────────────────────────────────
    nuevo_word = None
    nuevo_portada = None

    # ───────────────────────────────────────────────────────────
    # Elemento:           try:
    # Comentario técnico: Abre el bloque protegido de toda la edición.
    # Función técnica:    Si algo falla de forma inesperada, pasa al except.
    # Rol arquitectónico: Manejo de errores de la acción.
    # Diccionario:
    #   - try: "intenta hacer esto".
    # ───────────────────────────────────────────────────────────
    try:
        # ───────────────────────────────────────────────────────────
        # Elemento:           id_plantilla = _convertir_id(id_texto) y su revisión
        # Comentario técnico: Convierte el identificador a número; si no es válido, avisa con FA-25 y vuelve al listado.
        # Función técnica:    Evitar buscar en la base de datos con un identificador raro.
        # Rol arquitectónico: Paso 1: revisión del identificador.
        # Diccionario:
        #   - _convertir_id: devuelve un número entero, o None si el texto no es válido.
        #   - id_plantilla: identificador ya convertido en número.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - id_texto: identificador que llega como texto en la dirección.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - is: pregunta si un dato es exactamente cierto valor; se usa sobre todo con None.
        #   - None: valor que significa "nada".
        #   - flash: guarda un aviso para la siguiente pantalla.
        #   - MSJ_FA25: constante con el mensaje "La plantilla solicitada no existe".
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - redirect: ordena al navegador ir a otra dirección.
        #   - url_for: calcula la dirección de una función.
        #   - FA-25: flujo alterno (caso en que algo sale mal) número 25; mensaje "La plantilla solicitada no existe".
        #   - navegador: programa para ver páginas web, como Chrome o Edge.
        #   - base de datos: lugar organizado donde se guarda la información.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        # ───────────────────────────────────────────────────────────
        id_plantilla = _convertir_id(id_texto)
        if id_plantilla is None:
            flash(MSJ_FA25, 'excepcion')
            return redirect(url_for('catalogo.listado'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           plantilla.cargar_por_id(id_plantilla) y su revisión
        # Comentario técnico: Carga la plantilla actual; si no se puede, avisa FA-25 o FA-01 y vuelve al listado.
        # Función técnica:    Conservar los datos que no se editan y conocer los archivos actuales.
        # Rol arquitectónico: Paso 2: carga del registro existente.
        # Diccionario:
        #   - Plantilla.NO_EXISTE: código que significa "no se encontró ese registro".
        #   - plantilla: objeto de la clase Plantilla con el que se trabaja.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - ok: True si la operación salió bien.
        #   - codigo: palabra que explica por qué falló una operación.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - cargar_por_id: método del Modelo que busca una plantilla por su número.
        #   - id_plantilla: identificador ya convertido en número.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - not: invierte una condición.
        #   - == (dos signos igual): pregunta si dos valores son iguales.
        #   - flash: guarda un aviso para la siguiente pantalla.
        #   - MSJ_FA25: constante con el mensaje "La plantilla solicitada no existe".
        #   - else: lo que se hace cuando la condición del if no se cumple.
        #   - MSJ_FA01: constante con el mensaje "No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte".
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - redirect: ordena al navegador ir a otra dirección.
        #   - url_for: calcula la dirección de una función.
        #   - FA-01: flujo alterno (caso en que algo sale mal) número 1; mensaje "No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte".
        #   - FA-25: flujo alterno (caso en que algo sale mal) número 25; mensaje "La plantilla solicitada no existe".
        #   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
        #   - navegador: programa para ver páginas web, como Chrome o Edge.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - clase: molde que describe datos y acciones.
        #   - objeto: elemento concreto creado a partir de un molde.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        # ───────────────────────────────────────────────────────────
        plantilla = Plantilla()
        ok, codigo = plantilla.cargar_por_id(id_plantilla)
        if not ok:
            if codigo == Plantilla.NO_EXISTE:
                flash(MSJ_FA25, 'excepcion')
            else:
                flash(MSJ_FA01, 'excepcion')
            return redirect(url_for('catalogo.listado'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           word_anterior, portada_anterior y edicion
        # Comentario técnico: Guarda los nombres de los archivos actuales antes de cualquier cambio.
        # Función técnica:    Poder borrar los archivos viejos al final, solo si el cambio se confirma.
        # Rol arquitectónico: Paso 3: respaldo de nombres.
        # Diccionario:
        #   - edicion: diccionario con id y nombres de archivos, para volver a mostrar la ventana de edición.
        #   - word_anterior: nombre del Word que tenía la plantilla antes de editar.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - plantilla: objeto de la clase Plantilla con el que se trabaja.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - archivo_word: el archivo Word recibido, o el dato con su nombre.
        #   - portada_anterior: nombre de la portada que tenía la plantilla antes de editar.
        #   - portada: nombre del campo o del dato de la imagen de portada.
        #   - id: número que identifica a la plantilla.
        #   - clase: molde que describe datos y acciones.
        #   - objeto: elemento concreto creado a partir de un molde.
        #   - diccionario: colección de pares formados por una etiqueta y su dato.
        # ───────────────────────────────────────────────────────────
        word_anterior = plantilla.archivo_word
        portada_anterior = plantilla.portada
        edicion = {'id': plantilla.id, 'archivo_word': word_anterior, 'portada': portada_anterior}

        # ───────────────────────────────────────────────────────────
        # Elemento:           datos, _aplicar_datos y lectura de archivos opcionales
        # Comentario técnico: Lee el formulario, pone los datos nuevos en la plantilla y lee los archivos si el usuario subió alguno.
        # Función técnica:    Preparar la plantilla con los cambios, todavía sin guardar.
        # Rol arquitectónico: Paso 4: lectura de la entrada.
        # Diccionario:
        #   - opcionales: en la edición, el usuario puede dejar los archivos como estaban.
        #   - (None, None): resultado de _leer_archivo cuando no se adjuntó archivo.
        #   - datos: valores que se leyeron o que se van a mostrar.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - _leer_formulario: función que lee los campos de texto.
        #   - _aplicar_datos: función que copia los datos a la plantilla.
        #   - plantilla: objeto de la clase Plantilla con el que se trabaja.
        #   - archivo_word: el archivo Word recibido, o el dato con su nombre.
        #   - pareja_word: par (nombre original, peso) del Word, o None.
        #   - _leer_archivo: función que lee y mide un archivo.
        #   - archivo_portada: archivo de imagen recibido.
        #   - pareja_portada: par (nombre original, peso) de la portada, o None.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - clase: molde que describe datos y acciones.
        #   - objeto: elemento concreto creado a partir de un molde.
        # ───────────────────────────────────────────────────────────
        datos = _leer_formulario()
        _aplicar_datos(plantilla, datos)
        archivo_word, pareja_word = _leer_archivo('archivo_word')
        archivo_portada, pareja_portada = _leer_archivo('portada')

        # ───────────────────────────────────────────────────────────
        # Elemento:           aviso = MSJ_FA22 if (...) else None
        # Comentario técnico: Decide si se mostrará el aviso "Vuelva a seleccionar el archivo".
        # Función técnica:    Mostrar el aviso solo si el usuario había subido algún archivo nuevo.
        # Rol arquitectónico: Paso 5: aviso opcional.
        # Diccionario:
        #   - A if condición else B: elige A si la condición es verdadera y B si es falsa.
        #   - is not None: pregunta "¿llegó algo?".
        #   - aviso: el aviso de archivos, o None.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - MSJ_FA22: constante con el mensaje "Vuelva a seleccionar el archivo".
        #   - pareja_word: par (nombre original, peso) del Word, o None.
        #   - or: basta con que una de las condiciones sea verdadera.
        #   - pareja_portada: par (nombre original, peso) de la portada, o None.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        # ───────────────────────────────────────────────────────────
        aviso = MSJ_FA22 if (pareja_word is not None or pareja_portada is not None) else None

        # ───────────────────────────────────────────────────────────
        # Elemento:           valido, errores = plantilla.validar_todo(es_edicion=True, ...)
        # Comentario técnico: Pide al Modelo revisar los datos y solo los archivos que se subieron.
        # Función técnica:    Saber si los cambios cumplen las reglas.
        # Rol arquitectónico: Paso 6: validación.
        # Diccionario:
        #   - es_edicion=True: indica que se edita una plantilla existente; los archivos son opcionales.
        #   - valido: True si la validación pasó.
        #   - errores: diccionario con los mensajes de error.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - plantilla: objeto de la clase Plantilla con el que se trabaja.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - validar_todo: método del Modelo que revisa datos y archivos.
        #   - archivo_word: el archivo Word recibido, o el dato con su nombre.
        #   - pareja_word: par (nombre original, peso) del Word, o None.
        #   - portada: nombre del campo o del dato de la imagen de portada.
        #   - pareja_portada: par (nombre original, peso) de la portada, o None.
        #   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - clase: molde que describe datos y acciones.
        #   - objeto: elemento concreto creado a partir de un molde.
        #   - diccionario: colección de pares formados por una etiqueta y su dato.
        # ───────────────────────────────────────────────────────────
        valido, errores = plantilla.validar_todo(es_edicion=True, archivo_word=pareja_word, portada=pareja_portada)

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not valido: ... return _preparar_pagina(popup='editar', ...)
        # Comentario técnico: Si la validación falló, vuelve a mostrar la ventana de edición con lo escrito y los errores.
        # Función técnica:    Dejar que el usuario corrija sin perder lo que escribió; si el fallo fue técnico usa el mensaje FA-26.
        # Rol arquitectónico: Paso 7: salida por error de validación.
        # Diccionario:
        #   - 'servidor' in errores: pregunta si existe la clave 'servidor', que indica un fallo técnico.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - not: invierte una condición.
        #   - valido: True si la validación pasó.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - MSJ_FA26: constante con el mensaje "No fue posible guardar los cambios. Intente nuevamente o comuníquese con soporte".
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - _preparar_pagina: función que arma la pantalla del catálogo.
        #   - popup: indica qué ventana abrir: nueva, editar o ninguna.
        #   - datos: valores que se leyeron o que se van a mostrar.
        #   - aviso_archivo: aviso para volver a seleccionar los archivos.
        #   - aviso: el aviso de archivos, o None.
        #   - edicion: datos de apoyo de la plantilla que se edita.
        #   - FA-26: flujo alterno (caso en que algo sale mal) número 26; mensaje "No fue posible guardar los cambios. Intente nuevamente o comuníquese con soporte".
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - clave: etiqueta con la que se busca un dato.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        # ───────────────────────────────────────────────────────────
        if not valido:
            if 'servidor' in errores:
                errores = {'servidor': MSJ_FA26}
            return _preparar_pagina(popup='editar', datos=datos, errores=errores, aviso_archivo=aviso, edicion=edicion)

        # ───────────────────────────────────────────────────────────
        # Elemento:           Bloque del Word nuevo (if pareja_word is not None)
        # Comentario técnico: Si el usuario subió un Word nuevo, le crea un nombre único y lo guarda; si falla, limpia y muestra FA-26.
        # Función técnica:    Reemplazar el documento sin tocar el anterior todavía.
        # Rol arquitectónico: Paso 8: guardado del Word nuevo.
        # Diccionario:
        #   - nuevo_word: nombre único del Word nuevo.
        #   - Observación: la limpieza también intenta borrar la portada nueva; si no existe (None), no pasa nada.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - pareja_word: par (nombre original, peso) del Word, o None.
        #   - is: pregunta si un dato es exactamente cierto valor; se usa sobre todo con None.
        #   - not: invierte una condición.
        #   - None: valor que significa "nada".
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - _nombre_unico: función que crea un nombre de archivo único.
        #   - _guardar_archivo: función que guarda un archivo y avisa si salió bien.
        #   - archivo_word: el archivo Word recibido, o el dato con su nombre.
        #   - RUTA_WORD_PRIVADA: carpeta privada de los archivos Word.
        #   - _borrar_archivo: función que borra un archivo.
        #   - RUTA_PORTADAS: carpeta pública de las portadas.
        #   - nuevo_portada: nombre único de la portada nueva, o None.
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - _preparar_pagina: función que arma la pantalla del catálogo.
        #   - popup: indica qué ventana abrir: nueva, editar o ninguna.
        #   - datos: valores que se leyeron o que se van a mostrar.
        #   - errores: diccionario con los mensajes de error.
        #   - MSJ_FA26: constante con el mensaje "No fue posible guardar los cambios. Intente nuevamente o comuníquese con soporte".
        #   - aviso_archivo: aviso para volver a seleccionar los archivos.
        #   - aviso: el aviso de archivos, o None.
        #   - edicion: datos de apoyo de la plantilla que se edita.
        #   - FA-26: flujo alterno (caso en que algo sale mal) número 26; mensaje "No fue posible guardar los cambios. Intente nuevamente o comuníquese con soporte".
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - diccionario: colección de pares formados por una etiqueta y su dato.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        # ───────────────────────────────────────────────────────────
        if pareja_word is not None:
            nuevo_word = _nombre_unico(pareja_word[0])
            if not _guardar_archivo(archivo_word, RUTA_WORD_PRIVADA, nuevo_word):
                _borrar_archivo(RUTA_WORD_PRIVADA, nuevo_word)
                _borrar_archivo(RUTA_PORTADAS, nuevo_portada)
                return _preparar_pagina(
                    popup='editar', datos=datos, errores={'servidor': MSJ_FA26},
                    aviso_archivo=aviso, edicion=edicion
                )

        # ───────────────────────────────────────────────────────────
        # Elemento:           Bloque de la portada nueva (if pareja_portada is not None)
        # Comentario técnico: Si el usuario subió una portada nueva, le crea un nombre único y la guarda; si falla, limpia y muestra FA-26.
        # Función técnica:    Reemplazar la imagen sin tocar la anterior todavía.
        # Rol arquitectónico: Paso 9: guardado de la portada nueva.
        # Diccionario:
        #   - nuevo_portada: nombre único de la portada nueva.
        #   - limpieza: borra tanto el Word nuevo como la portada nueva, para no dejar archivos sueltos.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - pareja_portada: par (nombre original, peso) de la portada, o None.
        #   - is: pregunta si un dato es exactamente cierto valor; se usa sobre todo con None.
        #   - not: invierte una condición.
        #   - None: valor que significa "nada".
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - _nombre_unico: función que crea un nombre de archivo único.
        #   - _guardar_archivo: función que guarda un archivo y avisa si salió bien.
        #   - archivo_portada: archivo de imagen recibido.
        #   - RUTA_PORTADAS: carpeta pública de las portadas.
        #   - _borrar_archivo: función que borra un archivo.
        #   - RUTA_WORD_PRIVADA: carpeta privada de los archivos Word.
        #   - nuevo_word: nombre único del Word nuevo, o None.
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - _preparar_pagina: función que arma la pantalla del catálogo.
        #   - popup: indica qué ventana abrir: nueva, editar o ninguna.
        #   - datos: valores que se leyeron o que se van a mostrar.
        #   - errores: diccionario con los mensajes de error.
        #   - MSJ_FA26: constante con el mensaje "No fue posible guardar los cambios. Intente nuevamente o comuníquese con soporte".
        #   - aviso_archivo: aviso para volver a seleccionar los archivos.
        #   - aviso: el aviso de archivos, o None.
        #   - edicion: datos de apoyo de la plantilla que se edita.
        #   - FA-26: flujo alterno (caso en que algo sale mal) número 26; mensaje "No fue posible guardar los cambios. Intente nuevamente o comuníquese con soporte".
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - diccionario: colección de pares formados por una etiqueta y su dato.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        # ───────────────────────────────────────────────────────────
        if pareja_portada is not None:
            nuevo_portada = _nombre_unico(pareja_portada[0])
            if not _guardar_archivo(archivo_portada, RUTA_PORTADAS, nuevo_portada):
                _borrar_archivo(RUTA_WORD_PRIVADA, nuevo_word)
                _borrar_archivo(RUTA_PORTADAS, nuevo_portada)
                return _preparar_pagina(
                    popup='editar', datos=datos, errores={'servidor': MSJ_FA26},
                    aviso_archivo=aviso, edicion=edicion
                )

        # ───────────────────────────────────────────────────────────
        # Elemento:           Asignación de nombres nuevos y plantilla.actualizar()
        # Comentario técnico: Pone en la plantilla los nombres de archivos nuevos (si los hay) y le pide al Modelo que guarde los cambios.
        # Función técnica:    Actualizar la fila de la plantilla en la base de datos.
        # Rol arquitectónico: Paso 10: escritura en la base de datos.
        # Diccionario:
        #   - ok, codigo: ok es True si se guardó; si no, codigo dice por qué.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - nuevo_word: nombre único del Word nuevo, o None.
        #   - is: pregunta si un dato es exactamente cierto valor; se usa sobre todo con None.
        #   - not: invierte una condición.
        #   - None: valor que significa "nada".
        #   - plantilla: objeto de la clase Plantilla con el que se trabaja.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - archivo_word: el archivo Word recibido, o el dato con su nombre.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - nuevo_portada: nombre único de la portada nueva, o None.
        #   - portada: nombre del campo o del dato de la imagen de portada.
        #   - actualizar: método del Modelo que guarda los cambios.
        #   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
        #   - base de datos: lugar organizado donde se guarda la información.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - clase: molde que describe datos y acciones.
        #   - objeto: elemento concreto creado a partir de un molde.
        # ───────────────────────────────────────────────────────────
        if nuevo_word is not None:
            plantilla.archivo_word = nuevo_word
        if nuevo_portada is not None:
            plantilla.portada = nuevo_portada
        ok, codigo = plantilla.actualizar()

        # ───────────────────────────────────────────────────────────
        # Elemento:           if not ok: ... (borrado de archivos nuevos y mensaje)
        # Comentario técnico: Si la base de datos no guardó, borra solo los archivos nuevos y muestra el mensaje que corresponde.
        # Función técnica:    Mostrar FA-25 si la plantilla ya no existe, FA-23 si quedó repetida, o FA-26 si fue otra falla.
        # Rol arquitectónico: Paso 11: salida por error de base de datos.
        # Diccionario:
        #   - Plantilla.NO_EXISTE: la plantilla ya no está en la base de datos.
        #   - Plantilla.DUPLICADA: ya existe otra con el mismo nombre y versión.
        #   - elif: significa "si no, y si además se cumple esto otro".
        #   - los archivos viejos NO se borran aquí: siguen siendo los válidos.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - not: invierte una condición.
        #   - ok: True si la operación salió bien.
        #   - _borrar_archivo: función que borra un archivo.
        #   - RUTA_WORD_PRIVADA: carpeta privada de los archivos Word.
        #   - nuevo_word: nombre único del Word nuevo, o None.
        #   - RUTA_PORTADAS: carpeta pública de las portadas.
        #   - nuevo_portada: nombre único de la portada nueva, o None.
        #   - codigo: palabra que explica por qué falló una operación.
        #   - == (dos signos igual): pregunta si dos valores son iguales.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - flash: guarda un aviso para la siguiente pantalla.
        #   - MSJ_FA25: constante con el mensaje "La plantilla solicitada no existe".
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - redirect: ordena al navegador ir a otra dirección.
        #   - url_for: calcula la dirección de una función.
        #   - errores: diccionario con los mensajes de error.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - MSJ_FA23: constante con el mensaje "Ya existe una plantilla con ese nombre y esa versión. Cambie el nombre o la versión".
        #   - else: lo que se hace cuando la condición del if no se cumple.
        #   - MSJ_FA26: constante con el mensaje "No fue posible guardar los cambios. Intente nuevamente o comuníquese con soporte".
        #   - _preparar_pagina: función que arma la pantalla del catálogo.
        #   - popup: indica qué ventana abrir: nueva, editar o ninguna.
        #   - datos: valores que se leyeron o que se van a mostrar.
        #   - aviso_archivo: aviso para volver a seleccionar los archivos.
        #   - aviso: el aviso de archivos, o None.
        #   - edicion: datos de apoyo de la plantilla que se edita.
        #   - FA-23: flujo alterno (caso en que algo sale mal) número 23; mensaje "Ya existe una plantilla con ese nombre y esa versión. Cambie el nombre o la versión".
        #   - FA-25: flujo alterno (caso en que algo sale mal) número 25; mensaje "La plantilla solicitada no existe".
        #   - FA-26: flujo alterno (caso en que algo sale mal) número 26; mensaje "No fue posible guardar los cambios. Intente nuevamente o comuníquese con soporte".
        #   - navegador: programa para ver páginas web, como Chrome o Edge.
        #   - base de datos: lugar organizado donde se guarda la información.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - diccionario: colección de pares formados por una etiqueta y su dato.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        # ───────────────────────────────────────────────────────────
        if not ok:
            _borrar_archivo(RUTA_WORD_PRIVADA, nuevo_word)
            _borrar_archivo(RUTA_PORTADAS, nuevo_portada)
            if codigo == Plantilla.NO_EXISTE:
                flash(MSJ_FA25, 'excepcion')
                return redirect(url_for('catalogo.listado'))
            elif codigo == Plantilla.DUPLICADA:
                errores = {'version': MSJ_FA23}
            else:
                errores = {'servidor': MSJ_FA26}
            return _preparar_pagina(popup='editar', datos=datos, errores=errores, aviso_archivo=aviso, edicion=edicion)

        # ───────────────────────────────────────────────────────────
        # Elemento:           Borrado de los archivos antiguos
        # Comentario técnico: Solo después de confirmar el cambio en la base de datos, borra los archivos viejos que fueron reemplazados.
        # Función técnica:    Evitar quedarse sin archivos si el guardado hubiera fallado.
        # Rol arquitectónico: Paso 12: limpieza final.
        # Diccionario:
        #   - word_anterior / portada_anterior: nombres de los archivos que tenía antes de la edición.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - nuevo_word: nombre único del Word nuevo, o None.
        #   - is: pregunta si un dato es exactamente cierto valor; se usa sobre todo con None.
        #   - not: invierte una condición.
        #   - None: valor que significa "nada".
        #   - _borrar_archivo: función que borra un archivo.
        #   - RUTA_WORD_PRIVADA: carpeta privada de los archivos Word.
        #   - nuevo_portada: nombre único de la portada nueva, o None.
        #   - RUTA_PORTADAS: carpeta pública de las portadas.
        #   - base de datos: lugar organizado donde se guarda la información.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        # ───────────────────────────────────────────────────────────
        if nuevo_word is not None:
            _borrar_archivo(RUTA_WORD_PRIVADA, word_anterior)
        if nuevo_portada is not None:
            _borrar_archivo(RUTA_PORTADAS, portada_anterior)

        # ───────────────────────────────────────────────────────────
        # Elemento:           flash(MSJ_FP02, 'exito') y return redirect(...)
        # Comentario técnico: Guarda el aviso de éxito y lleva al usuario al listado.
        # Función técnica:    Confirmar "Plantilla actualizada correctamente".
        # Rol arquitectónico: Paso 13: respuesta de éxito.
        # Diccionario:
        #   - flash: guarda un aviso temporal para la siguiente pantalla.
        #   - redirect: ordena al navegador ir a otra dirección.
        #   - MSJ_FP02: constante con el mensaje "Plantilla actualizada correctamente".
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - url_for: calcula la dirección de una función.
        #   - except: bloque que se ejecuta solo si ocurrió un error dentro del try.
        #   - Exception: tipo de error más general; atrapa casi cualquier fallo.
        #   - navegador: programa para ver páginas web, como Chrome o Edge.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        # ───────────────────────────────────────────────────────────
        flash(MSJ_FP02, 'exito')
        return redirect(url_for('catalogo.listado'))
    except Exception:
        # ───────────────────────────────────────────────────────────
        # Elemento:           except Exception: (borrados y _error_inesperado)
        # Comentario técnico: Atrapa cualquier error imprevisto, borra los archivos nuevos y llama al manejador general.
        # Función técnica:    Dejar el disco limpio y mostrar el mensaje FA-01.
        # Rol arquitectónico: Salida por error inesperado.
        # Diccionario:
        #   - Exception: tipo de error más general; atrapa casi cualquier fallo.
        #   - _borrar_archivo: función que borra un archivo.
        #   - RUTA_WORD_PRIVADA: carpeta privada de los archivos Word.
        #   - nuevo_word: nombre único del Word nuevo, o None.
        #   - RUTA_PORTADAS: carpeta pública de las portadas.
        #   - nuevo_portada: nombre único de la portada nueva, o None.
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - _error_inesperado: función que atiende un error no previsto.
        #   - FA-01: flujo alterno (caso en que algo sale mal) número 1; mensaje "No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte".
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        # ───────────────────────────────────────────────────────────
        _borrar_archivo(RUTA_WORD_PRIVADA, nuevo_word)
        _borrar_archivo(RUTA_PORTADAS, nuevo_portada)
        return _error_inesperado()



# >>> INICIO ADENDO ELIMINAR PLANTILLA (RN57)
# ───────────────────────────────────────────────────────────
# Elemento:           @catalogo_bp.route('/eliminar/<id_texto>', methods=['POST']) y def eliminar(id_texto)
# Comentario técnico: Ruta POST exclusiva del Administrador que recibe el identificador de la plantilla, valida permisos/ID y delega la eliminación en Plantilla.eliminar().
# Función técnica:    Rechaza la eliminación si un cliente ya compró la plantilla (TIENE_COMPRAS); si el borrado en BD tiene éxito, elimina también el archivo Word y la portada en disco.
# Rol arquitectónico: Acción del Controlador que materializa RN57 con protección definitiva en el servidor y limpieza de archivos sin huérfanos.
# Diccionario:        Ruta administrativa que elimina una plantilla únicamente cuando ningún cliente la ha comprado.
# ───────────────────────────────────────────────────────────
@catalogo_bp.route('/eliminar/<id_texto>', methods=['POST'])
def eliminar(id_texto):
    respuesta = requiere_rol('ADMINISTRADOR')
    if respuesta:
        return respuesta

    try:
        id_plantilla = _convertir_id(id_texto)
        if id_plantilla is None:
            flash(MSJ_FA27, 'excepcion')
            return _sin_cache(make_response(redirect(url_for('catalogo.listado'))))

        plantilla = Plantilla()
        plantilla.id = id_plantilla
        ok, codigo = plantilla.eliminar()

        if not ok:
            if codigo == Plantilla.NO_EXISTE:
                flash(MSJ_FA27, 'excepcion')
            elif codigo == Plantilla.TIENE_COMPRAS:
                flash(
                    'No es posible eliminar esta plantilla porque ya tiene compras registradas. Solo puede cambiar su estado.',
                    'excepcion',
                )
            else:
                flash(
                    'No fue posible eliminar la plantilla. Intente nuevamente o comuníquese con soporte',
                    'excepcion',
                )
            return _sin_cache(make_response(redirect(url_for('catalogo.listado'))))

        _borrar_archivo(RUTA_WORD_PRIVADA, plantilla.archivo_word)
        _borrar_archivo(RUTA_PORTADAS, plantilla.portada)
        flash(
            f'La plantilla {plantilla.nombre} versión {plantilla.version} fue eliminada correctamente',
            'exito',
        )
        return _sin_cache(make_response(redirect(url_for('catalogo.listado'))))
    except Exception:
        return _error_inesperado()
# <<< FIN ADENDO ELIMINAR PLANTILLA (RN57)


# ───────────────────────────────────────────────────────────
# Elemento:           Acción cambiar_estado
# Comentario técnico: Atiende las peticiones POST a /gestionar-catalogo/estado/<id_texto> y cambia el estado de la plantilla.
# Función técnica:    Pasar de ACTIVO a INACTIVO, o de INACTIVO a ACTIVO, de una vez y sin pantalla de confirmación (RN55, RN56).
# Rol arquitectónico: Acción del Controlador para cambiar el estado.
# Diccionario:
#   - POST: forma de enviar datos al servidor para modificar algo.
#   - cambiar_estado (del Modelo): método que alterna el estado dentro de la base de datos.
#   - format: reemplaza los huecos {nombre}, {version} y {estado} del mensaje FP-03 con los datos reales.
#   - Ejemplo de mensaje: "La plantilla Contrato laboral versión 1.0 cambió su estado a INACTIVO".
#   - @ (decorador): línea que agrega un comportamiento a la función que está debajo.
#   - catalogo_bp: grupo de rutas del catálogo.
#   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
#   - route: conecta una dirección con la función de abajo.
#   - methods: formas de envío que acepta la ruta: GET o POST.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - def: palabra que crea una función; le siguen su nombre, los datos que recibe y dos puntos.
#   - id_texto: identificador que llega como texto en la dirección.
#   - RN55: regla de negocio (norma que el sistema debe cumplir) número 55. El estado debe poder cambiarse desde el listado con un solo clic y sin pantalla de confirmación, porque el cambio es reversible.
#   - RN56: regla de negocio (norma que el sistema debe cumplir) número 56. Tras el cambio se muestra un mensaje y el listado actualizado, sin filtros. El cambio de estado no modifica los demás datos, los archivos ni las ventas ya realizadas.
#   - FP-03: flujo principal (todo sale bien) número 3; mensaje "La plantilla {nombre} versión {version} cambió su estado a {estado}".
#   - Controlador: parte del programa que recibe lo que hace el usuario y coordina la respuesta.
#   - servidor: computador donde corre el sistema.
#   - base de datos: lugar organizado donde se guarda la información.
#   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
#   - método: acción con nombre que sabe realizar un elemento del programa.
#   - ruta: dirección de un archivo o dirección web que atiende el sistema.
# ───────────────────────────────────────────────────────────
@catalogo_bp.route('/estado/<id_texto>', methods=['POST'])
def cambiar_estado(id_texto):
    # ───────────────────────────────────────────────────────────
    # Elemento:           respuesta = requiere_rol('ADMINISTRADOR') y if respuesta: return respuesta
    # Comentario técnico: Comprueba que el usuario sea Administrador; si no, devuelve el rechazo.
    # Función técnica:    Impedir que alguien sin permiso cambie estados.
    # Rol arquitectónico: Seguridad: primera instrucción de la acción.
    # Diccionario:
    #   - requiere_rol: devuelve un rechazo si el usuario no cumple, o None (nada) si sí cumple.
    #   - respuesta: respuesta que se enviará al navegador, o el rechazo.
    #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    #   - return: termina la función y entrega un resultado a quien la llamó.
    #   - navegador: programa para ver páginas web, como Chrome o Edge.
    #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    # ───────────────────────────────────────────────────────────
    respuesta = requiere_rol('ADMINISTRADOR')
    if respuesta:
        return respuesta

    # ───────────────────────────────────────────────────────────
    # Elemento:           try:
    # Comentario técnico: Abre el bloque protegido de la acción.
    # Función técnica:    Si algo falla de forma inesperada, pasa al except.
    # Rol arquitectónico: Manejo de errores de la acción.
    # Diccionario:
    #   - try: "intenta hacer esto".
    # ───────────────────────────────────────────────────────────
    try:
        # ───────────────────────────────────────────────────────────
        # Elemento:           id_plantilla = _convertir_id(id_texto) y su revisión
        # Comentario técnico: Convierte el identificador a número; si no es válido, avisa con FA-27 y vuelve al listado.
        # Función técnica:    Evitar usar un identificador raro en la base de datos.
        # Rol arquitectónico: Paso 1: revisión del identificador.
        # Diccionario:
        #   - FA-27: flujo alterno 27, la plantilla no existe al cambiar su estado.
        #   - id_plantilla: identificador ya convertido en número.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - _convertir_id: función que convierte el identificador en número.
        #   - id_texto: identificador que llega como texto en la dirección.
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - is: pregunta si un dato es exactamente cierto valor; se usa sobre todo con None.
        #   - None: valor que significa "nada".
        #   - flash: guarda un aviso para la siguiente pantalla.
        #   - MSJ_FA27: constante con el mensaje "La plantilla solicitada no existe".
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - redirect: ordena al navegador ir a otra dirección.
        #   - url_for: calcula la dirección de una función.
        #   - navegador: programa para ver páginas web, como Chrome o Edge.
        #   - base de datos: lugar organizado donde se guarda la información.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        # ───────────────────────────────────────────────────────────
        id_plantilla = _convertir_id(id_texto)
        if id_plantilla is None:
            flash(MSJ_FA27, 'excepcion')
            return redirect(url_for('catalogo.listado'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           plantilla = Plantilla(), plantilla.id = id_plantilla y plantilla.cambiar_estado()
        # Comentario técnico: Crea una plantilla, le pone el número y le pide al Modelo que cambie su estado.
        # Función técnica:    El Modelo alterna el estado y actualiza el nombre, la versión y el estado del objeto.
        # Rol arquitectónico: Paso 2: llamada al Modelo.
        # Diccionario:
        #   - plantilla.id: atributo con el número de la plantilla.
        #   - ok, codigo: ok es True si cambió; si no, codigo dice por qué.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - Plantilla: clase del Modelo que representa una plantilla legal.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - id_plantilla: identificador ya convertido en número.
        #   - cambiar_estado: función o método que alterna el estado.
        #   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - método: acción con nombre que sabe realizar un elemento del programa.
        #   - clase: molde que describe datos y acciones.
        #   - objeto: elemento concreto creado a partir de un molde.
        #   - atributo: dato propio de un elemento del programa.
        # ───────────────────────────────────────────────────────────
        plantilla = Plantilla()
        plantilla.id = id_plantilla
        ok, codigo = plantilla.cambiar_estado()

        # ───────────────────────────────────────────────────────────
        # Elemento:           if ok: ... elif codigo == Plantilla.NO_EXISTE: ... else: ...
        # Comentario técnico: Según el resultado, guarda el aviso de éxito FP-03, o el de error FA-27 (no existe) o FA-28 (falla de base de datos).
        # Función técnica:    Informar al usuario qué pasó con el cambio de estado.
        # Rol arquitectónico: Paso 3: aviso al usuario.
        # Diccionario:
        #   - MSJ_FP03.format(...): llena los huecos del mensaje con el nombre, la versión y el estado nuevo.
        #   - elif: significa "si no, y si además se cumple esto otro".
        #   - else: "en cualquier otro caso".
        #   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
        #   - ok: True si la operación salió bien.
        #   - flash: guarda un aviso para la siguiente pantalla.
        #   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
        #   - nombre: dato con un nombre: de la plantilla, del filtro o del archivo, según el lugar.
        #   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
        #   - plantilla: objeto de la clase Plantilla con el que se trabaja.
        #   - version: dato con la versión de la plantilla.
        #   - estado: dato con el estado ACTIVO o INACTIVO.
        #   - codigo: palabra que explica por qué falló una operación.
        #   - == (dos signos igual): pregunta si dos valores son iguales.
        #   - Plantilla: clase del Modelo que representa una plantilla legal.
        #   - NO_EXISTE: código que significa que la plantilla no se encontró.
        #   - MSJ_FA27: constante con el mensaje "La plantilla solicitada no existe".
        #   - MSJ_FA28: constante con el mensaje "No fue posible cambiar el estado. Intente nuevamente o comuníquese con soporte".
        #   - FA-27: flujo alterno (caso en que algo sale mal) número 27; mensaje "La plantilla solicitada no existe".
        #   - FA-28: flujo alterno (caso en que algo sale mal) número 28; mensaje "No fue posible cambiar el estado. Intente nuevamente o comuníquese con soporte".
        #   - FP-03: flujo principal (todo sale bien) número 3; mensaje "La plantilla {nombre} versión {version} cambió su estado a {estado}".
        #   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
        #   - base de datos: lugar organizado donde se guarda la información.
        #   - clase: molde que describe datos y acciones.
        #   - objeto: elemento concreto creado a partir de un molde.
        #   - constante: dato en MAYÚSCULAS que no debe cambiar.
        # ───────────────────────────────────────────────────────────
        if ok:
            flash(MSJ_FP03.format(nombre=plantilla.nombre, version=plantilla.version, estado=plantilla.estado), 'exito')
        elif codigo == Plantilla.NO_EXISTE:
            flash(MSJ_FA27, 'excepcion')
        else:
            flash(MSJ_FA28, 'excepcion')

        # ───────────────────────────────────────────────────────────
        # Elemento:           return redirect(url_for('catalogo.listado'))
        # Comentario técnico: Lleva siempre al usuario al listado del catálogo, sin filtros.
        # Función técnica:    Mostrar la lista actualizada con el aviso que se guardó.
        # Rol arquitectónico: Paso 4: respuesta final de la acción.
        # Diccionario:
        #   - redirect: ordena al navegador ir a otra dirección.
        #   - url_for: calcula la dirección de una función.
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - except: bloque que se ejecuta solo si ocurrió un error dentro del try.
        #   - Exception: tipo de error más general; atrapa casi cualquier fallo.
        #   - navegador: programa para ver páginas web, como Chrome o Edge.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - lista: grupo ordenado de valores que sí se puede modificar.
        # ───────────────────────────────────────────────────────────
        return redirect(url_for('catalogo.listado'))
    except Exception:
        # ───────────────────────────────────────────────────────────
        # Elemento:           except Exception: return _error_inesperado()
        # Comentario técnico: Atrapa cualquier error imprevisto y llama al manejador general.
        # Función técnica:    Mostrar el mensaje FA-01 y dejar la traza en la consola.
        # Rol arquitectónico: Salida por error inesperado.
        # Diccionario:
        #   - Exception: tipo de error más general; atrapa casi cualquier fallo.
        #   - return: termina la función y entrega un resultado a quien la llamó.
        #   - _error_inesperado: función que atiende un error no previsto.
        #   - FA-01: flujo alterno (caso en que algo sale mal) número 1; mensaje "No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte".
        #   - consola: ventana de texto donde el programa muestra mensajes técnicos.
        #   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
        #   - traza: lista de los pasos que llevaron a un error.
        # ───────────────────────────────────────────────────────────
        return _error_inesperado()


# >>> INICIO ADENDO ELIMINAR PLANTILLA (RN57)
# ───────────────────────────────────────────────────────────
# Elemento:           @catalogo_bp.route('/eliminar/<id_texto>', methods=['POST']) y def eliminar(id_texto)
# Comentario técnico: Ruta POST exclusiva del Administrador que recibe el identificador de la plantilla, valida permisos/ID y delega la eliminación en Plantilla.eliminar().
# Función técnica:    Rechaza la eliminación si un cliente ya compró la plantilla (TIENE_COMPRAS); si el borrado en BD tiene éxito, elimina también el archivo Word y la portada en disco.
# Rol arquitectónico: Acción del Controlador que materializa RN57 con protección definitiva en el servidor y limpieza de archivos sin huérfanos.
# Diccionario:        Ruta administrativa que elimina una plantilla únicamente cuando ningún cliente la ha comprado.
# ───────────────────────────────────────────────────────────
@catalogo_bp.route('/eliminar/<id_texto>', methods=['POST'])
def eliminar(id_texto):
    respuesta = requiere_rol('ADMINISTRADOR')
    if respuesta:
        return respuesta

    try:
        id_plantilla = _convertir_id(id_texto)
        if id_plantilla is None:
            flash(MSJ_FA27, 'excepcion')
            return _sin_cache(make_response(redirect(url_for('catalogo.listado'))))

        plantilla = Plantilla()
        plantilla.id = id_plantilla
        ok, codigo = plantilla.eliminar()

        if not ok:
            if codigo == Plantilla.NO_EXISTE:
                flash(MSJ_FA27, 'excepcion')
            elif codigo == Plantilla.TIENE_COMPRAS:
                flash(
                    'No es posible eliminar esta plantilla porque ya tiene compras registradas. Solo puede cambiar su estado.',
                    'excepcion',
                )
            else:
                flash(
                    'No fue posible eliminar la plantilla. Intente nuevamente o comuníquese con soporte',
                    'excepcion',
                )
            return _sin_cache(make_response(redirect(url_for('catalogo.listado'))))

        _borrar_archivo(RUTA_WORD_PRIVADA, plantilla.archivo_word)
        _borrar_archivo(RUTA_PORTADAS, plantilla.portada)
        flash(
            f'La plantilla {plantilla.nombre} versión {plantilla.version} fue eliminada correctamente',
            'exito',
        )
        return _sin_cache(make_response(redirect(url_for('catalogo.listado'))))
    except Exception:
        return _error_inesperado()
# <<< FIN ADENDO ELIMINAR PLANTILLA (RN57)

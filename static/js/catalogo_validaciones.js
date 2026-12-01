// ═══════════════════════════════════════════════════════════
// ARCHIVO:    catalogo_validaciones.js
// FUNCIÓN:    Validaciones del lado del cliente para el formulario del catálogo (CU-04)
// PROYECTO:   PMV Plataforma Legalis — SENA ADSO
// VERSIÓN:    1.2 (Incremento 4, comentado en lenguaje sencillo para aprendizaje)
// ═══════════════════════════════════════════════════════════
//
// ¿Qué hace este archivo?
// Revisa el formulario de la ventana "Nueva plantilla / Editar plantilla" ANTES de
// enviarlo al servidor. Si algún campo tiene un problema, muestra el mensaje de error
// debajo del campo y no deja enviar el formulario. Así el usuario se entera al instante.
//
// Importante:
// Esta revisión es solo una ayuda para el usuario. El servidor (el Modelo Plantilla en
// logic/plantilla.py) vuelve a revisar todo, porque alguien podría saltarse el JavaScript.
// Por eso las mismas reglas (largos, formato, tamaños) están escritas en los dos lugares.
//
// Palabras que se repiten en este archivo:
//   - JavaScript: lenguaje que hace que la página reaccione en el navegador.
//   - lado del cliente: lo que se ejecuta en el navegador del usuario, no en el servidor.
//   - DOM: la "estructura" de la página que el navegador arma en memoria; JavaScript la usa para encontrar y cambiar elementos.
//   - elemento / nodo: una pieza de la página (un campo, un párrafo, un botón).
//   - id: nombre único de un elemento de la página.
//   - evento: algo que pasa en la página (un clic, enviar el formulario, escribir en un campo).
//   - función: grupo de instrucciones con un nombre, que se ejecuta cuando se la llama.
//   - const: crea un dato que no se puede volver a asignar. let: crea un dato que sí puede cambiar.
//   - return: termina la función y entrega un resultado.
//   - FAxx: flujo alterno xx del caso de uso CU-04; cada uno tiene un mensaje de error fijo.
//   - RN: regla de negocio, una norma que el sistema debe cumplir.
//   - Las líneas que empiezan con // son comentarios; el navegador las ignora.
// ═══════════════════════════════════════════════════════════

// ───────────────────────────────────────────────────────────
// Elemento:           document.addEventListener('DOMContentLoaded', function () { ... })
// Comentario técnico: Pide al navegador que ejecute todo el código de este archivo cuando termine de armar la página.
// Función técnica:    Esperar a que existan el formulario y sus campos antes de buscarlos.
// Rol arquitectónico: Punto de arranque de las validaciones del lado del cliente.
// Diccionario:
//   - document: representa la página completa.
//   - addEventListener('evento', función): "cuando pase este evento, ejecuta esta función".
//   - DOMContentLoaded: evento que el navegador lanza cuando terminó de leer el HTML.
//   - function () { ... }: función sin nombre (anónima) que contiene todo el código de este archivo.
//   - Observación: todo lo que sigue está dentro de esa función, por eso las variables no chocan con las de otros archivos.
//   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
//   - variable: nombre que guarda un dato para usarlo después.
//   - elemento: pieza de la página o de una lista.
//   - navegador: programa para ver páginas web, como Chrome o Edge.
//   - HTML: lenguaje que define el contenido de una página web.
// ───────────────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', function () {

    // ───────────────────────────────────────────────────────────
    // Elemento:           const formulario = document.getElementById('formulario-plantilla')
    // Comentario técnico: Busca en la página el formulario cuyo id es "formulario-plantilla" y lo guarda en la variable "formulario".
    // Función técnica:    Tener a mano el formulario para escuchar su envío y leer su modo (nueva o editar).
    // Rol arquitectónico: Punto de apoyo de todo el archivo.
    // Diccionario:
    //   - getElementById: busca un elemento de la página por su id.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - formulario: variable que guarda el formulario de la plantilla.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - document: representa la página completa.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - elemento: pieza de la página o de una lista.
    // ───────────────────────────────────────────────────────────
    const formulario = document.getElementById('formulario-plantilla');

    // ───────────────────────────────────────────────────────────
    // Elemento:           if (!formulario) { return; }
    // Comentario técnico: Pregunta si el formulario NO existe en esta página; si no existe, termina el código.
    // Función técnica:    Evitar errores si el archivo se carga en una página que no tiene este formulario.
    // Rol arquitectónico: Guarda de seguridad al inicio.
    // Diccionario:
    //   - if: palabra que significa "si". Ejecuta lo de adentro solo si la condición es verdadera.
    //   - !: símbolo de negación; "!formulario" es verdadero si no se encontró el formulario.
    //   - return: termina la función; el resto del código no se ejecuta.
    //   - formulario: variable que guarda el formulario de la plantilla.
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    // ───────────────────────────────────────────────────────────
    if (!formulario) {
        return;
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Constante MENSAJES
    // Comentario técnico: Objeto que guarda los 16 mensajes de error oficiales, cada uno con su código (FA06 a FA21).
    // Función técnica:    Escribir cada mensaje una sola vez y usarlo siempre igual; son los mismos textos que usa el servidor.
    // Rol arquitectónico: Lista de textos fijos de la interfaz.
    // Diccionario:
    //   - objeto: grupo de pares "nombre: valor" entre llaves { }. Ejemplo: MENSAJES.FA06 entrega "Este campo es obligatorio".
    //   - const: la variable MENSAJES no se puede reasignar a otro valor.
    //   - FA: flujo alterno; cada código corresponde a un caso de error del CU-04.
    //   - cadena de texto: dato escrito entre comillas.
    //   - MENSAJES: objeto con los textos de error del formulario.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - FA06 a FA21: códigos de los flujos alternos (casos de error); cada línea une un código con su mensaje.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - servidor: computador donde corre el sistema.
    //   - CU-04: caso de uso número 4, Gestionar catálogo; un caso de uso es una tarea que el sistema permite hacer.
    // ───────────────────────────────────────────────────────────
    const MENSAJES = {
        FA06: "Este campo es obligatorio",
        FA07: "Seleccione una categoría",
        FA08: "Seleccione un estado",
        FA09: "Adjunte el archivo Word",
        FA10: "Adjunte la imagen de portada",
        FA11: "El nombre debe tener entre 5 y 100 caracteres",
        FA12: "La descripción debe tener entre 20 y 500 caracteres",
        FA13: "La versión debe tener el formato número.número, por ejemplo 1.0",
        FA14: "El precio debe contener solo números, sin puntos, comas ni símbolos",
        FA15: "El precio debe ser mayor que 0 y no superar $ 1.000.000",
        FA16: "Seleccione una categoría válida",
        FA17: "Seleccione un estado válido",
        FA18: "El archivo debe ser un documento Word (.docx)",
        FA19: "El archivo Word no puede superar 5 MB",
        FA20: "La portada debe ser una imagen JPG o PNG",
        FA21: "La portada no puede superar 2 MB"
    };

    // ───────────────────────────────────────────────────────────
    // Elemento:           Constantes de límites (LIMITE_... y PATRON_VERSION)
    // Comentario técnico: Guardan los números de frontera y el patrón de la versión.
    // Función técnica:    Tener un solo lugar donde se definen los límites: nombre 5 a 100, descripción 20 a 500, precio hasta 1.000.000, Word hasta 5 MB y portada hasta 2 MB.
    // Rol arquitectónico: Reglas de validación del lado del cliente (copia de las del Modelo Plantilla).
    // Diccionario:
    //   - LIMITE_...: constante con un número que no cambia.
    //   - PATRON_VERSION: expresión regular, una receta corta que describe cómo debe verse un texto.
    //   - /^[0-9]{1,2}\.[0-9]{1,2}$/: "de 1 a 2 dígitos, un punto, de 1 a 2 dígitos, y nada más".
    //   - ^ y $: marcan el inicio y el final del texto, para que todo el texto cumpla el patrón.
    //   - \. : un punto de verdad (sin la barra, el punto significaría "cualquier carácter").
    //   - 5242880 bytes = 5 MB (5 * 1024 * 1024). 2097152 bytes = 2 MB (2 * 1024 * 1024).
    //   - byte: unidad más pequeña para medir el tamaño de un archivo.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - LIMITE_NOMBRE_MIN: mínimo de caracteres del nombre: 5.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - LIMITE_NOMBRE_MAX: máximo de caracteres del nombre: 100.
    //   - LIMITE_DESCRIPCION_MIN: mínimo de caracteres de la descripción: 20.
    //   - LIMITE_DESCRIPCION_MAX: máximo de caracteres de la descripción: 500.
    //   - LIMITE_PRECIO_MAX: precio más alto permitido: 1.000.000.
    //   - LIMITE_WORD_BYTES: peso máximo del archivo Word: 5 MB.
    //   - LIMITE_PORTADA_BYTES: peso máximo de la portada: 2 MB.
    //   - elemento: pieza de la página o de una lista.
    //   - Modelo: parte del programa del servidor que maneja los datos y las reglas del negocio.
    //   - expresión regular: receta corta que describe cómo debe verse un texto.
    // ───────────────────────────────────────────────────────────
    const LIMITE_NOMBRE_MIN = 5;
    const LIMITE_NOMBRE_MAX = 100;
    const LIMITE_DESCRIPCION_MIN = 20;
    const LIMITE_DESCRIPCION_MAX = 500;
    const LIMITE_PRECIO_MAX = 1000000;
    const PATRON_VERSION = /^[0-9]{1,2}\.[0-9]{1,2}$/;
    const LIMITE_WORD_BYTES = 5242880;
    const LIMITE_PORTADA_BYTES = 2097152;

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función contarCaracteres
    // Comentario técnico: Cuenta los caracteres de un texto usando una unidad por cada código Unicode.
    // Función técnica:    Medir el largo como lo mide el servidor; un emoji sencillo cuenta como 1, y uno compuesto puede contar como varios.
    // Rol arquitectónico: Función auxiliar de medición.
    // Diccionario:
    //   - function nombre(parámetro) { ... }: forma de definir una función con nombre.
    //   - parámetro texto: el dato que la función recibe.
    //   - Array.from(texto): convierte el texto en una lista con un elemento por cada código Unicode.
    //   - .length: cantidad de elementos de la lista.
    //   - Observación: texto.length (sin Array.from) contaría algunos símbolos especiales como dos.
    //   - contarCaracteres: función que cuenta los caracteres de un texto.
    //   - return: termina la función y entrega un resultado.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - Unicode: sistema que asigna un número a cada símbolo de escritura.
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - elemento: pieza de la página o de una lista.
    //   - servidor: computador donde corre el sistema.
    // ───────────────────────────────────────────────────────────
    function contarCaracteres(texto) {
        return Array.from(texto).length;
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función estaVacio
    // Comentario técnico: Responde true si el texto no tiene nada o solo tiene espacios, tabulaciones o saltos de línea.
    // Función técnica:    Detectar los campos obligatorios que se dejaron en blanco.
    // Rol arquitectónico: Función auxiliar de revisión.
    // Diccionario:
    //   - trim(): entrega el texto sin los espacios, tabulaciones ni saltos de línea del inicio y del final.
    //   - === 0: pregunta "¿es exactamente igual a cero?".
    //   - true / false: valores de verdadero y falso.
    //   - function: palabra que define una función.
    //   - estaVacio: función que responde si un texto está en blanco.
    //   - texto: dato de texto que recibe la función.
    //   - return: termina la función y entrega un resultado.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - length: cantidad de elementos o de caracteres.
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - elemento: pieza de la página o de una lista.
    // ───────────────────────────────────────────────────────────
    function estaVacio(texto) {
        return texto.trim().length === 0;
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función extensionDe
    // Comentario técnico: Saca la extensión de un nombre de archivo, por ejemplo ".docx" de "contrato.docx".
    // Función técnica:    Ignorar los puntos del inicio y tomar desde el último punto que queda; si no hay punto, devuelve texto vacío.
    // Rol arquitectónico: Función auxiliar que imita a os.path.splitext de Python, para que el navegador y el servidor opinen igual.
    // Diccionario:
    //   - extensión: parte final del nombre de un archivo, desde el último punto, que indica su tipo.
    //   - while (condición) { ... }: ciclo que se repite mientras la condición sea verdadera.
    //   - charAt(i): devuelve el carácter que está en la posición i del texto.
    //   - slice(i): corta el texto desde la posición i hasta el final.
    //   - lastIndexOf('.'): posición del último punto; devuelve -1 si no hay ninguno.
    //   - i++: suma 1 a la variable i.
    //   - Ejemplos: "contrato.docx" da ".docx"; "archivo" da ""; ".oculto" da "" (el punto inicial se ignora).
    //   - function: palabra que define una función.
    //   - extensionDe: función que entrega la extensión de un nombre de archivo.
    //   - nombre: nombre de archivo que recibe la función.
    //   - let: crea una variable cuyo valor sí puede cambiar.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - <: significa "menor que".
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - length: cantidad de elementos o de caracteres.
    //   - && (y): deben cumplirse las dos condiciones.
    //   - ===: pregunta si dos valores son exactamente iguales.
    //   - ++: suma 1 a la variable.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - resto: variable con el nombre sin los puntos iniciales.
    //   - ultimoPunto: variable con la posición del último punto.
    //   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    //   - return: termina la función y entrega un resultado.
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - navegador: programa para ver páginas web, como Chrome o Edge.
    //   - servidor: computador donde corre el sistema.
    //   - ciclo: repetición de unas instrucciones.
    // ───────────────────────────────────────────────────────────
    function extensionDe(nombre) {
        let i = 0;
        while (i < nombre.length && nombre.charAt(i) === '.') {
            i++;
        }
        const resto = nombre.slice(i);
        const ultimoPunto = resto.lastIndexOf('.');
        if (ultimoPunto === -1) {
            return '';
        }
        return resto.slice(ultimoPunto);
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función validarNombre
    // Comentario técnico: Revisa el campo Nombre: que no esté vacío (FA06) y que tenga entre 5 y 100 caracteres (FA11).
    // Función técnica:    Devolver el mensaje de error del primer problema, o texto vacío ('') si todo está bien.
    // Rol arquitectónico: Validador de un campo. Todos los validadores siguen esta misma regla de respuesta.
    // Diccionario:
    //   - control: el campo de la página que se va a revisar.
    //   - control.value: lo que el usuario escribió en el campo.
    //   - '' (texto vacío): en este archivo significa "sin error".
    //   - ||: significa "o"; basta con que una de las condiciones sea verdadera.
    //   - total: cantidad de caracteres, sin contar los espacios de los extremos.
    //   - function: palabra que define una función.
    //   - validarNombre: función que revisa el nombre.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - valor: variable con lo escrito o elegido en el campo.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    //   - estaVacio: función que responde si un texto está en blanco.
    //   - return: termina la función y entrega un resultado.
    //   - MENSAJES: objeto con los textos de error del formulario.
    //   - FA06: flujo alterno 06 del CU-04; su mensaje es "Este campo es obligatorio".
    //   - contarCaracteres: función que cuenta los caracteres de un texto.
    //   - trim: entrega el texto sin espacios en los extremos.
    //   - <: significa "menor que".
    //   - LIMITE_NOMBRE_MIN: mínimo de caracteres del nombre: 5.
    //   - >: significa "mayor que".
    //   - LIMITE_NOMBRE_MAX: máximo de caracteres del nombre: 100.
    //   - FA11: flujo alterno 11 del CU-04; su mensaje es "El nombre debe tener entre 5 y 100 caracteres".
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - CU-04: caso de uso número 4, Gestionar catálogo; un caso de uso es una tarea que el sistema permite hacer.
    // ───────────────────────────────────────────────────────────
    function validarNombre(control) {
        const valor = control.value;
        if (estaVacio(valor)) {
            return MENSAJES.FA06;
        }
        const total = contarCaracteres(valor.trim());
        if (total < LIMITE_NOMBRE_MIN || total > LIMITE_NOMBRE_MAX) {
            return MENSAJES.FA11;
        }
        return '';
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función validarVersion
    // Comentario técnico: Revisa el campo Versión: que no esté vacío (FA06) y que tenga la forma número.número (FA13).
    // Función técnica:    Aceptar "1.0" o "12.34" y rechazar "1", "1,0" o "uno.cero".
    // Rol arquitectónico: Validador de un campo.
    // Diccionario:
    //   - PATRON_VERSION.test(texto): pregunta si el texto cumple la receta; responde true o false.
    //   - !: símbolo de negación; "!PATRON_VERSION.test(...)" es verdadero si NO cumple.
    //   - function: palabra que define una función.
    //   - validarVersion: función que revisa la versión.
    //   - control: el campo de la página que se revisa o se modifica.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - valor: variable con lo escrito o elegido en el campo.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - value: lo escrito o elegido en un campo.
    //   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    //   - estaVacio: función que responde si un texto está en blanco.
    //   - return: termina la función y entrega un resultado.
    //   - MENSAJES: objeto con los textos de error del formulario.
    //   - FA06: flujo alterno 06 del CU-04; su mensaje es "Este campo es obligatorio".
    //   - valorLimpio: variable con el valor sin espacios en los extremos.
    //   - trim: entrega el texto sin espacios en los extremos.
    //   - FA13: flujo alterno 13 del CU-04; su mensaje es "La versión debe tener el formato número.número, por ejemplo 1.0".
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - CU-04: caso de uso número 4, Gestionar catálogo; un caso de uso es una tarea que el sistema permite hacer.
    // ───────────────────────────────────────────────────────────
    function validarVersion(control) {
        const valor = control.value;
        if (estaVacio(valor)) {
            return MENSAJES.FA06;
        }
        const valorLimpio = valor.trim();
        if (!PATRON_VERSION.test(valorLimpio)) {
            return MENSAJES.FA13;
        }
        return '';
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función validarCategoria
    // Comentario técnico: Revisa la lista de Categoría: que se haya escogido una opción (FA07) y que sea una de las opciones reales de la lista (FA16).
    // Función técnica:    Detectar tanto "no escogió nada" como una opción alterada a mano.
    // Rol arquitectónico: Validador de un campo.
    // Diccionario:
    //   - control.options: la lista de opciones de un campo <select>.
    //   - for (let i = 0; i < control.options.length; i++): ciclo que recorre las opciones una por una.
    //   - opcion.value !== '': pregunta si el valor de la opción NO es vacío (la opción "Seleccione..." tiene valor vacío).
    //   - !==: pregunta "¿es distinto de?".
    //   - &&: significa "y": deben cumplirse las dos condiciones.
    //   - break: sale del ciclo de inmediato.
    //   - esValida: variable que guarda si se encontró la opción; empieza en false (falso).
    //   - function: palabra que define una función.
    //   - validarCategoria: función que revisa la categoría.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - valor: variable con lo escrito o elegido en el campo.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    //   - estaVacio: función que responde si un texto está en blanco.
    //   - return: termina la función y entrega un resultado.
    //   - MENSAJES: objeto con los textos de error del formulario.
    //   - FA07: flujo alterno 07 del CU-04; su mensaje es "Seleccione una categoría".
    //   - false: valor "falso".
    //   - <: significa "menor que".
    //   - ++: suma 1 a la variable.
    //   - ===: pregunta si dos valores son exactamente iguales.
    //   - true: valor "verdadero".
    //   - ! (negación): invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
    //   - FA16: flujo alterno 16 del CU-04; su mensaje es "Seleccione una categoría válida".
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - ciclo: repetición de unas instrucciones.
    //   - CU-04: caso de uso número 4, Gestionar catálogo; un caso de uso es una tarea que el sistema permite hacer.
    // ───────────────────────────────────────────────────────────
    function validarCategoria(control) {
        const valor = control.value;
        if (estaVacio(valor)) {
            return MENSAJES.FA07;
        }
        let esValida = false;
        for (let i = 0; i < control.options.length; i++) {
            const opcion = control.options[i];
            if (opcion.value !== '' && opcion.value === valor) {
                esValida = true;
                break;
            }
        }
        if (!esValida) {
            return MENSAJES.FA16;
        }
        return '';
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función validarEstado
    // Comentario técnico: Revisa la lista de Estado: que se haya escogido una opción (FA08) y que sea una de las opciones reales (FA17).
    // Función técnica:    Detectar tanto "no escogió nada" como una opción alterada a mano.
    // Rol arquitectónico: Validador de un campo; funciona igual que validarCategoria.
    // Diccionario:
    //   - control.options: la lista de opciones del campo <select>.
    //   - esValido: variable que guarda si se encontró la opción; empieza en false.
    //   - break: sale del ciclo de inmediato.
    //   - function: palabra que define una función.
    //   - validarEstado: función que revisa el estado.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - valor: variable con lo escrito o elegido en el campo.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - value: lo escrito o elegido en un campo.
    //   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    //   - estaVacio: función que responde si un texto está en blanco.
    //   - return: termina la función y entrega un resultado.
    //   - MENSAJES: objeto con los textos de error del formulario.
    //   - FA08: flujo alterno 08 del CU-04; su mensaje es "Seleccione un estado".
    //   - let: crea una variable cuyo valor sí puede cambiar.
    //   - false: valor "falso".
    //   - for: ciclo que repite un bloque mientras se cumpla su condición, normalmente llevando una cuenta.
    //   - i: variable que lleva la cuenta o la posición dentro del ciclo.
    //   - <: significa "menor que".
    //   - length: cantidad de elementos o de caracteres.
    //   - ++: suma 1 a la variable.
    //   - opcion: una de las opciones de la lista desplegable.
    //   - !==: pregunta si dos valores son distintos.
    //   - && (y): deben cumplirse las dos condiciones.
    //   - ===: pregunta si dos valores son exactamente iguales.
    //   - true: valor "verdadero".
    //   - ! (negación): invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
    //   - FA17: flujo alterno 17 del CU-04; su mensaje es "Seleccione un estado válido".
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - ciclo: repetición de unas instrucciones.
    //   - CU-04: caso de uso número 4, Gestionar catálogo; un caso de uso es una tarea que el sistema permite hacer.
    // ───────────────────────────────────────────────────────────
    function validarEstado(control) {
        const valor = control.value;
        if (estaVacio(valor)) {
            return MENSAJES.FA08;
        }
        let esValido = false;
        for (let i = 0; i < control.options.length; i++) {
            const opcion = control.options[i];
            if (opcion.value !== '' && opcion.value === valor) {
                esValido = true;
                break;
            }
        }
        if (!esValido) {
            return MENSAJES.FA17;
        }
        return '';
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función validarPrecio
    // Comentario técnico: Revisa el campo Precio: que no esté vacío (FA06), que solo tenga dígitos (FA14) y que esté entre 1 y 1.000.000 (FA15).
    // Función técnica:    Rechazar espacios, puntos, comas, símbolos y números fuera de rango.
    // Rol arquitectónico: Validador de un campo.
    // Diccionario:
    //   - valorOriginal: lo escrito, sin quitar espacios; así un espacio cuenta como error.
    //   - c < '0' || c > '9': pregunta si el carácter está fuera del rango de '0' a '9'.
    //   - parseInt(texto, 10): convierte un texto en número entero en base diez.
    //   - <=: significa "menor o igual que". >: significa "mayor que".
    //   - Orden de revisión: vacío, luego caracteres, luego rango.
    //   - function: palabra que define una función.
    //   - validarPrecio: función que revisa el precio.
    //   - control: el campo de la página que se revisa o se modifica.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - value: lo escrito o elegido en un campo.
    //   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    //   - estaVacio: función que responde si un texto está en blanco.
    //   - return: termina la función y entrega un resultado.
    //   - MENSAJES: objeto con los textos de error del formulario.
    //   - FA06: flujo alterno 06 del CU-04; su mensaje es "Este campo es obligatorio".
    //   - for: ciclo que repite un bloque mientras se cumpla su condición, normalmente llevando una cuenta.
    //   - let: crea una variable cuyo valor sí puede cambiar.
    //   - i: variable que lleva la cuenta o la posición dentro del ciclo.
    //   - <: significa "menor que".
    //   - length: cantidad de elementos o de caracteres.
    //   - ++: suma 1 a la variable.
    //   - charAt: entrega el carácter de una posición.
    //   - || (o): basta con que una de las condiciones sea verdadera.
    //   - >: significa "mayor que".
    //   - FA14: flujo alterno 14 del CU-04; su mensaje es "El precio debe contener solo números, sin puntos, comas ni símbolos".
    //   - numero: variable con el precio convertido en número.
    //   - LIMITE_PRECIO_MAX: precio más alto permitido: 1.000.000.
    //   - FA15: flujo alterno 15 del CU-04; su mensaje es "El precio debe ser mayor que 0 y no superar $ 1.000.000".
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - ciclo: repetición de unas instrucciones.
    //   - CU-04: caso de uso número 4, Gestionar catálogo; un caso de uso es una tarea que el sistema permite hacer.
    // ───────────────────────────────────────────────────────────
    function validarPrecio(control) {
        const valorOriginal = control.value;
        if (estaVacio(valorOriginal)) {
            return MENSAJES.FA06;
        }
        for (let i = 0; i < valorOriginal.length; i++) {
            const c = valorOriginal.charAt(i);
            if (c < '0' || c > '9') {
                return MENSAJES.FA14;
            }
        }
        const numero = parseInt(valorOriginal, 10);
        if (numero <= 0 || numero > LIMITE_PRECIO_MAX) {
            return MENSAJES.FA15;
        }
        return '';
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función validarDescripcion
    // Comentario técnico: Revisa el campo Descripción: que no esté vacío (FA06) y que tenga entre 20 y 500 caracteres (FA12).
    // Función técnica:    Obligar a escribir una descripción útil, ni muy corta ni muy larga.
    // Rol arquitectónico: Validador de un campo.
    // Diccionario:
    //   - textarea: campo de texto de varias líneas.
    //   - total: cantidad de caracteres, sin contar los espacios de los extremos.
    //   - function: palabra que define una función.
    //   - validarDescripcion: función que revisa la descripción.
    //   - control: el campo de la página que se revisa o se modifica.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - valor: variable con lo escrito o elegido en el campo.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - value: lo escrito o elegido en un campo.
    //   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    //   - estaVacio: función que responde si un texto está en blanco.
    //   - return: termina la función y entrega un resultado.
    //   - MENSAJES: objeto con los textos de error del formulario.
    //   - FA06: flujo alterno 06 del CU-04; su mensaje es "Este campo es obligatorio".
    //   - contarCaracteres: función que cuenta los caracteres de un texto.
    //   - trim: entrega el texto sin espacios en los extremos.
    //   - <: significa "menor que".
    //   - LIMITE_DESCRIPCION_MIN: mínimo de caracteres de la descripción: 20.
    //   - || (o): basta con que una de las condiciones sea verdadera.
    //   - >: significa "mayor que".
    //   - LIMITE_DESCRIPCION_MAX: máximo de caracteres de la descripción: 500.
    //   - FA12: flujo alterno 12 del CU-04; su mensaje es "La descripción debe tener entre 20 y 500 caracteres".
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - CU-04: caso de uso número 4, Gestionar catálogo; un caso de uso es una tarea que el sistema permite hacer.
    // ───────────────────────────────────────────────────────────
    function validarDescripcion(control) {
        const valor = control.value;
        if (estaVacio(valor)) {
            return MENSAJES.FA06;
        }
        const total = contarCaracteres(valor.trim());
        if (total < LIMITE_DESCRIPCION_MIN || total > LIMITE_DESCRIPCION_MAX) {
            return MENSAJES.FA12;
        }
        return '';
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función validarArchivoWord
    // Comentario técnico: Revisa el archivo Word: que exista si es plantilla nueva (FA09), que termine en .docx (FA18) y que no pese más de 5 MB (FA19).
    // Función técnica:    Al editar, si no se elige archivo, no hay error: se conserva el actual.
    // Rol arquitectónico: Validador de un campo de archivo.
    // Diccionario:
    //   - control.files: lista de archivos que el usuario escogió en el campo de archivo.
    //   - formulario.dataset.modo: lee el atributo data-modo del formulario; vale 'nueva' o 'editar'.
    //   - archivos[0]: el primer archivo de la lista.
    //   - archivo.name: nombre del archivo. archivo.size: peso en bytes.
    //   - toLowerCase(): convierte un texto a minúsculas, así ".DOCX" también se acepta.
    //   - !==: pregunta "¿es distinto de?".
    //   - function: palabra que define una función.
    //   - validarArchivoWord: función que revisa el archivo Word.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    //   - ! (negación): invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
    //   - || (o): basta con que una de las condiciones sea verdadera.
    //   - length: cantidad de elementos o de caracteres.
    //   - ===: pregunta si dos valores son exactamente iguales.
    //   - return: termina la función y entrega un resultado.
    //   - MENSAJES: objeto con los textos de error del formulario.
    //   - FA09: flujo alterno 09 del CU-04; su mensaje es "Adjunte el archivo Word".
    //   - ext: variable con la extensión en minúsculas.
    //   - extensionDe: función que entrega la extensión de un nombre de archivo.
    //   - FA18: flujo alterno 18 del CU-04; su mensaje es "El archivo debe ser un documento Word (.docx)".
    //   - size: peso del archivo en bytes.
    //   - >: significa "mayor que".
    //   - LIMITE_WORD_BYTES: peso máximo del archivo Word: 5 MB.
    //   - FA19: flujo alterno 19 del CU-04; su mensaje es "El archivo Word no puede superar 5 MB".
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - CU-04: caso de uso número 4, Gestionar catálogo; un caso de uso es una tarea que el sistema permite hacer.
    // ───────────────────────────────────────────────────────────
    function validarArchivoWord(control) {
        const archivos = control.files;
        const modo = formulario.dataset.modo;
        if (!archivos || archivos.length === 0) {
            if (modo === 'nueva') {
                return MENSAJES.FA09;
            }
            return '';
        }
        const archivo = archivos[0];
        const ext = extensionDe(archivo.name).toLowerCase();
        if (ext !== '.docx') {
            return MENSAJES.FA18;
        }
        if (archivo.size > LIMITE_WORD_BYTES) {
            return MENSAJES.FA19;
        }
        return '';
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función validarPortada
    // Comentario técnico: Revisa la imagen de portada: que exista si es plantilla nueva (FA10), que sea JPG, JPEG o PNG (FA20) y que no pese más de 2 MB (FA21).
    // Función técnica:    Al editar, si no se elige imagen, no hay error: se conserva la actual.
    // Rol arquitectónico: Validador de un campo de archivo; funciona igual que validarArchivoWord.
    // Diccionario:
    //   - size: peso del archivo en bytes.
    //   - &&: significa "y": deben cumplirse todas las condiciones (aquí, no es ninguna de las tres extensiones permitidas).
    //   - JPG, JPEG, PNG: tipos de archivo de imagen muy comunes.
    //   - function: palabra que define una función.
    //   - validarPortada: función que revisa la imagen de portada.
    //   - control: el campo de la página que se revisa o se modifica.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - archivos: lista de archivos elegidos en el campo.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - files: lista de archivos elegidos.
    //   - modo: variable que indica si el formulario es para una plantilla nueva o para editar.
    //   - formulario: variable que guarda el formulario de la plantilla.
    //   - dataset: permite leer los atributos data- de un elemento.
    //   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    //   - ! (negación): invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
    //   - || (o): basta con que una de las condiciones sea verdadera.
    //   - length: cantidad de elementos o de caracteres.
    //   - ===: pregunta si dos valores son exactamente iguales.
    //   - return: termina la función y entrega un resultado.
    //   - MENSAJES: objeto con los textos de error del formulario.
    //   - FA10: flujo alterno 10 del CU-04; su mensaje es "Adjunte la imagen de portada".
    //   - archivo: el primer archivo elegido.
    //   - ext: variable con la extensión en minúsculas.
    //   - extensionDe: función que entrega la extensión de un nombre de archivo.
    //   - name: nombre del archivo.
    //   - toLowerCase: convierte el texto a minúsculas.
    //   - !==: pregunta si dos valores son distintos.
    //   - FA20: flujo alterno 20 del CU-04; su mensaje es "La portada debe ser una imagen JPG o PNG".
    //   - >: significa "mayor que".
    //   - LIMITE_PORTADA_BYTES: peso máximo de la portada: 2 MB.
    //   - FA21: flujo alterno 21 del CU-04; su mensaje es "La portada no puede superar 2 MB".
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - CU-04: caso de uso número 4, Gestionar catálogo; un caso de uso es una tarea que el sistema permite hacer.
    // ───────────────────────────────────────────────────────────
    function validarPortada(control) {
        const archivos = control.files;
        const modo = formulario.dataset.modo;
        if (!archivos || archivos.length === 0) {
            if (modo === 'nueva') {
                return MENSAJES.FA10;
            }
            return '';
        }
        const archivo = archivos[0];
        const ext = extensionDe(archivo.name).toLowerCase();
        if (ext !== '.jpg' && ext !== '.jpeg' && ext !== '.png') {
            return MENSAJES.FA20;
        }
        if (archivo.size > LIMITE_PORTADA_BYTES) {
            return MENSAJES.FA21;
        }
        return '';
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Lista CAMPOS
    // Comentario técnico: Lista con los ocho campos del formulario; cada uno dice cuál es su campo, su párrafo de error y su validador.
    // Función técnica:    Recorrer los campos con un solo ciclo en vez de repetir código ocho veces.
    // Rol arquitectónico: Tabla de configuración de las validaciones.
    // Diccionario:
    //   - arreglo (array): lista de valores entre corchetes [ ].
    //   - idControl: id del campo de entrada o de la lista desplegable.
    //   - idError: id del párrafo donde se escribe el mensaje de error de ese campo.
    //   - validador: la función que revisa el campo; se guarda la función misma, sin ejecutarla (por eso no lleva paréntesis).
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - CAMPOS: lista con los ocho campos del formulario y la función que revisa cada uno.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - validarNombre: función que revisa el nombre.
    //   - validarVersion: función que revisa la versión.
    //   - validarCategoria: función que revisa la categoría.
    //   - validarEstado: función que revisa el estado.
    //   - validarPrecio: función que revisa el precio.
    //   - validarDescripcion: función que revisa la descripción.
    //   - validarArchivoWord: función que revisa el archivo Word.
    //   - validarPortada: función que revisa la imagen de portada.
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - elemento: pieza de la página o de una lista.
    //   - ciclo: repetición de unas instrucciones.
    // ───────────────────────────────────────────────────────────
    const CAMPOS = [
        { idControl: 'campo-nombre', idError: 'error-nombre', validador: validarNombre },
        { idControl: 'campo-version', idError: 'error-version', validador: validarVersion },
        { idControl: 'campo-categoria', idError: 'error-categoria', validador: validarCategoria },
        { idControl: 'campo-estado', idError: 'error-estado', validador: validarEstado },
        { idControl: 'campo-precio', idError: 'error-precio', validador: validarPrecio },
        { idControl: 'campo-descripcion', idError: 'error-descripcion', validador: validarDescripcion },
        { idControl: 'campo-archivo-word', idError: 'error-archivo-word', validador: validarArchivoWord },
        { idControl: 'campo-portada', idError: 'error-portada', validador: validarPortada }
    ];

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función mostrarError
    // Comentario técnico: Escribe el mensaje de error debajo del campo y marca el campo con borde rojo.
    // Función técnica:    Mostrar al usuario qué campo falló y por qué.
    // Rol arquitectónico: Función de presentación de errores.
    // Diccionario:
    //   - campo: uno de los elementos de la lista CAMPOS.
    //   - textContent: el texto de un elemento; escribirlo reemplaza lo que había.
    //   - classList.add('input-error'): agrega la clase CSS "input-error", que pinta el campo en rojo.
    //   - Observación: el CSS oculta el párrafo cuando está vacío (regla :empty), por eso se asigna texto exacto, sin espacios sobrantes.
    //   - if (parrafoError): se ejecuta solo si el elemento existe.
    //   - function: palabra que define una función.
    //   - mostrarError: función que muestra el error de un campo.
    //   - mensaje: texto del error; vacío si no hay error.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - document: representa la página completa.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - getElementById: busca en la página el elemento que tiene ese id.
    //   - idError: id del párrafo de error.
    //   - control: el campo de la página que se revisa o se modifica.
    //   - idControl: id del campo de entrada.
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - elemento: pieza de la página o de una lista.
    //   - clase CSS: nombre que se pone a un elemento para darle un estilo.
    // ───────────────────────────────────────────────────────────
    function mostrarError(campo, mensaje) {
        const parrafoError = document.getElementById(campo.idError);
        const control = document.getElementById(campo.idControl);
        if (parrafoError) {
            parrafoError.textContent = mensaje;
        }
        if (control) {
            control.classList.add('input-error');
        }
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función limpiarError
    // Comentario técnico: Borra el mensaje de error del campo y le quita el borde rojo.
    // Función técnica:    Dejar el campo con su aspecto normal cuando ya está bien.
    // Rol arquitectónico: Función de presentación de errores.
    // Diccionario:
    //   - classList.remove('input-error'): quita la clase CSS "input-error".
    //   - textContent = '': deja el párrafo vacío; el CSS lo oculta.
    //   - function: palabra que define una función.
    //   - limpiarError: función que borra el error de un campo.
    //   - campo: un elemento de la lista CAMPOS.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - parrafoError: variable con el párrafo donde se escribe el error.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - document: representa la página completa.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - getElementById: busca en la página el elemento que tiene ese id.
    //   - idError: id del párrafo de error.
    //   - control: el campo de la página que se revisa o se modifica.
    //   - idControl: id del campo de entrada.
    //   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - clase CSS: nombre que se pone a un elemento para darle un estilo.
    // ───────────────────────────────────────────────────────────
    function limpiarError(campo) {
        const parrafoError = document.getElementById(campo.idError);
        const control = document.getElementById(campo.idControl);
        if (parrafoError) {
            parrafoError.textContent = '';
        }
        if (control) {
            control.classList.remove('input-error');
        }
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función validarFormulario
    // Comentario técnico: Revisa los ocho campos en orden, muestra o limpia los errores y deja el cursor en el primer campo con error.
    // Función técnica:    Devolver cuántos campos tienen error; si es 0, el formulario puede enviarse.
    // Rol arquitectónico: Coordinador de todas las validaciones.
    // Diccionario:
    //   - error-servidor: caja que muestra errores técnicos que vinieron del servidor; se borra antes de revisar de nuevo.
    //   - totalErrores: contador de campos con error; empieza en 0.
    //   - primerControlConError: guarda el primer campo con error; empieza en null (nada).
    //   - null: valor que significa "nada".
    //   - for: ciclo que repite un bloque; aquí, una vez por cada campo de CAMPOS.
    //   - continue: salta al siguiente campo del ciclo.
    //   - campo.validador(control): ejecuta la función de revisión de ese campo.
    //   - mensaje !== '': si hay mensaje, hay error.
    //   - totalErrores++: suma 1 al contador.
    //   - focus(): lleva el cursor al campo indicado.
    //   - function: palabra que define una función.
    //   - validarFormulario: función que revisa todos los campos y cuenta los errores.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - errorServidor: variable con la caja de errores que vienen del servidor.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - document: representa la página completa.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - getElementById: busca en la página el elemento que tiene ese id.
    //   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    //   - textContent: texto que contiene un elemento.
    //   - let: crea una variable cuyo valor sí puede cambiar.
    //   - i: variable que lleva la cuenta o la posición dentro del ciclo.
    //   - <: significa "menor que".
    //   - CAMPOS: lista con los ocho campos del formulario y la función que revisa cada uno.
    //   - length: cantidad de elementos o de caracteres.
    //   - ++: suma 1 a la variable.
    //   - idControl: id del campo de entrada.
    //   - ! (negación): invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
    //   - !==: pregunta si dos valores son distintos.
    //   - mostrarError: función que muestra el error de un campo.
    //   - else: significa "en caso contrario".
    //   - limpiarError: función que borra el error de un campo.
    //   - return: termina la función y entrega un resultado.
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - servidor: computador donde corre el sistema.
    //   - ciclo: repetición de unas instrucciones.
    // ───────────────────────────────────────────────────────────
    function validarFormulario() {
        const errorServidor = document.getElementById('error-servidor');
        if (errorServidor) {
            errorServidor.textContent = '';
        }

        let totalErrores = 0;
        let primerControlConError = null;

        for (let i = 0; i < CAMPOS.length; i++) {
            const campo = CAMPOS[i];
            const control = document.getElementById(campo.idControl);
            if (!control) {
                continue;
            }
            const mensaje = campo.validador(control);
            if (mensaje !== '') {
                mostrarError(campo, mensaje);
                totalErrores++;
                if (!primerControlConError) {
                    primerControlConError = control;
                }
            } else {
                limpiarError(campo);
            }
        }

        if (primerControlConError) {
            primerControlConError.focus();
        }

        return totalErrores;
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           formulario.addEventListener('submit', ...)
    // Comentario técnico: Cuando el usuario pulsa "Guardar", ejecuta las validaciones y, si hay errores, cancela el envío.
    // Función técnica:    Evitar que el navegador envíe un formulario en el que se detectaron errores; el servidor vuelve a revisar.
    // Rol arquitectónico: "Portero" del envío del formulario.
    // Diccionario:
    //   - submit: evento que ocurre al enviar un formulario.
    //   - evento: objeto con información de lo que pasó.
    //   - preventDefault(): cancela lo que el navegador haría normalmente; aquí, enviar el formulario.
    //   - errores > 0: pregunta si hay al menos un error.
    //   - Observación: el formulario tiene "novalidate" en el HTML, así el navegador no usa sus propios mensajes.
    //   - formulario: variable que guarda el formulario de la plantilla.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - addEventListener: indica qué función ejecutar cuando ocurra un evento.
    //   - function: palabra que define una función.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - validarFormulario: función que revisa todos los campos y cuenta los errores.
    //   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    //   - >: significa "mayor que".
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - navegador: programa para ver páginas web, como Chrome o Edge.
    //   - servidor: computador donde corre el sistema.
    //   - HTML: lenguaje que define el contenido de una página web.
    // ───────────────────────────────────────────────────────────
    formulario.addEventListener('submit', function (evento) {
        const errores = validarFormulario();
        if (errores > 0) {
            evento.preventDefault();
        }
    });

    // ───────────────────────────────────────────────────────────
    // Elemento:           Ciclo de corrección en vivo (eventos blur y change)
    // Comentario técnico: Para cada campo, vuelve a revisar cuando el usuario sale del campo (blur) o cambia su valor (change), pero solo si el campo ya tenía un error visible.
    // Función técnica:    Que el mensaje de error desaparezca apenas el usuario corrige el dato, sin esperar a pulsar "Guardar".
    // Rol arquitectónico: Retroalimentación inmediata para el usuario.
    // Diccionario:
    //   - blur: evento que ocurre cuando un campo pierde el foco (por un clic fuera o con la tecla Tab).
    //   - change: evento que ocurre al elegir otra opción o archivo; en un campo de texto, al salir de él después de cambiarlo.
    //   - foco: el campo donde está el cursor en este momento.
    //   - const revalidarSiTieneError = () => { ... }: función de flecha, una forma corta de escribir una función; recuerda el campo y el control de su vuelta del ciclo.
    //   - parrafoError.textContent.trim() !== '': pregunta si el párrafo de error tiene texto.
    //   - &&: significa "y": deben cumplirse las dos condiciones.
    //   - Observación: si el campo no tenía error, no se vuelve a revisar al salir de él.
    //   - for: ciclo que repite un bloque mientras se cumpla su condición, normalmente llevando una cuenta.
    //   - let: crea una variable cuyo valor sí puede cambiar.
    //   - i: variable que lleva la cuenta o la posición dentro del ciclo.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - <: significa "menor que".
    //   - CAMPOS: lista con los ocho campos del formulario y la función que revisa cada uno.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - length: cantidad de elementos o de caracteres.
    //   - ++: suma 1 a la variable.
    //   - campo: un elemento de la lista CAMPOS.
    //   - control: el campo de la página que se revisa o se modifica.
    //   - document: representa la página completa.
    //   - getElementById: busca en la página el elemento que tiene ese id.
    //   - idControl: id del campo de entrada.
    //   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    //   - ! (negación): invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
    //   - continue: salta a la siguiente vuelta del ciclo.
    //   - => (flecha): escribe una función en forma corta.
    //   - idError: id del párrafo de error.
    //   - !==: pregunta si dos valores son distintos.
    //   - mensaje: texto del error; vacío si no hay error.
    //   - validador: función que revisa el campo.
    //   - ===: pregunta si dos valores son exactamente iguales.
    //   - limpiarError: función que borra el error de un campo.
    //   - else: significa "en caso contrario".
    //   - mostrarError: función que muestra el error de un campo.
    //   - addEventListener: indica qué función ejecutar cuando ocurra un evento.
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - evento: algo que pasa en la página, como un clic.
    //   - ciclo: repetición de unas instrucciones.
    // ───────────────────────────────────────────────────────────
    for (let i = 0; i < CAMPOS.length; i++) {
        const campo = CAMPOS[i];
        const control = document.getElementById(campo.idControl);
        if (!control) {
            continue;
        }

        const revalidarSiTieneError = () => {
            const parrafoError = document.getElementById(campo.idError);
            if (parrafoError && parrafoError.textContent.trim() !== '') {
                const mensaje = campo.validador(control);
                if (mensaje === '') {
                    limpiarError(campo);
                } else {
                    mostrarError(campo, mensaje);
                }
            }
        };

        control.addEventListener('blur', revalidarSiTieneError);
        control.addEventListener('change', revalidarSiTieneError);
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Limpieza del aviso de archivo (FA-22) en los campos Word y Portada
    // Comentario técnico: Cuando el usuario escoge un archivo, borra el aviso "Vuelva a seleccionar el archivo".
    // Función técnica:    Quitar el aviso del servidor apenas el usuario ya hizo lo que pedía.
    // Rol arquitectónico: Limpieza de mensajes de apoyo.
    // Diccionario:
    //   - FA-22: flujo alterno 22; el navegador no conserva los archivos cuando el servidor rechaza el formulario, así que se pide escogerlos otra vez.
    //   - aviso-archivo-word y aviso-portada: ids de los párrafos donde se escribe ese aviso.
    //   - change: evento que ocurre cuando el usuario escoge un archivo.
    //   - function () { ... }: función anónima que se ejecuta cuando ocurre el evento.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - controlWord: variable con el campo del archivo Word.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - document: representa la página completa.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - getElementById: busca en la página el elemento que tiene ese id.
    //   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    //   - addEventListener: indica qué función ejecutar cuando ocurra un evento.
    //   - avisoWord: variable con el párrafo de aviso del Word.
    //   - textContent: texto que contiene un elemento.
    //   - controlPortada: variable con el campo de la portada.
    //   - avisoPortada: variable con el párrafo de aviso de la portada.
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - evento: algo que pasa en la página, como un clic.
    //   - navegador: programa para ver páginas web, como Chrome o Edge.
    //   - servidor: computador donde corre el sistema.
    // ───────────────────────────────────────────────────────────
    const controlWord = document.getElementById('campo-archivo-word');
    if (controlWord) {
        controlWord.addEventListener('change', function () {
            const avisoWord = document.getElementById('aviso-archivo-word');
            if (avisoWord) {
                avisoWord.textContent = '';
            }
        });
    }

    const controlPortada = document.getElementById('campo-portada');
    if (controlPortada) {
        controlPortada.addEventListener('change', function () {
            const avisoPortada = document.getElementById('aviso-portada');
            if (avisoPortada) {
                avisoPortada.textContent = '';
            }
        });
    }

});


// ═══════════════════════════════════════════════════════════
// ARCHIVO:    catalogo_ventana.js
// FUNCIÓN:    Control de apertura, limpieza y navegación accesible de la ventana modal del catálogo (CU-04)
// PROYECTO:   PMV Plataforma Legalis — SENA ADSO
// VERSIÓN:    1.1 (Incremento 4, comentado en lenguaje sencillo para aprendizaje)
// ═══════════════════════════════════════════════════════════
//
// ¿Qué hace este archivo?
// Maneja la ventana emergente donde se registra o se edita una plantilla:
//   1. La abre sola cuando el servidor lo pide (por ejemplo, al editar o si hubo errores).
//   2. La abre con el botón "Nueva plantilla", dejando el formulario limpio.
//   3. Hace que la tecla Escape lleve de vuelta al listado, igual que el botón "Cancelar".
// Trabaja junto con gestionar_catalogo.html (la pantalla) y catalogo_validaciones.js (la revisión de campos).
//
// Palabras que se repiten en este archivo:
//   - JavaScript: lenguaje que hace que la página reaccione en el navegador.
//   - lado del cliente: lo que se ejecuta en el navegador del usuario, no en el servidor.
//   - ventana modal: ventana emergente que bloquea lo que hay detrás hasta cerrarse.
//   - dialog: etiqueta HTML5 que crea una ventana emergente nativa del navegador.
//   - DOM: la "estructura" de la página que el navegador arma en memoria; JavaScript la usa para encontrar y cambiar elementos.
//   - elemento / nodo: una pieza de la página (un campo, un párrafo, un botón).
//   - id: nombre único de un elemento de la página.
//   - evento: algo que pasa en la página (un clic, pulsar una tecla, cargar la página).
//   - función: grupo de instrucciones con un nombre, que se ejecuta cuando se la llama.
//   - const: crea un dato que no se puede volver a asignar.
//   - null: valor que significa "nada"; getElementById lo devuelve si no encuentra el elemento.
//   - Las líneas que empiezan con // son comentarios; el navegador las ignora.
// ═══════════════════════════════════════════════════════════

// ───────────────────────────────────────────────────────────
// Elemento:           document.addEventListener('DOMContentLoaded', function () { ... })
// Comentario técnico: Pide al navegador que ejecute todo el código de este archivo cuando termine de armar la página.
// Función técnica:    Esperar a que existan la ventana, el botón y el formulario antes de buscarlos.
// Rol arquitectónico: Punto de arranque del comportamiento de la ventana.
// Diccionario:
//   - document: representa la página completa.
//   - addEventListener('evento', función): "cuando pase este evento, ejecuta esta función".
//   - DOMContentLoaded: evento que el navegador lanza cuando terminó de leer el HTML.
//   - function () { ... }: función sin nombre (anónima) que contiene todo el código de este archivo.
//   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
//   - elemento: pieza de la página o de una lista.
//   - navegador: programa para ver páginas web, como Chrome o Edge.
//   - HTML: lenguaje que define el contenido de una página web.
//   - formulario: conjunto de campos que se llenan y se envían juntos.
// ───────────────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', function () {

    // ───────────────────────────────────────────────────────────
    // Elemento:           const ventana = document.getElementById('ventana-plantilla')
    // Comentario técnico: Busca la ventana emergente por su id y la guarda en la variable "ventana".
    // Función técnica:    Tener la ventana a mano para abrirla y escuchar sus eventos.
    // Rol arquitectónico: Referencia al componente principal de este archivo.
    // Diccionario:
    //   - getElementById: busca un elemento de la página por su id.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - ventana-plantilla: id del elemento <dialog> en gestionar_catalogo.html.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - document: representa la página completa.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - elemento: pieza de la página o de una lista.
    //   - evento: algo que pasa en la página, como un clic.
    // ───────────────────────────────────────────────────────────
    const ventana = document.getElementById('ventana-plantilla');

    // ───────────────────────────────────────────────────────────
    // Elemento:           if (!ventana) { return; }
    // Comentario técnico: Pregunta si la ventana NO existe en esta página; si no existe, termina el código.
    // Función técnica:    Evitar errores si el archivo se carga en una página que no tiene la ventana.
    // Rol arquitectónico: Guarda de seguridad al inicio.
    // Diccionario:
    //   - if: palabra que significa "si". Ejecuta lo de adentro solo si la condición es verdadera.
    //   - !: símbolo de negación; "!ventana" es verdadero si no se encontró la ventana.
    //   - return: termina la función; el resto del código no se ejecuta.
    //   - ventana: variable que guarda la ventana emergente.
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    // ───────────────────────────────────────────────────────────
    if (!ventana) {
        return;
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Referencias: botonNuevaPlantilla, formularioPlantilla, enlaceCancelar y campoNombre
    // Comentario técnico: Busca cuatro elementos de la página y guarda cada uno en su propia variable.
    // Función técnica:    Tener a mano el botón que abre la ventana, el formulario, el enlace "Cancelar" y el primer campo para dejarle el cursor.
    // Rol arquitectónico: Conjunto de referencias que usa el resto del archivo.
    // Diccionario:
    //   - boton-nueva-plantilla: id del botón "Nueva plantilla".
    //   - formulario-plantilla: id del formulario de la ventana.
    //   - enlace-cancelar: id del enlace "Cancelar".
    //   - campo-nombre: id de la caja donde se escribe el nombre.
    //   - Observación: si alguno no existe, su variable vale null y más abajo se revisa antes de usarla.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - botonNuevaPlantilla: variable con el botón "Nueva plantilla".
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - document: representa la página completa.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - getElementById: busca en la página el elemento que tiene ese id.
    //   - formularioPlantilla: variable con el formulario de la ventana.
    //   - enlaceCancelar: variable con el enlace "Cancelar".
    //   - campoNombre: variable con la caja donde se escribe el nombre.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - formulario: conjunto de campos que se llenan y se envían juntos.
    // ───────────────────────────────────────────────────────────
    const botonNuevaPlantilla = document.getElementById('boton-nueva-plantilla');
    const formularioPlantilla = document.getElementById('formulario-plantilla');
    const enlaceCancelar = document.getElementById('enlace-cancelar');
    const campoNombre = document.getElementById('campo-nombre');

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función limpiarVentana
    // Comentario técnico: Devuelve los campos a su valor inicial, quita los bordes rojos y vacía todos los mensajes de error y de aviso.
    // Función técnica:    Que al abrir "Nueva plantilla" no queden datos ni errores de una vez anterior.
    // Rol arquitectónico: Función de limpieza de la interfaz.
    // Diccionario:
    //   - reset(): orden de los formularios que devuelve cada campo a su valor inicial.
    //   - querySelectorAll('input, select, textarea'): busca todos los campos input (texto, número o archivo), las listas select y las áreas textarea.
    //   - selector CSS: forma de indicar qué elementos buscar; '.error-campo' busca los que tienen esa clase.
    //   - forEach(function (x) { ... }): repite lo de adentro una vez por cada elemento encontrado.
    //   - classList.remove('input-error'): quita la clase CSS que pinta el campo en rojo.
    //   - textContent = '': deja el texto de un elemento vacío; el CSS oculta los párrafos vacíos.
    //   - error-campo: clase de los párrafos de error de cada campo.
    //   - aviso-archivo-word y aviso-portada: ids de los avisos "Vuelva a seleccionar el archivo".
    //   - error-servidor: id de la caja de errores técnicos del servidor.
    //   - limpiarVentana: función que deja la ventana sin datos ni mensajes.
    //   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    //   - formularioPlantilla: variable con el formulario de la ventana.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - const: crea un nombre al que no se le puede asignar otro valor después.
    //   - controles: lista de los campos del formulario.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - control: el campo de la página que se revisa o se modifica.
    //   - parrafosError: lista de los párrafos de error.
    //   - parrafo: cada párrafo de error de la lista.
    //   - avisoArchivoWord: variable con el párrafo de aviso del Word.
    //   - document: representa la página completa.
    //   - getElementById: busca en la página el elemento que tiene ese id.
    //   - avisoPortada: variable con el párrafo de aviso de la portada.
    //   - errorServidor: variable con la caja de errores que vienen del servidor.
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - servidor: computador donde corre el sistema.
    //   - clase CSS: nombre que se pone a un elemento para darle un estilo.
    //   - formulario: conjunto de campos que se llenan y se envían juntos.
    // ───────────────────────────────────────────────────────────
    function limpiarVentana() {
        // Primero se revisa que el formulario exista; si existe, se restablecen sus campos.
        if (formularioPlantilla) {
            formularioPlantilla.reset();

            // Se quita el borde rojo de todos los campos de entrada.
            const controles = formularioPlantilla.querySelectorAll('input, select, textarea');
            controles.forEach(function (control) {
                control.classList.remove('input-error');
            });

            // Se vacían todos los párrafos de error, uno por cada campo.
            const parrafosError = formularioPlantilla.querySelectorAll('.error-campo');
            parrafosError.forEach(function (parrafo) {
                parrafo.textContent = '';
            });
        }

        // Se vacían los avisos de volver a seleccionar archivo (Word y portada).
        const avisoArchivoWord = document.getElementById('aviso-archivo-word');
        if (avisoArchivoWord) {
            avisoArchivoWord.textContent = '';
        }

        const avisoPortada = document.getElementById('aviso-portada');
        if (avisoPortada) {
            avisoPortada.textContent = '';
        }

        // Se vacía la caja de error general del servidor.
        const errorServidor = document.getElementById('error-servidor');
        if (errorServidor) {
            errorServidor.textContent = '';
        }
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Apertura automática: if (ventana.dataset.abrirAlCargar === 'si' && !ventana.open)
    // Comentario técnico: Si el servidor marcó la ventana para abrirse y todavía está cerrada, la abre como ventana modal y deja el cursor en el campo Nombre.
    // Función técnica:    Mostrar la ventana de edición, o la de registro con los errores, apenas carga la página.
    // Rol arquitectónico: Une lo que decide el servidor con lo que ve el usuario.
    // Diccionario:
    //   - dataset: forma de leer los atributos "data-..." de un elemento. El atributo data-abrir-al-cargar se lee como abrirAlCargar.
    //   - data-abrir-al-cargar="si": marca que gestionar_catalogo.html escribe solo cuando el servidor envía popup.
    //   - ===: pregunta "¿es exactamente igual a?".
    //   - &&: significa "y": deben cumplirse las dos condiciones.
    //   - ventana.open: dice si la ventana ya está abierta (true) o cerrada (false).
    //   - showModal(): abre la ventana como modal, con el fondo oscurecido y el resto de la página bloqueado.
    //   - focus(): lleva el cursor a un campo.
    //   - if (campoNombre): solo si el campo existe.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - abrirAlCargar: dato del atributo data-abrir-al-cargar; "si" pide abrir la ventana.
    //   - ! (negación): invierte una condición: lo verdadero pasa a falso y lo falso a verdadero.
    //   - elemento: pieza de la página o de una lista.
    //   - servidor: computador donde corre el sistema.
    //   - modal: ventana que impide usar lo que está detrás hasta cerrarla.
    //   - atributo: dato adicional escrito dentro de una etiqueta de la página.
    // ───────────────────────────────────────────────────────────
    if (ventana.dataset.abrirAlCargar === 'si' && !ventana.open) {
        ventana.showModal();
        if (campoNombre) {
            campoNombre.focus();
        }
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Clic en el botón "Nueva plantilla"
    // Comentario técnico: Cuando el usuario pulsa el botón, limpia la ventana, la abre y deja el cursor en el campo Nombre.
    // Función técnica:    Abrir un formulario en blanco para registrar una plantilla nueva.
    // Rol arquitectónico: Acción del usuario que abre el registro.
    // Diccionario:
    //   - click: evento que ocurre al pulsar un botón o un enlace.
    //   - limpiarVentana(): función de arriba que deja todo en blanco.
    //   - showModal(): abre la ventana como modal.
    //   - if (botonNuevaPlantilla): solo si el botón existe.
    //   - Observación: reset() devuelve los campos a como los escribió el HTML al cargar la página; en la pantalla normal del listado, eso es en blanco.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - addEventListener: indica qué función ejecutar cuando ocurra un evento.
    //   - function: palabra que define una función.
    //   - ventana: variable que guarda la ventana emergente.
    //   - campoNombre: variable con la caja donde se escribe el nombre.
    //   - focus: lleva el cursor del teclado a un elemento.
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - evento: algo que pasa en la página, como un clic.
    //   - HTML: lenguaje que define el contenido de una página web.
    //   - modal: ventana que impide usar lo que está detrás hasta cerrarla.
    //   - formulario: conjunto de campos que se llenan y se envían juntos.
    // ───────────────────────────────────────────────────────────
    if (botonNuevaPlantilla) {
        botonNuevaPlantilla.addEventListener('click', function () {
            limpiarVentana();
            ventana.showModal();
            if (campoNombre) {
                campoNombre.focus();
            }
        });
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Evento cancel de la ventana (tecla Escape)
    // Comentario técnico: Cuando el usuario pulsa Escape, cancela el cierre normal y manda al navegador a la dirección del enlace "Cancelar".
    // Función técnica:    Que Escape haga lo mismo que "Cancelar": volver al listado limpio, sin dejar la página con datos viejos.
    // Rol arquitectónico: Accesibilidad y navegación con teclado.
    // Diccionario:
    //   - cancel: evento que lanza la ventana <dialog> cuando el usuario pulsa la tecla Escape.
    //   - evento: objeto con información de lo que pasó.
    //   - preventDefault(): cancela lo que el navegador haría normalmente; aquí, cerrar la ventana.
    //   - enlaceCancelar.href: dirección a la que lleva el enlace "Cancelar" (el listado del catálogo).
    //   - window.location.href = dirección: ordena al navegador ir a esa dirección, igual que escribirla en la barra.
    //   - accesibilidad: hacer la página cómoda para quien usa teclado o lector de pantalla.
    //   - Observación: al volver a cargar el listado se pierde lo que el usuario había escrito en la ventana.
    //   - ventana: variable que guarda la ventana emergente.
    //   - . (punto): sirve para entrar en algo o pedirle una acción; en a.b se usa la parte b que pertenece a la parte a.
    //   - addEventListener: indica qué función ejecutar cuando ocurra un evento.
    //   - function: palabra que define una función.
    //   - if: significa "si"; lo que depende de él se ejecuta solo cuando la condición es verdadera.
    //   - && (y): deben cumplirse las dos condiciones.
    //   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
    //   - función: grupo de instrucciones con nombre que se ejecuta cuando se le llama.
    //   - variable: nombre que guarda un dato para usarlo después.
    //   - elemento: pieza de la página o de una lista.
    //   - navegador: programa para ver páginas web, como Chrome o Edge.
    //   - lector de pantalla: programa que lee en voz alta lo que hay en la página.
    // ───────────────────────────────────────────────────────────
    ventana.addEventListener('cancel', function (evento) {
        evento.preventDefault();
        if (enlaceCancelar && enlaceCancelar.href) {
            window.location.href = enlaceCancelar.href;
        }
    });

});


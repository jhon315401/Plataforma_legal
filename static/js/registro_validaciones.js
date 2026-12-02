// ============================================================
// ARCHIVO:    registro_validaciones.js
// FUNCIÓN:    Validaciones del lado del cliente para el formulario
// PROYECTO:   PMV Plataforma Legal — SENA ADSO
// VERSIÓN:    2.0 (Optimizado y Fácil)
// ============================================================

// == SECCIÓN 1: CONTROLADOR DE EVENTOS ==========================

// document: Objeto global del navegador que representa el documento
//           HTML cargado en la página y proporciona métodos para
//           acceder y manipular sus elementos.
// addEventListener(): Método del objeto document utilizado para
//                      registrar un controlador de eventos (event listener).
//                      Permite ejecutar una función cuando ocurre el
//                      evento especificado.
// 'DOMContentLoaded': Evento que se dispara cuando el navegador ha
//                      terminado de analizar (parsear) el documento HTML
//                      y el DOM ya está construido, sin necesidad de
//                      esperar a que terminen de cargar imágenes,
//                      hojas de estilo u otros recursos externos.
// function(): Función anónima que se ejecutará automáticamente cuando
//             ocurra el evento 'DOMContentLoaded'.
// (): Indica que la función no recibe parámetros directamente.
// La instrucción registra un evento para ejecutar la función únicamente
// cuando el DOM de la página haya sido completamente construido. //investigar DOMcontentLoaded sobre todo.
// ───────────────────────────────────────────────────────────
// Elemento:           document.addEventListener('DOMContentLoaded', function() { ... })
// Comentario técnico: Espera a que el formulario de registro termine de cargar y enlaza su evento submit con las validaciones del lado del cliente.
// Función técnica:    Revisar todos los campos del registro antes de enviar los datos al servidor (CU-01).
// Rol arquitectónico: Punto de entrada de la validación de comodidad en la Vista de registro.
// Diccionario:
//   - DOMContentLoaded: evento que se dispara cuando el HTML ya está listo en el navegador.
// ───────────────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', function() {

    // const: Palabra reservada de JavaScript utilizada para declarar
    //        una variable cuyo valor no puede ser reasignado después de su inicialización.
    // formulario: Nombre de la constante que almacenará la referencia
    //             al elemento HTML correspondiente al formulario.
    // document: Objeto global del navegador que representa el documento
    //           HTML actual y permite acceder a sus elementos.
    // getElementById(): Método del objeto document que busca y devuelve
    //                    el elemento HTML cuyo atributo "id" coincide con el valor proporcionado.
    // 'formulario-registro': Cadena de texto que contiene el identificador
    //                        (id) del formulario que se desea localizar.
    // La instrucción busca en el DOM el elemento cuyo id es
    // "formulario-registro" y almacena su referencia en la constante "formulario".
    const formulario = document.getElementById ('formulario-registro');

    // formulario: Referencia al elemento HTML del formulario obtenida
    //             previamente mediante document.getElementById().
    //
    // addEventListener(): Método de JavaScript que registra un
    //                      controlador de eventos para ejecutar una
    //                      función cuando ocurre un evento específico.
    //
    // 'submit': Evento que se produce cuando el formulario intenta
    //           ser enviado, por ejemplo, al pulsar el botón "Registrarse".
    //
    // function(evento): Función callback que será ejecutada cuando
    //                    ocurra el evento "submit".
    // evento: Parámetro que recibe el objeto Event generado por el
    //         navegador y que contiene información sobre el evento.
    // La instrucción registra un controlador para interceptar el
    // envío del formulario y ejecutar primero las validaciones
    // definidas en JavaScript.// submit y function para aprender.
    formulario.addEventListener('submit', function(evento) {

        // evento: Objeto Event recibido por la función callback.
        // preventDefault(): Método del objeto Event que cancela el
        //                    comportamiento predeterminado asociado al evento.
        //
        // En un formulario HTML, el comportamiento predeterminado del
        // evento "submit" es enviar los datos al servidor y recargar o
        // cambiar la página.
        // La instrucción cancela temporalmente ese comportamiento para
        // permitir que JavaScript ejecute las validaciones antes de enviar los datos. //submit para aprender
        evento.preventDefault();

        // limpiarErrores(): Función definida en el mismo archivo JavaScript.
        //                    Su función es eliminar los mensajes de error
        //                    y las clases visuales de error generadas
        //                    durante una validación anterior.
        // La instrucción ejecuta la limpieza de errores antes de iniciar
        // una nueva validación del formulario.
        limpiarErrores();

        // let: Palabra reservada de JavaScript utilizada para declarar
        //      una variable cuyo valor puede modificarse posteriormente.
        // esValido: Variable utilizada como indicador general del estado
        //           de validación del formulario.
        // true: Valor booleano que representa inicialmente un estado válido.
        // La instrucción inicializa el indicador suponiendo que el
        // formulario es válido hasta que alguna validación determine lo contrario.
        let esValido = true

        // validarObligatorios(): Función que verifica que los campos
        //                        obligatorios contengan información.
        // !: Operador lógico NOT que invierte el valor booleano retornado.
        // Si la función retorna true, !true produce false.
        // Si retorna false, !false produce true.
        // esValido = false: Cambia el indicador general a inválido.
        // La instrucción ejecuta la validación de campos obligatorios
        // y marca el formulario como inválido si dicha validación falla. // ESTUDIAR MAS ESTO
        if (!validarObligatorios ()) esValido = false;

        // validarFormatoCorreo(): Función que verifica que el correo
        //                         electrónico tenga un formato válido.
        // La instrucción ejecuta la validación del correo y establece
        // esValido en false si la validación no es superada.
        if (!validarFormatoCorreo()) esValido = false;

        // validarCoincidencias(): Función que compara el correo con su
        //                         confirmación y la contraseña con su confirmación.
        // La instrucción establece esValido en false si alguna de las
        // comparaciones falla.
        if (!validarCoincidencias()) esValido = false;

        // validarSeguridadClave(): Función que verifica el requisito
        //                          mínimo de longitud de la contraseña.
        // La instrucción establece esValido en false cuando la
        // contraseña no cumple dicha validación.
        if (!validarSeguridadClave()) esValido = false;

        // validarTerminos(): Función que verifica si el usuario marcó
        //                    la casilla de aceptación de términos.
        // La instrucción establece esValido en false si los términos
        // no fueron aceptados.
        if (!validarTerminos()) esValido = false;

        // esValido: Variable booleana que contiene el resultado final
        //           de todas las validaciones ejecutadas anteriormente.
        // La condición verifica si el valor permanece en true.
        // Si alguna validación falló, esValido habrá cambiado a false
        // y este bloque no se ejecutará.
        if  (esValido) {

            // formulario.submit(): Método del objeto HTMLFormElement
            //                      que envía manualmente el formulario.
            // A diferencia del evento "submit" capturado anteriormente,
            // esta llamada permite realizar el envío después de que
            // las validaciones JavaScript hayan sido superadas.
            // La instrucción envía finalmente los datos del formulario
            // hacia la ruta definida en su atributo "action".
            formulario.submit();
        }
        // Finaliza la función callback asociada al evento "submit".
    });

    // == SECCIÓN 2: FUNCIONES DE LÓGICA (VALIDACIONES) ==========

    // function: Palabra reservada de JavaScript utilizada para
    //           declarar una función.
    // validarObligatorios: Nombre de la función encargada de verificar
    //                       que los campos definidos como obligatorios
    //                       contengan información.
    // (): Indica que la función no recibe parámetros directamente.
    // La instrucción define la función que realizará la validación
    // de los campos obligatorios del formulario.
    // ───────────────────────────────────────────────────────────
    // Elemento:           function validarObligatorios()
    // Comentario técnico: Revisa que nombre, correo, confirmación de correo, contraseña y confirmación de contraseña no estén vacíos.
    // Función técnica:    Señalar en el navegador cada campo obligatorio que el usuario haya dejado en blanco (CU-01).
    // Rol arquitectónico: Validación de obligatoriedad en el lado del cliente.
    // Diccionario:
    //   - obligatorio: campo que debe tener contenido antes de enviar el formulario.
    // ───────────────────────────────────────────────────────────
    function validarObligatorios() {

        // let: Palabra reservada utilizada para declarar una variable
        //      cuyo valor puede modificarse posteriormente.
        // ok: Variable booleana utilizada como indicador del resultado
        //     general de la validación.
        // true: Valor booleano que representa inicialmente una
        //       validación correcta.
        // La variable se inicializa en true y cambiará a false si
        // alguno de los campos obligatorios no cumple la validación.
        let ok = true;

        // const: Palabra reservada utilizada para declarar una constante
        //        cuyo valor no puede ser reasignado.
        // campos: Constante que almacena un arreglo (Array) de cadenas
        //         de texto con los identificadores HTML de los campos
        //         que serán sometidos a validación.
        // []: Sintaxis utilizada en JavaScript para crear un arreglo.
        // Cada cadena corresponde al atributo "id" de un elemento HTML.
        // La instrucción define la colección de campos que la función debe revisar.
        const campos = ['nombre_completo', 'correo_electronico','confirmar_correo', 'contrasena' , 'confirmar_contrasena'];

        // forEach(): Método de los arreglos de JavaScript utilizado para
        //            recorrer cada elemento de la colección y ejecutar
        //            una función una vez por cada elemento.
        // id: Parámetro de la función flecha que recibe el valor del
        //     elemento actual del arreglo.
        // =>: Operador utilizado para definir una función flecha
        //     (Arrow Function).
        // La instrucción recorre todos los identificadores almacenados
        // en el arreglo "campos" y ejecuta el bloque de código para
        // cada uno de ellos. //ESTUDIAR
        campos.forEach(id => {

            // const: Declara una constante cuyo valor no puede reasignarse.
            // input: Variable que almacenará la referencia al elemento
            //        HTML correspondiente al identificador actual.
            // document.getElementById(): Método que busca en el DOM
            //                             un elemento cuyo atributo "id"
            //                             coincida con el valor recibido.
            // id: Identificador del campo que se está procesando.
            // La instrucción obtiene del DOM el elemento HTML asociado
            // al campo actual y almacena su referencia en "input". //ESTUDIAR
            const input = document.getElementById(id);

            // if: Estructura condicional utilizada para ejecutar un bloque
            //     cuando una expresión booleana resulta verdadera.
            // value: Propiedad del elemento HTML utilizada para obtener
            //        el contenido actualmente introducido en el campo.
            // trim(): Método de las cadenas de JavaScript que elimina
            //         espacios en blanco al inicio y al final del texto.
            // ===: Operador de comparación estricta. Compara valor y tipo.
            // "": Cadena vacía utilizada para representar ausencia de
            //     contenido en el campo.
            // La instrucción verifica si el campo está vacío después de
            // eliminar espacios en blanco al inicio y al final.
            if (input.value.trim() === "") {

                // mostrarError(): Función definida en el mismo archivo
                //                 encargada de mostrar visualmente un
                //                 mensaje de error asociado al campo.
                // id: Identificador del campo que presentó el error.
                // "Este campo no puede quedar vacío": Mensaje que será
                // mostrado al usuario.
                // La instrucción genera el mensaje de error en la
                // interfaz y aplica el estado visual correspondiente
                // al campo que está vacío.
                mostrarError(id, "Este campo no puede quedar vacio")

                // ok: Variable que almacena el estado general de la validacion.
                // false: Valor booleano que indica que la validacion no fue superada.
                // La instruccion cambia el indicador general a false.
                // porque se encontro al menos un campo obligatorio vacio
                ok = false
            }
        });
        // return: Palabra reservada de JavaScript utilizada para
        //         finalizar la ejecución de la función y devolver
        //         un valor al código que realizó la llamada.
        // ok: Contiene el resultado final de la validación.
        // La instrucción devuelve true cuando todos los campos
        // obligatorios contienen información y false cuando al menos
        // uno de ellos está vacío.
        return ok;
    }

    // Propósito: Validar que el correo tenga estructura de e-mail (usuario@dominio.com)
    // function: Palabra reservada de JavaScript utilizada para declarar una función.
    // validarFormatoCorreo: Nombre de la función encargada de
    //                        verificar que el correo electrónico
    //                        tenga una estructura válida.
    // (): Indica que la función no recibe parámetros directamente.
    // La instrucción define la función que realizará la validación
    // del formato del correo electrónico.
    // ───────────────────────────────────────────────────────────
    // Elemento:           function validarFormatoCorreo()
    // Comentario técnico: Comprueba con una expresión regular que el correo ingresado tenga formato válido.
    // Función técnica:    Avisar al usuario si el correo electrónico está mal escrito antes de enviarlo (CU-01).
    // Rol arquitectónico: Validación de formato en el lado del cliente.
    // Diccionario:
    //   - expresión regular: patrón de texto que verifica la estructura de un correo electrónico.
    // ───────────────────────────────────────────────────────────
    function validarFormatoCorreo() {

        // const: Palabra reservada utilizada para declarar una constante
        //        cuyo valor no puede ser reasignado.
        // correo: Constante que almacena la referencia al elemento HTML
        //         correspondiente al campo de correo electrónico.
        // document.getElementById(): Método del objeto document que
        //                             busca en el DOM un elemento cuyo
        //                             atributo "id" coincida con el valor
        //                             proporcionado.
        // 'correo_electronico': Identificador HTML del campo que contiene
        //                        el correo electrónico.
        // La instrucción obtiene del DOM el elemento correspondiente
        // al campo de correo y almacena su referencia en "correo".
        const correo = document.getElementById('correo_electronico');

        // const: Declara una constante.
        // patron: Variable que almacena una expresión regular (RegExp).
        // /.../: Sintaxis utilizada en JavaScript para definir una expresión regular.
        // ^: Indica el inicio de la cadena.
        // [^\s@]+: Exige uno o más caracteres que no sean espacios
        //          en blanco ni el carácter "@".
        // @: Exige la presencia del carácter "@".
        // [^\s@]+: Exige uno o más caracteres después del "@", evitando
        //          nuevamente espacios y otro "@".
        // \.: Exige la presencia de un punto literal ".".
        // [^\s@]+: Exige uno o más caracteres después del punto.
        // $: Indica el final de la cadena.
        // La expresión regular define el patrón básico que debe cumplir
        // el texto para ser considerado un correo electrónico válido.
        const patron = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        // if: Estructura condicional que ejecuta un bloque cuando la
        //     expresión evaluada resulta verdadera.
        // correo.value: Propiedad que contiene el valor actualmente
        //               introducido en el campo HTML.
        // trim(): Método de las cadenas de texto que elimina espacios
        //         en blanco al inicio y al final.
        // !==: Operador de comparación estricta que verifica que dos
        //      valores no sean iguales.
        // "": Cadena vacía utilizada para representar ausencia de texto.
        // &&: Operador lógico AND. Requiere que ambas condiciones sean
        //     verdaderas para que el resultado completo sea true.
        // !: Operador lógico NOT que invierte el resultado booleano.
        // patron.test(): Método de una expresión regular que comprueba
        //                si una cadena coincide con el patrón definido.
        // correo.value: Valor original del campo que será evaluado.
        // La condición comprueba dos situaciones:
        // 1. Que el campo no esté vacío.
        // 2. Que el valor ingresado no coincida con la expresión regular.
        // Si ambas condiciones son verdaderas, el correo se considera
        // inválido y se ejecuta el bloque condicional.
        if (correo.value.trim() !== "" && !patron.test(correo.value)) {

            // mostrarError(): Función definida en el mismo archivo
            //                 utilizada para mostrar visualmente un
            //                 mensaje asociado al campo que presentó
            //                 la validación incorrecta.
            // 'correo_electronico': Identificador del campo HTML donde
            //                       se produjo el error.
            // "El correo no tiene un formato válido": Texto que será
            //                                          mostrado al usuario.
            // La instrucción envía a mostrarError() el identificador
            // del campo y el mensaje que debe presentarse.
            mostrarError('correo_electronico',"El correo no tiene un formato válido");
            return false
        }

    // return: Palabra reservada de JavaScript que finaliza la
    //         ejecución de la función y devuelve un valor.
    // false: Valor booleano que indica que la validación falló.
    // La instrucción termina la función e informa al código que
    // la llamó que el correo no superó la validación.
    return true;
}


    // Propósito: Asegurar que el usuario no se equivoque al repetir datos
    // function: Palabra reservada de JavaScript utilizada para
    //           declarar una función.
    // validarCoincidencias: Nombre de la función encargada de comprobar
    //                        que los valores de confirmación coincidan
    //                        con los valores originales.
    // (): Indica que la función no recibe parámetros directamente.
    // La instrucción define la función encargada de validar la
    // coincidencia entre el correo electrónico y su confirmación,
    // y entre la contraseña y su confirmación.
    // ───────────────────────────────────────────────────────────
    // Elemento:           function validarCoincidencias()
    // Comentario técnico: Compara el correo con su confirmación y la contraseña con su confirmación.
    // Función técnica:    Evitar errores de escritura en los campos duplicados del registro (CU-01).
    // Rol arquitectónico: Validación de consistencia en el lado del cliente.
    // Diccionario:
    //   - coincidencia: igualdad exacta entre dos campos relacionados.
    // ───────────────────────────────────────────────────────────
    function validarCoincidencias() {

        // let: Palabra reservada utilizada para declarar una variable
        //      cuyo valor puede modificarse posteriormente.
        // ok: Variable booleana utilizada para almacenar el resultado
        //     general de las validaciones realizadas por la función.
        // true: Valor inicial que indica que, hasta ese momento, no
        //       se ha detectado ninguna diferencia.
        let ok = true;

        // const: Palabra reservada utilizada para declarar una constante.
        // c1: Constante que almacena el valor actual del campo principal
        //     del correo electrónico.
        // document.getElementById(): Método que localiza en el DOM el
        //                             elemento cuyo id coincide con el valor indicado.
        // 'correo_electronico': Identificador del campo principal del correo.
        // value: Propiedad que contiene el valor ingresado actualmente
        //        en el elemento HTML.
        // La instrucción obtiene el valor del campo del correo electrónico principal.
        const c1 = document.getElementById('correo_electronico').value;

        // c2: Constante que almacena el valor actual del campo utilizado
        //     para confirmar el correo electrónico.
        // La instrucción obtiene el valor introducido en el segundo
        // campo de correo
        const c2 = document.getElementById('confirmar_correo').value;

        // p1: Constante que almacena el valor actual del campo principal
        //     de contraseña.
        // La instrucción obtiene la contraseña introducida inicialmente.
        const p1 = document.getElementById('contrasena').value

        // p2: Constante que almacena el valor actual del campo utilizado
        //     para confirmar la contraseña.
        // La instrucción obtiene la contraseña introducida en el campo
        // de confirmación.
        const p2 = document.getElementById('confirmar_contrasena').value;

        // if: Estructura condicional que ejecuta un bloque cuando la
        //     expresión evaluada resulta verdadera.
        // c2 !== "": Operador de comparación estricta que verifica que
        //            el campo de confirmación no esté vacío.
        // &&: Operador lógico AND que exige que ambas condiciones sean verdaderas.
        // c1 !== c2: Compara estrictamente el correo principal con el
        //            correo de confirmación.
        // La condición verifica que exista un valor en el campo de
        // confirmación y que dicho valor sea diferente al correo principal.
        if (c2 !== "" && c1 !== c2) {

            // mostrarError(): Función definida en el mismo archivo que
            //                 muestra un mensaje de error asociado a un campo específico.
            // 'confirmar_correo': Identificador del campo donde se
            //                      detectó la diferencia.
            // Mensaje: Texto que informa al usuario que los correos
            //          electrónicos no coinciden.
            // La instrucción muestra el error directamente sobre el
            // campo de confirmación del correo.
            mostrarError('confirmar_correo', "Los correos electronicos no coinciden");

            // ok: Variable que contiene el estado general de validación.
            // false: Valor booleano que indica que se detectó un error.
            // La instrucción marca la validación general como incorrecta.
            ok = false;
        }

        // if: Segunda estructura condicional independiente.
        // p2 !== "": Verifica que el campo de confirmación de contraseña
        //            no esté vacío.
        // p1 !== p2: Compara la contraseña principal con la contraseña de confirmación.
        // La condición verifica que exista una contraseña de confirmación
        // y que ambas contraseñas sean diferentes.
        if (p2 !== "" && p1 !== p2) {

            // mostrarError(): Función que muestra el mensaje visual
            //                  asociado al campo que presenta el error.
            // 'confirmar_contrasena': Identificador del campo de
            //                         confirmación de contraseña.
            // Mensaje: Texto mostrado al usuario cuando las contraseñas no coinciden.
            mostrarError('confirmar_contrasena',"Las contraseñas no coinciden");

            // ok = false: Cambia el estado general de la validación
            //              para indicar que existe un error.
            ok = false;
        }

        // return: Palabra reservada de JavaScript utilizada para
        //         finalizar la función y devolver un valor.
        // ok: Contiene el resultado final de ambas comprobaciones.
        // true: Los valores coinciden correctamente.
        // false: Al menos una de las comparaciones detectó una diferencia.
        // La instrucción devuelve el resultado general de la validación.
        return ok;
    }
    // Propósito: Exigir un mínimo de 8 caracteres por seguridad
    // function: Palabra reservada de JavaScript utilizada para declarar una función.
    // validarSeguridadClave: Nombre de la función encargada de
    //                         verificar que la contraseña cumpla con
    //                         la longitud mínima establecida.
    // (): Indica que la función no recibe parámetros directamente.
    // La instrucción define la función que valida el requisito
    // mínimo de longitud de la contraseña.
    // ───────────────────────────────────────────────────────────
    // Elemento:           function validarSeguridadClave()
    // Comentario técnico: Comprueba que la longitud de la contraseña sea al menos 8 caracteres.
    // Función técnica:    Informar de inmediato si la contraseña es demasiado corta (CU-01).
    // Rol arquitectónico: Validación de longitud mínima en el lado del cliente.
    // Diccionario:
    //   - length: propiedad que indica cuántos caracteres tiene un texto.
    // ───────────────────────────────────────────────────────────
    function validarSeguridadClave(){

        // const: Palabra reservada utilizada para declarar una constante
        //        cuyo valor no puede ser reasignado.
        // clave: Constante que almacena la referencia al elemento HTML
        //        correspondiente al campo de contraseña.
        // document.getElementById(): Método del objeto document que
        //                             busca en el DOM un elemento cuyo
        //                             atributo "id" coincida con el valor proporcionado.
        // 'contrasena': Identificador HTML del campo de contraseña.
        // La instrucción localiza el campo de contraseña en el DOM y
        // almacena su referencia en la constante "clave".
        const clave = document.getElementById('contrasena');

        // if: Estructura condicional que ejecuta un bloque cuando la
        //     expresión evaluada resulta verdadera.
        // clave.value: Propiedad que contiene el valor introducido
        //              actualmente en el campo de contraseña.
        // trim(): Método de las cadenas de texto que elimina espacios
        //         en blanco al inicio y al final.
        // !== "": Comprueba que el resultado no sea una cadena vacía.
        // &&: Operador lógico AND que exige que ambas condiciones sean verdaderas.
        // length: Propiedad de una cadena que devuelve la cantidad
        //         de caracteres que contiene.
        // < 8: Operador de comparación que verifica si la longitud
        //      de la contraseña es inferior a 8 caracteres.
        // La condición comprueba que la contraseña no esté vacía y,
        // al mismo tiempo, que tenga menos de 8 caracteres.
        if (clave.value.trim() !== "" && clave.value.length < 8){

            // mostrarError(): Función definida en el mismo archivo
            //                 que muestra visualmente un mensaje de error
            //                 asociado al campo que presenta la validación incorrecta.
            // 'contrasena': Identificador del campo de contraseña.
            // "La clave debe tener al menos 8 caracteres": Mensaje que
            //                                               informa al usuario del requisito.
            // La instrucción muestra el mensaje de error sobre el campo de contraseña.
            mostrarError('contrasena', "La clave debe terner al menos 8 caracteres");

            // return: Palabra reservada de JavaScript que finaliza
            //         la ejecución de la función y devuelve un valor.
            // false: Valor booleano que indica que la validación falló.
            // La instrucción termina la función e informa que la
            // contraseña no cumple con la longitud mínima.
            return false;
        }
        // return: Palabra reservada de JavaScript que finaliza
        //         la ejecución de la función y devuelve un valor.
        // false: Valor booleano que indica que la validación falló.
        // La instrucción termina la función e informa que la
        // contraseña no cumple con la longitud mínima.
        return true;
    }

    // Propósito: Verificar que se acepten los términos legales (RGPD)
    // function: Palabra reservada de JavaScript utilizada para declarar una función.
    // validarTerminos: Nombre de la función encargada de verificar
    //                   que el usuario haya aceptado los términos y
    //                   condiciones antes de continuar.
    // (): Indica que la función no recibe parámetros directamente.
    // La instrucción define la función encargada de validar el
    // estado del checkbox de aceptación de términos.
    // ───────────────────────────────────────────────────────────
    // Elemento:           function validarTerminos ()
    // Comentario técnico: Comprueba si la casilla de aceptación de términos y condiciones está marcada (checked).
    // Función técnica:    Impedir el envío del registro mientras el usuario no acepte los términos (CU-01).
    // Rol arquitectónico: Validación de consentimiento en el lado del cliente.
    // Diccionario:
    //   - checked: propiedad booleana de una casilla (true si está marcada).
    // ───────────────────────────────────────────────────────────
    function validarTerminos () {

        // const: Palabra reservada utilizada para declarar una constante
        //        cuyo valor no puede ser reasignado.
        // check: Constante que almacena la referencia al elemento HTML
        //        correspondiente a la casilla de aceptación.
        // document.getElementById(): Método del objeto document que
        //                             busca en el DOM un elemento cuyo
        //                             atributo "id" coincida con el valor proporcionado.
        // 'aceptacion_terminos': Identificador HTML asignado al checkbox.
        // La instrucción localiza la casilla de aceptación en el DOM y
        // almacena su referencia en la constante "check".
        const check = document.getElementById('aceptacion_terminos');

        // if: Estructura condicional que ejecuta un bloque cuando la
        //     condición evaluada resulta verdadera.
        // checked: Propiedad booleana de los elementos HTML de tipo
        //          checkbox que indica si la casilla está seleccionada.
        //          - true → casilla marcada.
        //          - false → casilla desmarcada.
        // !: Operador lógico NOT que invierte el valor booleano.
        // La condición verifica si el usuario no ha seleccionado la
        // casilla de aceptación de términos.
        if (!check.checked) {

            // mostrarError(): Función definida en el mismo archivo
            //                 utilizada para mostrar visualmente un
            //                 mensaje de error asociado a un elemento HTML
            //                 donde se detectó el problema.
            // 'aceptacion_terminos': Identificador del elemento HTML
            //                        se mostrará al usuario.
            // "Debe aceptar los términos para continuar": Mensaje que
            //                                              se mostrará al usuario.
            // La instrucción muestra el mensaje de validación asociado
            // al checkbox cuando este no está seleccionado.
            mostrarError('aceptacion_terminos', "Debe aceptar los términos para continuar");

            // return: Palabra reservada utilizada para
            //         finalizar la ejecución de la función y devolver un valor.
            // false: Valor booleano que indica que la validación falló.
            // La instrucción termina la función y comunica al código
            // que la aceptación de términos no fue realizada.
            return false;
        }
        // return: Finaliza la ejecución de la función y devuelve
        //         un valor booleano.
        // true: Indica que la condición de aceptación fue cumplida.
        // La instrucción se ejecuta cuando el checkbox está marcado.
        return true;
    }

    // == SECCIÓN 3: AYUDANTES VISUALES (FRONTEND) ================

    // Función que "dibuja" el error en la pantalla
    // function: Palabra reservada de JavaScript utilizada para
    //           declarar una función.
    // mostrarError: Nombre de la función encargada de mostrar
    //               visualmente un mensaje de error asociado a un elemento del formulario.
    // id: Parámetro que recibe el identificador HTML del elemento
    //     que presenta el error.
    // mensaje: Parámetro que recibe el texto del mensaje de validación.
    // La instrucción define una función reutilizable que recibe el
    // identificador del campo y el mensaje correspondiente para
    // presentar visualmente el error.
    // ───────────────────────────────────────────────────────────
    // Elemento:           function mostrarError(id,mensaje)
    // Comentario técnico: Muestra el texto del error en el elemento "error-" + id y aplica la clase "input-error" al campo.
    // Función técnica:    Dar retroalimentación visual inmediata junto al campo con error (CU-01).
    // Rol arquitectónico: Función auxiliar de presentación de errores en la Vista.
    // Diccionario:
    //   - input-error: clase CSS que pinta el borde rojo en un campo inválido.
    // ───────────────────────────────────────────────────────────
    function mostrarError(id,mensaje){

        // const: Palabra reservada utilizada para declarar una constante.
        // span: Constante que almacenará la referencia al elemento HTML
        //       destinado a mostrar el mensaje de error.
        // document.getElementById(): Método que busca en el DOM un
        //                             elemento cuyo atributo "id" coincida
        //                             con el valor proporcionado.
        // 'error-' + id: Operador + utilizado para concatenar cadenas.
        //                Genera dinámicamente el identificador del
        //                elemento donde se mostrará el error.
        // Por ejemplo, si id = "correo_electronico", el resultado será:
        // "error-correo_electronico".
        // La instrucción localiza el elemento HTML correspondiente al
        // mensaje de error y almacena su referencia en "span".
        const span = document.getElementById('error-' + id);

        // const: Declara una constante.
        // input: Constante que almacena la referencia al elemento HTML
        //        que originó el error.
        // document.getElementById(id): Busca en el DOM el elemento cuyo
        //                               atributo "id" coincida con el parámetro.
        // La instrucción obtiene el campo que se está validando y
        // almacena su referencia en "input".
        const input = document.getElementById(id);

        // if: Estructura condicional.
        // span: Referencia al elemento destinado a mostrar el error.
        // En una condición, un objeto existente se evalúa como verdadero
        // (truthy), mientras que null se evalúa como falso.
        // La instrucción verifica si el elemento de mensaje de error
        // fue encontrado correctamente en el DOM.
        if (span) {

            // textContent: Propiedad que permite establecer o recuperar
            //              el contenido de texto de un elemento HTML.
            // mensaje: Parámetro que contiene el texto del error.
            // La instrucción reemplaza el contenido del elemento span
            // por el mensaje recibido por la función.
            span.textContent = mensaje;

            // style: Propiedad que permite acceder directamente a los
            //        estilos CSS en línea de un elemento HTML.
            // display: Propiedad CSS que controla si el elemento se
            //          muestra u oculta.
            // 'block': Valor CSS que hace que el elemento se comporte
            //          como un bloque y sea visible.
            // La instrucción hace visible el elemento que contiene el mensaje de error.
            span.style.display='block';
        }
        // if: Estructura condicional que comprueba si el elemento
        //     asociado al campo fue encontrado correctamente.
        // input: Referencia al elemento HTML que presentó el error.
        // Si el elemento existe, la condición se evalúa como verdadera.
        if (input) {

            // classList: Propiedad que proporciona acceso a la lista
            //            de clases CSS asociadas a un elemento.
            // add(): Método que agrega una clase CSS al elemento.
            // 'input-error': Nombre de la clase CSS que se añade al
            //                campo para aplicar el estilo visual
            //                correspondiente al estado de error.
            // La instrucción añade la clase "input-error" al elemento
            // para identificarlo visualmente como un campo con error.
            input.classList.add('input-error'); //pone el borde en rojo
        }
    }

    // Función que limpia la pantalla para una nueva validación
    // function: Palabra reservada de JavaScript utilizada para declarar una función.
    // limpiarErrores: Nombre de la función encargada de eliminar
    //                  los mensajes y estilos visuales generados por
    //                  las validaciones anteriores.
    // (): Indica que la función no recibe parámetros directamente.
    // La instrucción define una función reutilizable para restablecer
    // el estado visual del formulario antes de iniciar una nueva validación.
    // ───────────────────────────────────────────────────────────
    // Elemento:           function limpiarErrores()
    // Comentario técnico: Vacía y oculta todos los mensajes ".error-campo" y retira "input-error" de los campos del formulario.
    // Función técnica:    Reiniciar el estado visual antes de ejecutar una nueva validación (CU-01).
    // Rol arquitectónico: Función auxiliar de limpieza visual en la Vista.
    // Diccionario:
    //   - querySelectorAll(): selecciona todos los elementos que cumplen un selector CSS.
    // ───────────────────────────────────────────────────────────
    function limpiarErrores() {

        // Buscamos todos los mensajes de error y los ocultamos
        // document: Objeto global del navegador que representa el
        //           documento HTML actual.
        // querySelectorAll(): Método que permite localizar todos los
        //                      elementos del DOM que coincidan con un selector CSS.
        // '.error-campo': Selector CSS que identifica todos los elementos
        //                  utilizados para mostrar mensajes de error.
        // La instrucción obtiene una colección con todos los elementos
        // que poseen la clase "error-campo".
        // forEach(): Método utilizado para recorrer cada elemento
        //            de la colección obtenida por querySelectorAll().
        // s: Parámetro de la función flecha que representa el
        //    elemento actual durante cada iteración.
        // =>: Sintaxis utilizada para definir una función flecha.
        // La instrucción ejecuta el bloque siguiente una vez por
        // cada mensaje de error encontrado.
        document.querySelectorAll('.error-campo').forEach(s => {

        // textContent: Propiedad utilizada para consultar o
        //              modificar el contenido de texto de un elemento HTML.
        // "": Cadena vacía.
        // La instrucción elimina el texto contenido actualmente
        // en el elemento que mostraba el mensaje de error.
        s.textContent = "";

        // style: Propiedad que permite acceder a los estilos
        //        CSS aplicados directamente al elemento.
        // display: Propiedad CSS que controla la visualización
        //          del elemento.
        // 'none': Valor CSS que oculta completamente el elemento.
        // La instrucción oculta el elemento utilizado para
        // mostrar el mensaje de error.
        s.style.display = 'none';

        });

    // Quitamos los bordes rojos de todos los inputs
    // document.querySelectorAll(): Busca nuevamente elementos en
    //                               el DOM utilizando un selector CSS.
    // '.input-campo': Selector que identifica los campos normales del formulario.
    // 'input[type="checkbox"]': Selector que identifica elementos
    //                            input cuyo atributo type es checkbox.
    // ,: Permite combinar ambos selectores en una única búsqueda.
    // La instrucción obtiene todos los campos de entrada normales
    // y todas las casillas de verificación del formulario.
    // forEach(): Método utilizado para recorrer cada elemento obtenido
    //            por la colección durante la iteración.
    // i: Parámetro de la función flecha que representa el elemento actual de la
    //    colección durante cada iteración.
    // La instrucción ejecuta el bloque siguiente una vez por
    // cada campo encontrado.
    document.querySelectorAll('.input-campo, input[type="checkbox"]').forEach(i => {

        // classList: Propiedad que proporciona acceso a la lista
        //            de clases CSS asociadas al elemento.
        // remove(): Método que elimina una clase CSS del elemento.
        // 'input-error': Clase utilizada para identificar
        //                visualmente un campo que presenta un error.
        // La instrucción elimina la clase "input-error" y devuelve
        // el campo a su estado visual normal.
        i.classList.remove('input-error');
    })
    }
})




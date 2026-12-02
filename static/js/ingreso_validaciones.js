// =============================================
// ARCHIVO:   ingreso_validaciones.js
// FUNCIÓN:   Validaciones del lado del cliente para el
//            formulario de inicio de sesión — CU-02
// =============================================

// document: Objeto global del navegador que representa el
//           documento HTML actual y proporciona métodos para
//           acceder y manipular sus elementos.
//
// addEventListener(): Método utilizado para registrar un
//                      controlador de eventos sobre el objeto
//                      document.
//                      Recibe:
//                      1. El nombre del evento que se desea escuchar.
//                      2. La función que se ejecutará cuando ocurra.
//
// 'DOMContentLoaded': Evento del documento que se dispara cuando
//                      el navegador termina de interpretar el HTML
//                      y construye el DOM (Document Object Model).
//                      Permite ejecutar código JavaScript cuando los
//                      elementos HTML ya están disponibles.
//
// function(): Función anónima utilizada como callback del evento.
//             Se ejecutará automáticamente cuando ocurra
//             'DOMContentLoaded'.
//
// La instrucción registra un controlador de eventos que espera a
// que el DOM del documento esté completamente construido antes
// de ejecutar las instrucciones contenidas dentro de la función.
// ───────────────────────────────────────────────────────────
// Elemento:           document.addEventListener('DOMContentLoaded', function() { ... })
// Comentario técnico: Espera la carga del formulario de inicio de sesión y conecta el evento submit con las validaciones del navegador.
// Función técnica:    Validar correo y contraseña en el cliente antes de enviar la petición a /ingreso (CU-02).
// Rol arquitectónico: Punto de entrada de la validación de comodidad en la Vista de ingreso.
// Diccionario:
//   - DOMContentLoaded: evento que avisa cuando el HTML está listo para ser leído por JavaScript.
// ───────────────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', function() {

    // const: Palabra reservada de JavaScript utilizada para declarar
    //        una constante cuyo valor no puede ser reasignado.
    //
    // formulario: Nombre de la constante que almacenará la referencia
    //             al elemento HTML correspondiente al formulario
    //             de inicio de sesión.
    //
    // document.getElementById(): Método que busca dentro del DOM
    //                             un elemento cuyo atributo "id"
    //                             coincida con el valor proporcionado.
    //
    // 'formulario-ingreso': Identificador HTML del formulario definido
    //                        en "ingreso.html".
    //
    // La instrucción localiza el formulario mediante su atributo
    // "id" y almacena la referencia al elemento en la constante
    // "formulario" para utilizarlo posteriormente en JavaScript.
    const formulario = document.getElementById('formulario-ingreso');

    // formulario: Referencia al elemento HTML del formulario obtenida
    //             previamente mediante document.getElementById().
    //
    // addEventListener(): Método de JavaScript utilizado para registrar
    //                      una función que será ejecutada cuando ocurra
    //                      un evento específico sobre el formulario.
    //
    // 'submit': Evento que se produce cuando el formulario intenta
    //           enviarse, por ejemplo, al pulsar el botón "Ingresar".
    //
    // function(evento): Función callback que será ejecutada cuando se
    //                    produzca el evento "submit".
    // evento: Parámetro que recibe el objeto Event generado por el
    //         navegador para representar el evento ocurrido.
    //
    // La instrucción intercepta el evento de envío del formulario para
    // ejecutar previamente las validaciones definidas en JavaScript.
    formulario.addEventListener('submit', function(evento) {

        // Bloqueamos el envío automático para validar primero
        // evento: Objeto Event recibido por la función callback.
        //
        // preventDefault(): Método del objeto Event que cancela el
        //                    comportamiento predeterminado del evento.
        //
        // En un formulario, el comportamiento predeterminado del evento
        // "submit" es enviar los datos al servidor.
        //
        // La instrucción evita temporalmente ese envío para permitir
        // ejecutar primero las validaciones del formulario.
        evento.preventDefault();

        // Borramos rastro de errores anteriores
        // limpiarErrores(): Función definida dentro del mismo archivo JavaScript.
        //
        // Su función es eliminar los mensajes de error anteriores y
        // retirar las clases CSS asociadas a campos inválidos.
        //
        // La instrucción restablece el estado visual del formulario
        // antes de iniciar una nueva validación.
        limpiarErrores();

        // Semáforo de validación
        // let: Palabra reservada de JavaScript utilizada para declarar
        //      una variable cuyo valor puede modificarse posteriormente.
        //
        // esValido: Variable utilizada como indicador general del estado
        //           de validación del formulario.
        //
        // true: Valor booleano que representa inicialmente un estado válido.
        //
        // La instrucción inicia el proceso suponiendo que el formulario
        // es válido. Si alguna validación falla, el valor cambiará a false.
        let esValido = true;

        // Este incremento solo tiene 2 validaciones en JavaScript
        // (las demás son exclusivamente Python — ver Guía de  Desarrollo de la Capa Modelo)
        // validarObligatorios(): Función que verifica que los campos
        //                        correo_electronico y contrasena no estén vacíos.
        //
        // !: Operador lógico NOT que invierte el valor booleano retornado.
        //
        // Si validarObligatorios() retorna false, entonces:
        // !false → true
        //
        // esValido = false:
        // Modifica el indicador general para señalar que el formulario contiene un error.
        //
        // La instrucción ejecuta la primera validación del formulario.
        if (!validarObligatorios()) esValido = false;

        // validarFormatoCorreo(): Función que verifica que el contenido
        //  del campo correo_electronico cumpla con el patrón básico definido mediante
        // una expresión regular.
        //
        // Si la función retorna false, esValido también se establece en false.
        //
        // La instrucción ejecuta la segunda validación del formulario.
        if (!validarFormatoCorreo()) esValido = false;

        // Si todo está en verde, se envía al servidor
        // esValido: Variable que contiene el resultado acumulado de las
        // validaciones anteriores.
        //
        // if: Estructura condicional que ejecuta el bloque únicamente
        //     cuando la condición evaluada es verdadera.
        //
        // Si esValido es true, significa que las dos validaciones
        // anteriores fueron superadas correctamente.
        if (esValido) {

            // formulario.submit(): Método del elemento HTMLFormElement
            //                      utilizado para enviar manualmente el formulario.
            //
            // A diferencia del envío automático interceptado mediante
            // el evento "submit", esta llamada realiza el envío después
            // de que las validaciones JavaScript hayan sido superadas.
            //
            // La instrucción envía los datos del formulario hacia la
            // URL definida en su atributo "action".
            formulario.submit();
        }

    // Cierre de la función callback asociada al evento "submit".
    });

    // Verifica que Correo electrónico y Contraseña no estén vacíos
    // function: Palabra reservada de JavaScript utilizada para declarar una función.
    // validarObligatorios: Nombre de la función encargada de verificar
    //  que los campos obligatorios del formulario contengan información.
    // (): Indica que la función no recibe parámetros directamente.
    // La instrucción define la función encargada de validar que los
    // campos de correo electrónico y contraseña no estén vacíos.
    // ───────────────────────────────────────────────────────────
    // Elemento:           function validarObligatorios()
    // Comentario técnico: Verifica que el correo y la contraseña no estén vacíos en el formulario de ingreso.
    // Función técnica:    Mostrar aviso de campo obligatorio antes de enviar los datos al servidor (CU-02).
    // Rol arquitectónico: Validación de obligatoriedad en el lado del cliente.
    // Diccionario:
    //   - trim(): elimina espacios sobrantes al inicio y al final de un texto.
    // ───────────────────────────────────────────────────────────
    function validarObligatorios() {

        // let: Palabra reservada de JavaScript utilizada para declarar
        //      una variable cuyo valor puede modificarse posteriormente.
        // ok: Variable booleana utilizada para almacenar el resultado
        //     general de la validación.
        // true: Valor inicial que indica que, hasta ese momento, no se
        //       ha detectado ningún error.
        // La variable se inicializa en true y cambiará a false si alguno
        // de los campos obligatorios se encuentra vacío.
        let ok = true;

        // const: Palabra reservada utilizada para declarar una constante
        //        cuyo valor no puede ser reasignado.
        // campos: Constante que almacena un arreglo (Array) con los
        //         identificadores HTML de los campos que serán validados.
        // []: Sintaxis utilizada para crear un arreglo en JavaScript.
        // 'correo_electronico': Identificador del campo de correo.
        // 'contrasena': Identificador del campo de contraseña.
        // La instrucción define la colección de campos que la función debe comprobar.
        const campos = ['correo_electronico', 'contrasena'];


        // forEach(): Método de los arreglos utilizado para recorrer
        //            cada elemento de la colección.
        // id: Parámetro de la función flecha que recibe el identificador
        //     del elemento actual del arreglo.
        // =>: Operador utilizado para definir una función flecha (Arrow Function).
        // La instrucción recorre cada identificador almacenado en
        // "campos" y ejecuta el bloque para cada uno.
        campos.forEach(id => {

            // const: Declara una constante cuyo valor no puede reasignarse.
            // input: Variable que almacena la referencia al elemento HTML
            //        correspondiente al identificador actual.
            // document.getElementById(): Método que busca en el DOM el
            //  elemento cuyo atributo "id" coincida con el valor recibido.
            // id: Identificador actual tomado del arreglo "campos".
            // La instrucción localiza el campo correspondiente y almacena
            // su referencia en la constante "input".
            const input = document.getElementById(id);

            // if: Estructura condicional que ejecuta un bloque cuando
            //     la condición evaluada es verdadera.
            // input.value: Propiedad que contiene el contenido actual
            //              introducido en el campo.
            // trim(): Método de las cadenas que elimina espacios en
            //         blanco al inicio y al final del texto.
            // ===: Operador de comparación estricta que compara valor
            //      y tipo de dato.
            // "": Cadena vacía utilizada para representar ausencia de contenido.
            // La condición comprueba si el campo está vacío después
            // de eliminar los espacios en blanco externos.
            if (input.value.trim() === "") {

                // mostrarError(): Función definida en el mismo archivo
                // que muestra un mensaje de error asociado al campo indicado.
                // id: Identificador del campo que presenta el error.
                // "Este campo es obligatorio": Mensaje que será mostrado al usuario.
                // La instrucción genera el mensaje de error correspondiente
                // al campo que se encuentra vacío.
                mostrarError(id, "Este campo es obligatorio");

                // ok: Variable que almacena el estado general de la validación.
                // false: Valor booleano que indica que la validación no fue superada.
                // La instrucción cambia el estado general a false porque
                // se encontró un campo obligatorio sin contenido.
                ok = false;
            }
        });

        // return: Palabra reservada de JavaScript utilizada para
        //         finalizar la ejecución de la función y devolver
        //         un valor al código que realizó la llamada.
        // ok: Contiene el resultado final de la validación.
        //     true → todos los campos tienen contenido.
        //     false → al menos uno de los campos está vacío.
        // La instrucción devuelve el resultado de la validación.
        return ok;
    }

    // Valida que el correo tenga formato usuario@dominio.com
    // function: Palabra reservada de JavaScript utilizada para declarar una función.
    // validarFormatoCorreo: Nombre de la función encargada de
    //                       comprobar que el contenido del campo
    //                       de correo tenga una estructura válida.
    // (): Indica que la función no recibe parámetros directamente.
    // La instrucción define la función encargada de validar el
    // formato del correo electrónico.
    // ───────────────────────────────────────────────────────────
    // Elemento:           function validarFormatoCorreo()
    // Comentario técnico: Comprueba que el correo digitado tenga formato válido de correo electrónico.
    // Función técnica:    Prevenir envíos con correos mal formados en el inicio de sesión (CU-02).
    // Rol arquitectónico: Validación de formato en el lado del cliente.
    // Diccionario:
    //   - formato de correo: estructura estándar usuario@dominio.extension.
    // ───────────────────────────────────────────────────────────
    function validarFormatoCorreo() {

        // const: Palabra reservada utilizada para declarar una
        //        constante cuyo valor no puede ser reasignado.
        // correo: Constante que almacena la referencia al elemento
        //         HTML correspondiente al campo de correo.
        // document.getElementById(): Método que busca en el DOM un
        //                             elemento cuyo atributo "id"
        //                             coincida con el valor indicado.
        // 'correo_electronico': Identificador del campo de correo
        //                       definido en el formulario HTML.
        // La instrucción localiza el campo de correo en el DOM y
        // almacena su referencia en la constante "correo".
        const correo = document.getElementById('correo_electronico');

        // const: Declara una constante.
        // patron: Variable que almacena una expresión regular
        //         utilizada como patrón de validación.
        //
        // ^: Indica el inicio de la cadena.
        // [^\s@]+: Exige uno o más caracteres que no sean espacios
        //          en blanco ni el carácter '@'.
        // @: Exige la presencia del carácter '@'.
        // [^\s@]+: Exige uno o más caracteres después del '@' que
        //          tampoco sean espacios ni otro '@'.
        // \.: Representa un punto literal '.' dentro de la expresión regular.
        // [^\s@]+: Exige uno o más caracteres después del punto.
        // $: Indica el final de la cadena.
        //
        // La expresión regular establece la estructura básica que
        // debe cumplir el correo electrónico.
        const patron = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        // if: Estructura condicional que ejecuta el bloque cuando
        //     la expresión evaluada resulta verdadera.
        //
        // correo.value: Propiedad que contiene el valor ingresado
        //               actualmente en el campo.
        //
        // trim(): Método de las cadenas de texto que elimina espacios
        //         en blanco al inicio y al final.
        //
        // !== "": Comprueba que el campo no esté vacío.
        //
        // &&: Operador lógico AND. Ambas condiciones deben ser
        //     verdaderas para que el resultado sea true.
        //
        // !: Operador lógico NOT que invierte el resultado booleano.
        //
        // patron.test(correo.value): Método test() de una expresión
        //                            regular que comprueba si el valor
        //                            del campo coincide con el patrón.
        //
        // La condición verifica dos situaciones:
        // 1. Que el correo no esté vacío.
        // 2. Que el correo no cumpla con el patrón definido.
        //
        // Si ambas condiciones se cumplen, el correo se considera
        // inválido y se ejecuta el bloque condicional.
        if (correo.value.trim() !== "" && !patron.test(correo.value)) {

            // mostrarError(): Función definida en el mismo archivo
            //                 utilizada para mostrar visualmente un
            //                 mensaje de error asociado al campo.
            //
            // 'correo_electronico': Identificador del campo que presenta
            //                       el error.
            //
            // Mensaje: Texto que se mostrará al usuario cuando el
            //          correo no cumpla el patrón definido.
            //
            // La instrucción genera el mensaje de error asociado al
            // campo de correo electrónico.
            mostrarError('correo_electronico',
                "Correo electrónico inválido. Verifique e intente nuevamente");

            // return: Palabra reservada de JavaScript que finaliza
            //         la ejecución de la función y devuelve un valor.
            //
            // false: Valor booleano que indica que la validación
            //        no fue superada.
            //
            // La instrucción finaliza la función e informa al código
            // que realizó la llamada que el correo no cumple con
            // el formato esperado.
            return false;
        }

        // return: Finaliza la ejecución de la función y devuelve
        //         un valor booleano.
        //
        // true: Indica que esta validación fue superada.
        //
        // La instrucción se ejecuta cuando:
        // - El campo está vacío, dejando esa comprobación a
        //   validarObligatorios().
        // - El correo cumple con el patrón definido.
        return true;
    }

    // Dibuja el mensaje de error junto al campo correspondiente
    // function: Palabra reservada de JavaScript utilizada para
    //           declarar una función.
    // mostrarError: Nombre de la función encargada de mostrar
    //               visualmente un mensaje de error asociado a un
    //               elemento del formulario.
    // id: Parámetro que recibe el identificador HTML del elemento
    //     que presenta el error.
    // mensaje: Parámetro que recibe el texto que se mostrará al usuario.
    // La instrucción define una función reutilizable que recibe el
    // identificador del campo y el mensaje correspondiente para
    // mostrar el error en la interfaz.
    // ───────────────────────────────────────────────────────────
    // Elemento:           function mostrarError(id, mensaje)
    // Comentario técnico: Inserta el mensaje de error en "error-" + id y resalta el campo con la clase "input-error".
    // Función técnica:    Indicar visualmente al usuario qué campo debe corregir en el ingreso (CU-02).
    // Rol arquitectónico: Función auxiliar de retroalimentación visual en la Vista.
    // Diccionario:
    //   - textContent: escribe texto plano en un elemento HTML de forma segura.
    // ───────────────────────────────────────────────────────────
    function mostrarError(id, mensaje) {

        // const: Palabra reservada utilizada para declarar una constante.
        // span: Constante que almacenará la referencia al elemento HTML
        //       destinado a mostrar el mensaje de error.
        // document.getElementById(): Método del objeto document que
        //                             busca un elemento del DOM cuyo
        //                             atributo "id" coincida con el valor indicado.
        // 'error-' + id: Operador + utilizado para concatenar cadenas.
        //                Construye dinámicamente el identificador del
        //                elemento donde se mostrará el mensaje.
        //
        // Por ejemplo:
        // id = "correo_electronico"
        // resultado = "error-correo_electronico"
        //
        // La instrucción localiza el elemento destinado a mostrar
        // el mensaje de error y guarda su referencia en "span".
        const span = document.getElementById('error-' + id);

        // const: Declara una constante.
        // input: Constante que almacenará la referencia al elemento
        //        HTML que originó el error.
        // document.getElementById(id): Busca directamente en el DOM
        //                               el elemento cuyo atributo "id"
        //                               coincide con el parámetro recibido.
        //
        // La instrucción obtiene el campo que presentó el error y
        // almacena su referencia en "input".
        const input = document.getElementById(id);

        // if: Estructura condicional utilizada para comprobar si
        //     el elemento encontrado existe.
        // span: Referencia al elemento destinado a mostrar el error.
        // Si span contiene una referencia válida, la condición se
        // evalúa como verdadera.
        //
        // La instrucción evita intentar modificar un elemento que
        // no haya sido encontrado en el DOM.
        if (span) {

            // textContent: Propiedad que permite obtener o modificar
            //              el contenido de texto de un elemento HTML.
            // mensaje: Parámetro que contiene el texto del error.
            //
            // La instrucción reemplaza el contenido textual del
            // elemento por el mensaje recibido.
            span.textContent = mensaje;

            // style: Propiedad que permite acceder a los estilos
            //        CSS aplicados directamente al elemento.
            // display: Propiedad CSS que controla cómo se muestra el elemento.
            // 'block': Valor CSS que hace visible el elemento como
            //          un elemento de bloque.
            //
            // La instrucción hace visible el contenedor del mensaje.
            span.style.display = 'block';
        }

        // if: Estructura condicional que verifica si el elemento
        //     que originó el error fue encontrado correctamente.
        // input: Referencia al elemento HTML validado.
        //
        // La instrucción evita intentar modificar un elemento que
        // no exista en el DOM.
        if (input) {

            // classList: Propiedad del elemento HTML que proporciona
            //            acceso a la lista de clases CSS asociadas.
            // add(): Método que agrega una clase CSS al elemento.
            // 'input-error': Clase CSS utilizada para identificar
            //                visualmente un campo que presenta un error.
            //
            // La instrucción agrega la clase "input-error" al campo
            // para aplicar el estilo visual correspondiente.
            input.classList.add('input-error');
        }
    }

    // Limpia todos los mensajes de error antes de una nueva validación
    // function: Palabra reservada de JavaScript utilizada para
    //           declarar una función.
    // limpiarErrores: Nombre de la función encargada de eliminar
    //                 los mensajes y estilos visuales generados
    //                 durante una validación anterior.
    // (): Indica que la función no recibe parámetros directamente.
    // La instrucción define la función que restablece el estado
    // visual del formulario antes de realizar una nueva validación.
    // ───────────────────────────────────────────────────────────
    // Elemento:           function limpiarErrores()
    // Comentario técnico: Limpia los avisos de error previos y retira la clase "input-error" de los campos de ingreso.
    // Función técnica:    Preparar el formulario antes de una nueva comprobación (CU-02).
    // Rol arquitectónico: Función auxiliar de limpieza visual en la Vista.
    // Diccionario:
    //   - classList.remove(): quita una clase CSS de un elemento HTML.
    // ───────────────────────────────────────────────────────────
    function limpiarErrores() {

        // document: Objeto global del navegador que representa el
        //           documento HTML actual.
        // querySelectorAll(): Método que permite localizar todos los
        //                      elementos del DOM que coincidan con un
        //                      selector CSS determinado.
        // '.error-campo': Selector CSS que identifica los elementos
        //                 utilizados para mostrar mensajes de error.
        // La instrucción obtiene una colección con todos los elementos
        // que pertenecen a la clase "error-campo".
        // forEach(): Método utilizado para recorrer cada elemento
        //            de la colección obtenida mediante querySelectorAll().
        // s: Parámetro de la función flecha que representa el elemento
        //    actual durante cada iteración.
        // =>: Sintaxis utilizada para declarar una función flecha.
        // La instrucción ejecuta el bloque para cada mensaje de error
        // encontrado en el documento.
        document.querySelectorAll('.error-campo').forEach(s => {

            // textContent: Propiedad que permite obtener o modificar
            //              el contenido de texto de un elemento HTML.
            // "": Cadena vacía que representa ausencia de contenido.
            // La instrucción elimina el mensaje de error almacenado
            // actualmente en el elemento.
            s.textContent = "";

            // style: Propiedad que permite acceder a los estilos
            //        aplicados directamente al elemento.
            // display: Propiedad CSS que controla la forma en que
            //          el elemento se muestra.
            // 'none': Valor CSS que oculta completamente el elemento.
            // La instrucción oculta el elemento que contiene el
            // mensaje de error.
            s.style.display = 'none';
        });

        // document.querySelectorAll(): Busca todos los elementos del DOM
        //                               que coincidan con el selector CSS.
        // '.input-campo': Selector que identifica los campos de entrada
        //                 del formulario.
        // La instrucción obtiene todos los elementos que tienen la clase
        // "input-campo" para retirarles posteriormente el estado visual
        // de error.
        // forEach(): Recorre cada uno de los elementos encontrados.
        // i: Parámetro que representa el elemento actual de la
        //    colección durante cada iteración.
        // La instrucción ejecuta el bloque para cada campo del formulario.
        document.querySelectorAll('.input-campo').forEach(i => {

            // classList: Propiedad que proporciona acceso a la lista
            //            de clases CSS asociadas al elemento.
            // remove(): Método utilizado para eliminar una clase CSS.
            // 'input-error': Clase agregada previamente por mostrarError()
            //                para identificar visualmente un campo
            //                que presenta un error.
            // La instrucción elimina la clase "input-error" y devuelve
            // el campo a su estado visual normal.
            i.classList.remove('input-error');
        });

    // }: Llave de cierre correspondiente a la función limpiarErrores().
    //    Indica el final del bloque de instrucciones de la función.
    }

// }): Llave de cierre correspondiente a la función anónima utilizada
//    como callback del evento DOMContentLoaded.
//    Indica el final del bloque de código que se ejecuta cuando el
//    DOM ha sido completamente cargado.
});

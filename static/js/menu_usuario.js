// =============================================
// ARCHIVO:  menu_usuario.js
// FUNCIÓN:  Abrir y cerrar el menú desplegable del
//           ícono de usuario autenticado — CU-02
// =============================================

// document: Objeto global del navegador que representa el documento
//           HTML actual y proporciona acceso a su estructura DOM.
//
// addEventListener(): Método utilizado para registrar un controlador
//                      de eventos que será ejecutado cuando ocurra
//                      un evento determinado.
//
// 'DOMContentLoaded': Evento que se dispara cuando el navegador ha
//                      terminado de procesar el código HTML y el DOM
//                      ya se encuentra completamente construido.
//                      No espera necesariamente la carga de imágenes
//                      u otros recursos externos.
//
// function (): Función anónima que actúa como callback del evento.
//              El código contenido dentro de esta función se ejecutará
//              cuando ocurra el evento 'DOMContentLoaded'.
//
// La instrucción registra un controlador para ejecutar el código
// del archivo únicamente cuando los elementos HTML necesarios ya
// estén disponibles en el DOM.
// ───────────────────────────────────────────────────────────
// Elemento:           document.addEventListener('DOMContentLoaded', function () { ... })
// Comentario técnico: Busca el botón circular del usuario y su menú desplegable en base.html, y enlaza el evento de clic para abrirlo o cerrarlo.
// Función técnica:    Mostrar y ocultar el menú desplegable del usuario autenticado (saludo, Gestionar catálogo para Administrador y Cerrar sesión).
// Rol arquitectónico: Comportamiento interactivo global de la sesión en el encabezado de la Vista.
// Diccionario:
//   - DOMContentLoaded: evento que asegura que el encabezado HTML ya existe antes de buscar sus elementos.
// ───────────────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', function () {

    // const: Palabra reservada de JavaScript utilizada para declarar
    //        una constante cuyo valor no puede ser reasignado.
    //
    // boton: Nombre de la constante que almacenará la referencia al
    //        elemento HTML correspondiente al botón que controla el
    //        menú desplegable del usuario.
    //
    // document: Objeto global del navegador que representa el documento
    //           HTML actual y permite acceder a los elementos del DOM.
    //
    // getElementById(): Método del objeto document que busca y devuelve
    //                    el elemento cuyo atributo "id" coincide
    //                    exactamente con el valor proporcionado.
    //
    // 'boton-menu-usuario': Identificador HTML utilizado para localizar
    //                        el botón del menú del usuario.
    //
    // La instrucción busca en el DOM el elemento cuyo id es
    // "boton-menu-usuario" y almacena su referencia en la constante
    // "boton" para poder utilizarla posteriormente en JavaScript.
    const boton = document.getElementById('boton-menu-usuario');

    // const: Palabra reservada de JavaScript utilizada para declarar
    //        una constante cuyo valor no puede ser reasignado.
    //
    // menu: Nombre de la constante que almacenará la referencia al
    //       elemento HTML que contiene el menú desplegable del usuario.
    //
    // document: Objeto global del navegador que representa el documento
    //           HTML actual y permite acceder a los elementos del DOM.
    //
    // getElementById(): Método del objeto document que busca y devuelve
    //                    el elemento cuyo atributo "id" coincide
    //                    exactamente con el valor proporcionado.
    //
    // 'menu-desplegable-usuario': Identificador HTML utilizado para
    //                              localizar el contenedor que contiene
    //                              las opciones del menú del usuario.
    //
    // La instrucción busca en el DOM el elemento cuyo id es
    // "menu-desplegable-usuario" y almacena su referencia en la
    // constante "menu" para poder manipularlo posteriormente mediante JavaScript.
    const menu = document.getElementById('menu-desplegable-usuario');

    // Si no hay sesión activa, estos elementos no existen en el HTML
    // (ver el {% else %} del Momento 4) — sin esta verificación,
    // el script fallaría en cualquier página sin sesión.
    //
    // if: Estructura condicional de JavaScript utilizada para
    //     ejecutar una instrucción únicamente cuando la condición
    //     evaluada resulta verdadera.
    //
    // !: Operador lógico NOT que invierte el valor booleano de una expresión.
    // !boton: Se evalúa como true cuando la variable "boton" no
    //         contiene una referencia válida a un elemento del DOM.
    //
    // ||: Operador lógico OR que devuelve true cuando al menos una
    //     de las dos condiciones evaluadas es verdadera.
    //
    // !menu: Se evalúa como true cuando la variable "menu" no
    //        contiene una referencia válida a un elemento del DOM.
    //
    // return: Palabra reservada de JavaScript utilizada para finalizar
    //         inmediatamente la ejecución de la función actual.
    // En este caso, "return" no devuelve un valor; simplemente
    // interrumpe la ejecución de la función.
    //
    // La instrucción comprueba si no existe el botón, no existe el
    // menú, o no existen ambos elementos. Si cualquiera de las dos
    // referencias no está disponible, la función termina inmediatamente
    // sin ejecutar el código posterior.
    if (!boton || !menu) return;

    // Al hacer clic en el ícono, alterna la clase 'abierto'
    // boton: Referencia al elemento HTML que representa el botón
    //        utilizado para abrir o cerrar el menú del usuario.
    //
    // addEventListener(): Método de JavaScript utilizado para registrar
    //                      una función que será ejecutada cuando ocurra
    //                      un evento sobre el elemento.
    //
    // 'click': Nombre del evento que se produce cuando el usuario
    //          hace clic sobre el botón.
    //
    // function(evento): Función callback que será ejecutada cuando
    //                    ocurra el evento "click".
    // evento: Parámetro que recibe el objeto Event generado por el
    //         navegador y que contiene la información del evento.
    //
    // La instrucción registra un controlador de eventos para ejecutar
    // una serie de acciones cada vez que el usuario hace clic sobre
    // el botón del menú.
    boton.addEventListener('click', function (evento) {

        // evento: Objeto Event correspondiente al clic realizado sobre el botón.
        //
        // stopPropagation(): Método del objeto Event que detiene la
        //                     propagación del evento hacia otros elementos
        //                     que se encuentren en niveles superiores del DOM.
        //
        // La instrucción evita que el evento "click" continúe propagándose
        // al documento y active otros controladores asociados al mismo evento.
        evento.stopPropagation();

        // menu: Referencia al elemento HTML que contiene el menú desplegable.
        //
        // classList: Propiedad que proporciona acceso a la lista de
        //            clases CSS asociadas al elemento.
        //
        // toggle(): Método de classList que agrega la clase indicada si
        //           no existe y la elimina si ya existe.
        //
        // 'abierto': Clase CSS utilizada para representar el estado visible
        //            del menú.
        //
        // La instrucción alterna el estado de la clase "abierto":
        // - Si no existe, la agrega y el menú se muestra.
        // - Si existe, la elimina y el menú se oculta.
        menu.classList.toggle('abierto');
    });

    // Al hacer clic en cualquier otro lugar de la página, cierra el menú
    // document: Objeto global del navegador que representa el
    //           documento HTML actual.
    //
    // addEventListener(): Método utilizado para registrar un
    //                      controlador de eventos sobre el documento.
    //
    // 'click': Evento que se dispara cuando el usuario realiza un
    //          clic sobre un elemento de la página.
    //
    // function(): Función anónima que será ejecutada cada vez que
    //             se produzca un evento "click" en el documento.
    //
    // La instrucción registra un controlador global que detecta
    // cualquier clic realizado fuera del botón del menú.
    // ───────────────────────────────────────────────────────────
    // Elemento:           document.addEventListener('click', function () { ... })
    // Comentario técnico: Escucha cualquier clic fuera del botón de usuario y retira la clase "abierto" del menú desplegable.
    // Función técnica:    Cerrar automáticamente el menú desplegable del usuario al hacer clic en otra zona de la página.
    // Rol arquitectónico: Control de cierre por clic externo en la Vista.
    // Diccionario:
    //   - abierto: clase CSS definida en base.css que hace visible el menú desplegable.
    // ───────────────────────────────────────────────────────────
    document.addEventListener('click', function () {

        // menu: Referencia al elemento HTML que contiene el menú
        //       desplegable del usuario.
        //
        // classList: Propiedad que proporciona acceso a las clases CSS
        //            asociadas al elemento.
        //
        // remove(): Método de classList que elimina una clase específica
        //           del elemento.
        //
        // 'abierto': Clase CSS utilizada para representar el estado
        //            visible del menú.
        //
        // La instrucción elimina la clase "abierto" del menú.
        // Al eliminarla, el selector CSS:
        //
        // .menu-desplegable.abierto
        //
        // deja de coincidir con el elemento y vuelve a aplicarse:
        //
        // .menu-desplegable {
        //     display: none;
        // }
        //
        // Por tanto, el menú vuelve a ocultarse.
        menu.classList.remove('abierto');
    });
});
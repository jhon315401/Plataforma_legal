// ═══════════════════════════════════════════════════════════
// ARCHIVO:    static/js/comprar_validaciones.js
// FUNCIÓN:    Validación de comodidad en el navegador para el formulario Comprar Documento
// PROYECTO:   PMV Plataforma Legalis — SENA ADSO
// VERSIÓN:    1.0 (Incremento Comprar Documento — Paso 10, RN11)
// ═══════════════════════════════════════════════════════════
//
// ¿Qué hace este archivo?
// Antes de enviar el formulario al servidor, revisa que el Cliente Autenticado
// haya elegido una de las tres opciones de la simulación:
//   - "ÉXITO"
//   - "NO APROBADO"
//   - "EXCEPCIÓN DEL SISTEMA"
//
// Regla arquitectónica importante:
// Este script SOLO ayuda al usuario en el navegador para evitar envíos vacíos.
// La validación definitiva SIEMPRE se ejecuta en el servidor (logic/compra.py).
// ═══════════════════════════════════════════════════════════

// ───────────────────────────────────────────────────────────
// Elemento:           document.addEventListener('DOMContentLoaded', function () { ... })
// Comentario técnico: Espera a que todo el documento HTML termine de cargar antes de buscar el formulario y conectar sus eventos.
// Función técnica:    Evitar errores por intentar leer elementos HTML que todavía no existen en la página.
// Rol arquitectónico: Punto de entrada seguro del script en la capa Vista.
// Diccionario:
//   - DOMContentLoaded: evento del navegador que avisa cuando la estructura HTML ya está lista.
//   - addEventListener: método que conecta una función a un evento (clic, envío, cambio, etc.).
// ───────────────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', function () {

    // ───────────────────────────────────────────────────────────
    // Elemento:           Constantes formulario, listaOpciones, cajaError y opcionesRadio
    // Comentario técnico: Busca en el documento HTML el formulario, el contenedor de tarjetas, el bloque de error y los tres botones de opción.
    // Función técnica:    Guardar referencias a los elementos del formulario para validarlos y mostrar o limpiar avisos.
    // Rol arquitectónico: Enlace entre el HTML de comprar_documento.html y la lógica de comodidad en JavaScript.
    // Diccionario:
    //   - document.getElementById(): busca un único elemento HTML por su atributo id.
    //   - querySelectorAll(): devuelve una lista con todos los elementos que cumplen un selector CSS.
    // ───────────────────────────────────────────────────────────
    const formulario = document.getElementById('form-comprar-documento');
    const listaOpciones = document.getElementById('lista-opciones-simulacion');
    const cajaError = document.getElementById('error-resultado');

    if (!formulario || !listaOpciones || !cajaError) {
        return;
    }

    const opcionesRadio = formulario.querySelectorAll('input[name="resultado_simulacion"]');

    // ───────────────────────────────────────────────────────────
    // Elemento:           const RESULTADOS_PERMITIDOS = [...]
    // Comentario técnico: Lista de apoyo en cliente con las tres cadenas exactas permitidas por la simulación.
    // Función técnica:    Comprobar que la opción marcada corresponda a uno de los tres resultados oficiales (RN11).
    // Rol arquitectónico: Espejo informativo de la lista cerrada del Modelo (la autoridad definitiva sigue siendo Python).
    // Diccionario:
    //   - const: declara una variable que no se reasigna.
    //   - arreglo (array): lista ordenada de valores encerrada entre corchetes [ ].
    // ───────────────────────────────────────────────────────────
    const RESULTADOS_PERMITIDOS = [
        'ÉXITO',
        'NO APROBADO',
        'EXCEPCIÓN DEL SISTEMA'
    ];

    // ───────────────────────────────────────────────────────────
    // Elemento:           function mostrarError(mensaje)
    // Comentario técnico: Escribe el texto de aviso en #error-resultado, lo vuelve visible y resalta el borde del grupo de opciones.
    // Función técnica:    Indicarle de forma clara al cliente que debe elegir un resultado antes de confirmar la compra.
    // Rol arquitectónico: Retroalimentación visual en la capa Vista.
    // Diccionario:
    //   - textContent: escribe texto plano de forma segura dentro de una etiqueta HTML.
    //   - classList.add(): agrega una clase CSS a un elemento para cambiar su apariencia.
    // ───────────────────────────────────────────────────────────
    function mostrarError(mensaje) {
        cajaError.textContent = mensaje;
        cajaError.classList.add('error-campo-visible');
        listaOpciones.classList.add('lista-opciones-error');
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           function limpiarError()
    // Comentario técnico: Borra el texto del contenedor de error y retira las clases CSS de visibilidad y borde rojo.
    // Función técnica:    Restaurar el aspecto normal del formulario apenas el cliente selecciona una opción válida.
    // Rol arquitectónico: Limpieza visual de estado en la capa Vista.
    // Diccionario:
    //   - classList.remove(): quita una clase CSS de un elemento HTML.
    // ───────────────────────────────────────────────────────────
    function limpiarError() {
        cajaError.textContent = '';
        cajaError.classList.remove('error-campo-visible');
        listaOpciones.classList.remove('lista-opciones-error');
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           function obtenerSeleccionValida()
    // Comentario técnico: Recorre los botones radio del formulario y devuelve el valor del botón marcado si pertenece a RESULTADOS_PERMITIDOS.
    // Función técnica:    Verificar si el usuario ya eligió una de las tres opciones oficiales antes de enviar el formulario.
    // Rol arquitectónico: Validación de comodidad del paso 10 en el navegador.
    // Diccionario:
    //   - checked: propiedad booleana de un input radio que vale true cuando está seleccionado.
    //   - includes(): pregunta si un arreglo contiene exactamente el valor buscado.
    // ───────────────────────────────────────────────────────────
    function obtenerSeleccionValida() {
        for (let i = 0; i < opcionesRadio.length; i++) {
            const opcion = opcionesRadio[i];
            if (opcion.checked && RESULTADOS_PERMITIDOS.includes(opcion.value)) {
                return opcion.value;
            }
        }
        return null;
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Escucha del evento 'change' en cada botón radio
    // Comentario técnico: Conecta cada botón de opción al evento 'change' para limpiar el mensaje de error en cuanto el usuario elija una opción.
    // Función técnica:    Mejorar la experiencia de uso eliminando el aviso rojo de inmediato al corregir.
    // Rol arquitectónico: Interacción reactiva simple en JavaScript vanilla.
    // Diccionario:
    //   - change: evento que se dispara cuando el usuario cambia la selección de un campo.
    // ───────────────────────────────────────────────────────────
    for (let i = 0; i < opcionesRadio.length; i++) {
        opcionesRadio[i].addEventListener('change', function () {
            if (obtenerSeleccionValida() !== null) {
                limpiarError();
            }
        });
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           formulario.addEventListener('submit', function (evento) { ... })
    // Comentario técnico: Intercepta el envío del formulario; si no hay una opción válida seleccionada, cancela el envío y muestra el aviso.
    // Función técnica:    Evitar una ida innecesaria al servidor cuando el usuario presiona «Confirmar compra» sin marcar ninguna opción.
    // Rol arquitectónico: Control previo al envío POST en la capa Vista.
    // Diccionario:
    //   - submit: evento que ocurre cuando el usuario envía un formulario.
    //   - evento.preventDefault(): detiene el envío normal del formulario hacia el servidor.
    // ───────────────────────────────────────────────────────────
    formulario.addEventListener('submit', function (evento) {
        if (obtenerSeleccionValida() === null) {
            evento.preventDefault();
            mostrarError('Seleccione uno de los tres resultados de la simulación para continuar.');
            return;
        }
        limpiarError();
    });
});

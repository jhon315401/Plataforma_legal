// ═══════════════════════════════════════════════════════════
// ARCHIVO:    menu_movil.js
// FUNCIÓN:    Controla la apertura y cierre del menú hamburguesa en pantallas <= 768px (RN02)
// PROYECTO:   PMV Plataforma Legalis — SENA ADSO
// VERSIÓN:    1.0 (Incremento 5 — JavaScript vanilla)
// ═══════════════════════════════════════════════════════════

// ───────────────────────────────────────────────────────────
// Elemento:           DOMContentLoaded + manejador del botón #boton-menu-movil
// Comentario técnico: Espera a que el documento HTML termine de cargar y enlaza los eventos de clic y teclado al botón hamburguesa y al menú de navegación.
// Función técnica:    Alternar la clase "menu-movil-abierto" al pulsar el botón en móvil y actualizar el atributo aria-expanded para accesibilidad (RN02, flujo alterno 3.1).
// Rol arquitectónico: Comportamiento interactivo de la cabecera en el navegador (lado del cliente).
// Diccionario:
//   - DOMContentLoaded: evento del navegador que avisa cuando la estructura HTML ya está lista para leerse desde JavaScript.
//   - document.getElementById(): busca un elemento único del HTML por su atributo id.
//   - classList.toggle(): agrega una clase CSS si no está presente, o la quita si ya existe.
//   - aria-expanded: atributo de accesibilidad que indica "true" si el menú está desplegado o "false" si está cerrado.
//   - Escape: tecla del teclado que permite cerrar el menú desplegado por comodidad.
// ───────────────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', function () {
    const botonMenu = document.getElementById('boton-menu-movil');
    const menuNavegacion = document.getElementById('menu-navegacion-principal');

    if (!botonMenu || !menuNavegacion) {
        return;
    }

    botonMenu.addEventListener('click', function (evento) {
        evento.stopPropagation();
        const abierto = menuNavegacion.classList.toggle('menu-movil-abierto');
        botonMenu.setAttribute('aria-expanded', abierto ? 'true' : 'false');
    });

    document.addEventListener('click', function (evento) {
        if (!menuNavegacion.classList.contains('menu-movil-abierto')) {
            return;
        }
        if (!menuNavegacion.contains(evento.target) && !botonMenu.contains(evento.target)) {
            menuNavegacion.classList.remove('menu-movil-abierto');
            botonMenu.setAttribute('aria-expanded', 'false');
        }
    });

    document.addEventListener('keydown', function (evento) {
        if (evento.key === 'Escape' && menuNavegacion.classList.contains('menu-movil-abierto')) {
            menuNavegacion.classList.remove('menu-movil-abierto');
            botonMenu.setAttribute('aria-expanded', 'false');
        }
    });
});

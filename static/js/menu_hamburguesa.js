// ═══════════════════════════════════════════════════════════
// ARCHIVO:    menu_hamburguesa.js
// FUNCIÓN:    Controla el menú hamburguesa con panel lateral (drawer) en pantallas <= 768px
// PROYECTO:   PMV Plataforma Legalis — SENA ADSO
// VERSIÓN:    1.0 (JavaScript vanilla)
// ═══════════════════════════════════════════════════════════

// ───────────────────────────────────────────────────────────
// Elemento:           document.addEventListener('DOMContentLoaded', function () { ... })
// Comentario técnico: Espera a que el DOM esté listo, valida la existencia del botón, overlay y drawer, y enlaza las acciones de apertura y cierre.
// Función técnica:    Abrir y cerrar el panel lateral móvil actualizando aria-expanded, aria-hidden y el bloqueo de scroll del body; cierra con botón X, overlay, tecla Escape o al redimensionar a > 768px.
// Rol arquitectónico: Comportamiento interactivo global del menú móvil heredado desde base.html.
// Diccionario:
//   - DOMContentLoaded: evento del navegador que indica que el HTML ya terminó de cargarse.
//   - aria-expanded / aria-hidden: atributos de accesibilidad que informan el estado visible u oculto del drawer.
//   - drawer-abierto: clase CSS en <body> que impide el desplazamiento vertical de fondo mientras el panel está abierto.
// ───────────────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', function () {
    const botonAbrir = document.getElementById('boton-menu-hamburguesa');
    const botonCerrar = document.getElementById('boton-cerrar-drawer');
    const overlay = document.getElementById('overlay-menu-movil');
    const drawer = document.getElementById('drawer-movil');

    if (!botonAbrir || !botonCerrar || !overlay || !drawer) {
        return;
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           function abrirDrawer()
    // Comentario técnico: Agrega la clase "abierto" al drawer y al overlay, agrega "drawer-abierto" al body y actualiza aria-expanded y aria-hidden.
    // Función técnica:    Mostrar el panel lateral deslizable desde la derecha y bloquear el desplazamiento vertical del fondo.
    // Rol arquitectónico: Acción de apertura del menú móvil en el lado del cliente.
    // Diccionario:
    //   - classList.add(): añade una clase CSS a un elemento HTML.
    //   - setAttribute(): actualiza el valor de un atributo de accesibilidad (aria-expanded / aria-hidden).
    // ───────────────────────────────────────────────────────────
    function abrirDrawer() {
        drawer.classList.add('abierto');
        overlay.classList.add('abierto');
        document.body.classList.add('drawer-abierto');
        botonAbrir.setAttribute('aria-expanded', 'true');
        drawer.setAttribute('aria-hidden', 'false');
        overlay.setAttribute('aria-hidden', 'false');
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           function cerrarDrawer()
    // Comentario técnico: Quita la clase "abierto" del drawer y overlay, libera "drawer-abierto" del body y restablece aria-expanded a "false" y aria-hidden a "true".
    // Función técnica:    Ocultar el panel lateral móvil y devolver el desplazamiento normal de la página.
    // Rol arquitectónico: Acción de cierre reutilizada por el botón X, overlay, tecla Escape y cambio de tamaño > 768px.
    // Diccionario:
    //   - classList.remove(): retira una clase CSS de un elemento HTML.
    // ───────────────────────────────────────────────────────────
    function cerrarDrawer() {
        drawer.classList.remove('abierto');
        overlay.classList.remove('abierto');
        document.body.classList.remove('drawer-abierto');
        botonAbrir.setAttribute('aria-expanded', 'false');
        drawer.setAttribute('aria-hidden', 'true');
        overlay.setAttribute('aria-hidden', 'true');
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Listeners de clic, teclado (Escape) y redimensionamiento (resize > 768px)
    // Comentario técnico: Conecta #boton-menu-hamburguesa, #boton-cerrar-drawer, #overlay-menu-movil, la tecla Escape y window.resize con abrirDrawer() y cerrarDrawer().
    // Función técnica:    Garantizar que el usuario pueda abrir y cerrar el menú móvil por cualquier vía intuitiva y que se cierre solo al pasar a vista de escritorio.
    // Rol arquitectónico: Gestión de eventos interactivos del menú móvil en el navegador.
    // Diccionario:
    //   - window.innerWidth: ancho actual de la ventana del navegador en píxeles.
    //   - resize: evento que se dispara cuando cambia el tamaño de la ventana.
    // ───────────────────────────────────────────────────────────
    botonAbrir.addEventListener('click', function () {
        if (drawer.classList.contains('abierto')) {
            cerrarDrawer();
        } else {
            abrirDrawer();
        }
    });

    botonCerrar.addEventListener('click', cerrarDrawer);
    overlay.addEventListener('click', cerrarDrawer);

    document.addEventListener('keydown', function (evento) {
        if (evento.key === 'Escape' && drawer.classList.contains('abierto')) {
            cerrarDrawer();
        }
    });

    window.addEventListener('resize', function () {
        if (window.innerWidth > 768 && drawer.classList.contains('abierto')) {
            cerrarDrawer();
        }
    });
});

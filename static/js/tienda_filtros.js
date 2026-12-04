// ═══════════════════════════════════════════════════════════
// ARCHIVO:    tienda_filtros.js
// FUNCIÓN:    Búsqueda por nombre en tiempo real y filtro por categoría oficial en la Página Principal (RN13, RN14)
// PROYECTO:   PMV Plataforma Legalis — SENA ADSO
// VERSIÓN:    1.0 (Incremento 5 — JavaScript vanilla)
// ═══════════════════════════════════════════════════════════

// ───────────────────────────────────────────────────────────
// Elemento:           DOMContentLoaded — Inicialización de filtros en tiempo real
// Comentario técnico: Enlaza la barra de búsqueda y la lista desplegable de Categoría con el endpoint /api/plantillas-activas del servidor.
// Función técnica:    Consultar en vivo al servidor con cada carácter escrito o cambio de categoría, manteniendo ambos criterios combinados y sin recargar la página (RN13, RN14, RNF13, RNF14).
// Rol arquitectónico: Lógica de presentación interactiva en el lado del cliente; la validación de categoría y la consulta SQL siempre ocurren en el servidor.
// Diccionario:
//   - fetch(): herramienta nativa del navegador para pedir datos al servidor sin recargar la página.
//   - encodeURIComponent(): codifica texto para enviarlo de forma segura dentro de una URL (tildes, espacios, símbolos).
//   - idSolicitud: contador que evita que una respuesta lenta anterior sobrescriba una más reciente.
//   - textContent: asigna texto plano a un elemento del DOM evitando ejecución de código HTML malicioso (XSS).
// ───────────────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', function () {
    const panelFiltros = document.getElementById('panel-filtros-tienda');
    const inputBusqueda = document.getElementById('filtro-busqueda-tienda');
    const selectCategoria = document.getElementById('filtro-categoria-tienda');
    const contenedorListado = document.getElementById('listado-plantillas-tienda');

    if (!panelFiltros || !inputBusqueda || !selectCategoria || !contenedorListado) {
        return;
    }

    const urlApi = panelFiltros.getAttribute('data-url-api');
    if (!urlApi) {
        return;
    }

    let idSolicitudActual = 0;

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función construirTarjeta(fila)
    // Comentario técnico: Crea en memoria el elemento <article class="tarjeta-plantilla"> a partir de un objeto JSON devuelto por el servidor.
    // Función técnica:    Dibujar exactamente la misma estructura visual que el servidor renderiza en index.html (portada 3:4 o "Sin portada", categoría, versión, nombre, descripción, precio y fecha).
    // Rol arquitectónico: Generación segura del DOM en el navegador.
    // Diccionario:
    //   - document.createElement(): crea una nueva etiqueta HTML en memoria desde JavaScript.
    //   - appendChild(): inserta un elemento hijo dentro de un elemento padre.
    //   - fila: objeto JSON con los datos ya formateados por el servidor para una plantilla activa.
    // ───────────────────────────────────────────────────────────
    function construirTarjeta(fila) {
        const tarjeta = document.createElement('article');
        tarjeta.className = 'tarjeta-plantilla';

        const colPortada = document.createElement('div');
        colPortada.className = 'columna-portada-tarjeta';

        const enlacePortada = document.createElement('a');
        enlacePortada.className = 'enlace-detalle-tarjeta';
        enlacePortada.href = fila.url_detalle || '#';
        enlacePortada.setAttribute('aria-label', 'Ver detalle de ' + fila.nombre);

        if (fila.portada_existe && fila.portada_url) {
            const img = document.createElement('img');
            img.className = 'portada-tarjeta';
            img.src = fila.portada_url;
            img.alt = 'Portada de ' + fila.nombre;
            enlacePortada.appendChild(img);
        } else {
            const sinPortada = document.createElement('div');
            sinPortada.className = 'sin-portada-tarjeta';
            sinPortada.textContent = 'Sin portada';
            enlacePortada.appendChild(sinPortada);
        }
        colPortada.appendChild(enlacePortada);

        const colInfo = document.createElement('div');
        colInfo.className = 'columna-info-tarjeta';

        const cabecera = document.createElement('div');
        cabecera.className = 'cabecera-tarjeta';

        const etCategoria = document.createElement('span');
        etCategoria.className = 'etiqueta-categoria-tarjeta';
        etCategoria.textContent = fila.categoria;

        const etVersion = document.createElement('span');
        etVersion.className = 'version-tarjeta';
        etVersion.textContent = 'Versión ' + fila.version;

        cabecera.appendChild(etCategoria);
        cabecera.appendChild(etVersion);

        const titulo = document.createElement('h2');
        titulo.className = 'nombre-tarjeta';

        const enlaceTitulo = document.createElement('a');
        enlaceTitulo.className = 'enlace-titulo-tarjeta';
        enlaceTitulo.href = fila.url_detalle || '#';
        enlaceTitulo.textContent = fila.nombre;
        titulo.appendChild(enlaceTitulo);

        const descripcion = document.createElement('p');
        descripcion.className = 'descripcion-tarjeta';
        descripcion.textContent = fila.descripcion;

        const pie = document.createElement('div');
        pie.className = 'pie-tarjeta';

        const metadatos = document.createElement('div');
        metadatos.className = 'metadatos-pie-tarjeta';

        const precio = document.createElement('span');
        precio.className = 'precio-tarjeta';
        precio.textContent = fila.precio_texto;

        const fecha = document.createElement('span');
        fecha.className = 'fecha-tarjeta';
        fecha.textContent = fila.fecha_texto;

        metadatos.appendChild(precio);
        metadatos.appendChild(fecha);
        pie.appendChild(metadatos);

        // ───────────────────────────────────────────────────────────
        // Elemento:           const acciones = document.createElement('div') y const enlaceComprar = document.createElement('a')
        // Comentario técnico: Crea el contenedor ".acciones-tarjeta" y el enlace ".boton-comprar-plantilla" apuntando a "fila.url_comprar" con el texto "Comprar plantilla".
        // Función técnica:    Mantener el botón "Comprar plantilla" operativo en cada tarjeta tras actualizar el listado por búsqueda o filtro sin recargar (RN11, RN15–RN18).
        // Rol arquitectónico: Construcción segura del botón de acción en el DOM desde JavaScript.
        // Diccionario:
        //   - href: dirección de destino que abre el navegador al pulsar el enlace.
        //   - fila.url_comprar: URL /comprar/<id> enviada por el servidor en el JSON.
        //   - textContent: asigna el texto visible del botón de forma segura.
        // ───────────────────────────────────────────────────────────
        const acciones = document.createElement('div');
        acciones.className = 'acciones-tarjeta';

        const enlaceComprar = document.createElement('a');
        enlaceComprar.className = 'boton-comprar-plantilla';
        enlaceComprar.href = fila.url_comprar || '#';
        enlaceComprar.textContent = 'Comprar plantilla';

        acciones.appendChild(enlaceComprar);
        pie.appendChild(acciones);

        colInfo.appendChild(cabecera);
        colInfo.appendChild(titulo);
        colInfo.appendChild(descripcion);
        colInfo.appendChild(pie);

        tarjeta.appendChild(colPortada);
        tarjeta.appendChild(colInfo);

        return tarjeta;
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función renderizarResultados(plantillas)
    // Comentario técnico: Limpia el contenedor del listado y dibuja las tarjetas recibidas o el aviso "No se encontraron plantillas".
    // Función técnica:    Mantener sincronizada la pantalla con la respuesta del servidor sin borrar lo escrito en los filtros (RN13, RN14, pasos 22.1 y 25.1).
    // Rol arquitectónico: Actualización de la Vista tras una consulta en vivo.
    // Diccionario:
    //   - innerHTML = '': limpia el contenido previo del contenedor antes de insertar los nuevos nodos.
    //   - DocumentFragment: contenedor temporal en memoria para insertar todas las tarjetas de una sola vez.
    // ───────────────────────────────────────────────────────────
    function renderizarResultados(plantillas) {
        contenedorListado.innerHTML = '';

        if (!plantillas || plantillas.length === 0) {
            const aviso = document.createElement('div');
            aviso.className = 'mensaje-sin-plantillas';
            aviso.textContent = 'No se encontraron plantillas';
            contenedorListado.appendChild(aviso);
            return;
        }

        const fragmento = document.createDocumentFragment();
        for (let i = 0; i < plantillas.length; i++) {
            fragmento.appendChild(construirTarjeta(plantillas[i]));
        }
        contenedorListado.appendChild(fragmento);
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           Función consultarPlantillas()
    // Comentario técnico: Lee el texto de búsqueda y la categoría seleccionada y consulta /api/plantillas-activas en una sola petición GET.
    // Función técnica:    Enviar ambos criterios al servidor y actualizar el listado en pantalla; ante fallo de servidor, no muestra tarjetas incompletas (EXC02).
    // Rol arquitectónico: Comunicación asíncrona entre la Vista y el Controlador.
    // Diccionario:
    //   - async / await: sintaxis de JavaScript para esperar respuestas de red sin congelar la página.
    //   - try / catch: bloque para atrapar fallas de conexión o de respuesta sin romper la interfaz.
    // ───────────────────────────────────────────────────────────
    async function consultarPlantillas() {
        idSolicitudActual += 1;
        const miSolicitud = idSolicitudActual;

        const nombre = inputBusqueda.value;
        const categoria = selectCategoria.value;
        const consulta =
            urlApi +
            '?nombre=' + encodeURIComponent(nombre) +
            '&categoria=' + encodeURIComponent(categoria);

        try {
            const respuesta = await fetch(consulta, {
                method: 'GET',
                headers: { 'Accept': 'application/json' },
            });

            if (miSolicitud !== idSolicitudActual) {
                return;
            }

            if (!respuesta.ok) {
                contenedorListado.innerHTML = '';
                return;
            }

            const datos = await respuesta.json();
            if (miSolicitud !== idSolicitudActual) {
                return;
            }

            if (!datos || !datos.ok) {
                contenedorListado.innerHTML = '';
                return;
            }

            renderizarResultados(datos.plantillas);
        } catch (error) {
            if (miSolicitud === idSolicitudActual) {
                contenedorListado.innerHTML = '';
            }
        }
    }

    // ───────────────────────────────────────────────────────────
    // Elemento:           inputBusqueda.addEventListener('input', consultarPlantillas) y selectCategoria.addEventListener('change', consultarPlantillas)
    // Comentario técnico: "addEventListener('input', ...)" ejecuta consultarPlantillas con cada carácter escrito o borrado; "addEventListener('change', ...)" lo ejecuta al cambiar la categoría.
    // Función técnica:    Combinar ambos controles en tiempo real y actualizar las tarjetas sin recargar la página (RN13, RN14, RNF13).
    // Rol arquitectónico: Enlace de eventos del usuario con la consulta al servidor en el lado del cliente.
    // Diccionario:
    //   - addEventListener(): registra una función que se ejecuta cuando ocurre un evento del usuario.
    //   - input: evento disparado inmediatamente con cada letra escrita o borrada en un campo de texto.
    //   - change: evento disparado cuando se selecciona otra opción en una lista desplegable (<select>).
    // ───────────────────────────────────────────────────────────
    inputBusqueda.addEventListener('input', consultarPlantillas);
    selectCategoria.addEventListener('change', consultarPlantillas);
});

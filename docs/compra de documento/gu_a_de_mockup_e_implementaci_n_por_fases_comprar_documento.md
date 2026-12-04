# Guía de Diseño UI/UX e Implementación por Fases — Incremento: Comprar Documento

**Proyecto:** PMV — Plataforma Legalis (SENA — ADSO)  
**Caso de Uso:** Comprar Documento (Simulación de Compra y Registro de Operación)  
**Artefactos base:** `Matriz_Requisitos_Comprar_Documento-v4.docx`, `Caso_Uso_Comprar_Documento-v2.docx`, `Diagrama_Actividades_Comprar_Documento.drawio.xml`, `Diagrama_Secuencia_Comprar_Documento.drawio.xml`, `Modelo_Conceptual_Comprar_Documento.drawio.xml`, `Diagrama_Logico_Comprar_Documento.drawio.xml`, `paleta_colores_y_estilos.md` y `mockup_comprar_documento.html`.

---

## 1. Reglas Inviolables y Alcance Exacto (Sin Alucinaciones)

1. **Arquitectura MVC estricta (Modelo → Controlador → Vista):**
   * **Modelo (`logic/`):** reglas de negocio, validaciones definitivas y SQL parametrizado (`?`). Retorna tuplas `(bool, codigo_o_datos)`. Nunca importa Flask, `session`, `flash` ni HTML.
   * **Controlador (`controllers/` y `app.py`):** verifica sesión y rol en cada solicitud (`requiere_rol('CLIENTE')`), delega en el Modelo, emite `flash(mensaje, categoria)` en ese orden exacto y responde con `redirect()` o `render_template()`.
   * **Vista (`templates/` y `static/`):** hereda `base.html`, enlaza `registro.css` + `comprar.css` y usa JavaScript vanilla solo para validación de comodidad en el navegador.
2. **Estructura exacta de la tabla `compras` (Modelo Lógico — 4 columnas):**
   * `id` (`INTEGER PRIMARY KEY AUTOINCREMENT`)
   * `usuario_id` (`INTEGER NOT NULL`, `FOREIGN KEY` → `usuarios(id)`)
   * `plantilla_id` (`INTEGER NOT NULL`, `FOREIGN KEY` → `plantillas(id)`)
   * `resultado` (`TEXT NOT NULL`: únicamente `'ÉXITO'`, `'NO APROBADO'` o `'EXCEPCIÓN DEL SISTEMA'`)
   * *Prohibido agregar columnas fuera de alcance (sin fecha de pago, método de pago, comprobante ni carrito).*
3. **Delimitación de alcance (`RN01`, `RN19`, `RN20`):**
   * Cada operación corresponde a **una sola plantilla** (sin carrito de compras).
   * **No existe descarga de archivos `.docx` ni consulta de historial** en este incremento; ambos pertenecen al incremento **«Mis compras»**. El archivo Word permanece protegido en `almacen_privado/plantillas_word/`.
   * No modificar incrementos cerrados directamente: cualquier ajuste mínimo en `app.py` o `templates/detalle.html` debe encapsularse entre marcas `# >>> INICIO ADENDO INCREMENTO COMPRAR DOCUMENTO` y `# <<< FIN ADENDO INCREMENTO COMPRAR DOCUMENTO`.
4. **Mensajes literales obligatorios:**

| Código | Escenario | Categoría Flash | Mensaje literal exacto |
| :--- | :--- | :---: | :--- |
| `MSJ-FP-01` | Paso `13.1` (`ÉXITO`) | `'exito'` | `¡Compra realizada exitosamente! Puede consultar su compra en Mis compras` |
| `MSJ-FA-01` / `06` | Pasos `5.1` y `11.1` (no existe) | `'excepcion'` | `La plantilla solicitada no existe` |
| `MSJ-FA-02` / `08` | Pasos `5.2` y `11.3` (error `plantillas`) | `'excepcion'` | `No fue posible verificar la disponibilidad de la plantilla. Intente nuevamente` |
| `MSJ-FA-03` / `07` | Pasos `6.1` y `11.2` (`INACTIVO`) | `'excepcion'` | `La plantilla ya no está disponible` |
| `MSJ-FA-04` / `10` | Pasos `7.1` y `12.2` (ya adquirida) | `'excepcion'` | `Ya adquirió esta plantilla` |
| `MSJ-FA-05` | Paso `7.3` (error `compras`) | `'excepcion'` | `No fue posible completar la verificación. Intente nuevamente` |
| `MSJ-FA-09` | Paso `12.1` (error al guardar) | `'excepcion'` | `No fue posible guardar la operación. Intente nuevamente` |
| `MSJ-FA-11` | Paso `13.2` (`NO APROBADO`) | `'excepcion'` | `La compra no fue aprobada por fondos insuficientes. Puede intentarlo nuevamente` |
| `MSJ-FA-12` | Paso `13.3` (`EXCEPCIÓN DEL SISTEMA`) | `'excepcion'` | `Ocurrió un error al procesar la compra. Intente nuevamente` |

---

## 2. Especificación del Mockup UI/UX (`mockup_comprar_documento.html`)

La interfaz del incremento **Comprar Documento** (`templates/comprar_documento.html`) corresponde exclusivamente a los **Pasos 8 al 14** y sigue fielmente `paleta_colores_y_estilos.md`:

* **Herencia y reutilización:** extiende `templates/base.html` y carga primero `static/css/registro.css` (para `.contenedor-formulario`, `.titulo-formulario`, `.etiqueta-campo`, `.mensaje-exito`, `.mensaje-exception`, `.error-campo`, `.enlace-secundario`) y luego `static/css/comprar.css`.
* **Tarjeta central (`.contenedor-formulario`):** `max-width: 560px`, fondo `#FFFFFF`, borde `1px solid #E5E5E5`, radio `8px`, sombra `0 2px 8px rgba(0,0,0,0.05)`, `padding: 40px` en escritorio.
* **Resumen de la plantilla (EXACTAMENTE 4 datos — `RN09`, `RN10`):**
  1. **Categoría** (píldora `#E8EEF4` / `#1F4E79`).
  2. **Versión** (`Versión X.Y`).
  3. **Nombre de la plantilla** (`#1D1D1F`, negrita).
  4. **Precio** (`$ XX.XXX`, `#1F4E79`, negrita).
  * Incluye una nota discreta indicando que el archivo `.docx` permanece protegido y corresponde al incremento «Mis compras».
* **Formulario de simulación (`Paso 10`, `RN11`):**
  * Grupo `radiogroup` con 3 tarjetas seleccionables sin preselección inicial: `ÉXITO`, `NO APROBADO` y `EXCEPCIÓN DEL SISTEMA`.
  * Botón primario `.boton-comprar` (`#1F4E79`, `:hover #163A5C`, `100%` ancho) con texto **«Confirmar compra»**.
  * Enlace secundario `← Volver a la Página de Documento`.
* **Adaptabilidad (`@media (max-width: 768px)` — `RNF09`):** la tarjeta ocupa `100%` del ancho (`padding: 25px 20px`, sin sombra ni bordes laterales) y el botón aumenta su área táctil (`padding: 16px 24px`) sin desbordamiento horizontal.

---

## 3. Formato Obligatorio de Documentación en 5 Partes

Cada bloque de código implementado en las fases siguientes debe documentarse respetando estrictamente esta estructura:

| Campo | Qué responde |
| :--- | :--- |
| **Elemento** | ¿Cuál es la línea de código que se va a explicar? |
| **Comentario técnico** | ¿Qué significa cada palabra de esa línea? |
| **Función técnica** | ¿Qué hace la línea cuando el motor (SQLite, Python/Flask o el navegador) la ejecuta? |
| **Rol arquitectónico** | ¿Para qué sirve dentro del diseño completo de la base de datos o de la arquitectura MVC? |
| **Diccionario** | ¿Cómo se definiría en una frase corta, como en un diccionario? |

---

## 4. Plan de Implementación por Fases (Archivos Afectados)

### Fase 0 — Diagnóstico del Repositorio (Sin modificar archivos)

1. Leer `AGENTS.md`, `database/schema.sql`, `database/conexion.py`, `auxiliares_controlador.py`, `logic/plantilla.py`, `app.py`, `templates/base.html` y `templates/detalle.html`.
2. Verificar que `session['cliente_id']` y `session['rol']` coincidan con los nombres usados en `CU-02` y `requiere_rol('CLIENTE')`.
3. Verificar si la tabla `compras` ya existe en `database/schema.sql` con 3 columnas (del incremento anterior) para añadir la columna `resultado` o crearla con sus 4 columnas exactas.

---

### Fase 1 — Capa de Datos (`database/schema.sql`)

**Archivo afectado:** `database/schema.sql`  
**Objetivo:** Garantizar la creación automática de la tabla `compras` al iniciar la aplicación sin alterar `usuarios`, `plantillas` ni `codigo_recuperacion` (`RN22`, `RNF22`).

```sql
CREATE TABLE IF NOT EXISTS compras (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER NOT NULL,
    plantilla_id INTEGER NOT NULL,
    resultado TEXT NOT NULL,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    FOREIGN KEY (plantilla_id) REFERENCES plantillas(id)
);
```

#### Documentación en 5 partes — Fase 1 (`database/schema.sql`)

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `CREATE TABLE IF NOT EXISTS compras (` |
| **Comentario técnico** | `CREATE TABLE`: crea una tabla; `IF NOT EXISTS`: solo si aún no existe; `compras`: nombre oficial de la tabla. |
| **Función técnica** | Cuando SQLite la ejecuta al iniciar la aplicación, crea la estructura de la tabla únicamente si no existe, evitando errores y conservando los datos previos. |
| **Rol arquitectónico** | Cumple `RN22` y `RNF22` garantizando compatibilidad con `usuarios` y `plantillas` sin recrear la base de datos. |
| **Diccionario** | Instrucción que crea de forma segura el contenedor donde se guardan las operaciones de compra. |

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `resultado TEXT NOT NULL,` |
| **Comentario técnico** | `resultado`: nombre de la columna; `TEXT`: tipo de dato cadena de texto; `NOT NULL`: campo obligatorio. |
| **Función técnica** | Obliga a SQLite a rechazar cualquier inserción en `compras` que no incluya un resultado textual (`ÉXITO`, `NO APROBADO` o `EXCEPCIÓN DEL SISTEMA`). |
| **Rol arquitectónico** | Soporta `RN14` y `RN16–RN17` para distinguir adquisiciones efectivas de intentos fallidos dentro de la misma tabla. |
| **Diccionario** | Columna obligatoria que guarda el desenlace de cada simulación de compra. |

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `FOREIGN KEY (usuario_id) REFERENCES usuarios(id),` |
| **Comentario técnico** | `FOREIGN KEY`: llave foránea; `(usuario_id)`: columna local; `REFERENCES usuarios(id)`: apunta a la llave primaria `id` de la tabla `usuarios`. |
| **Función técnica** | Con `PRAGMA foreign_keys = ON`, SQLite verifica antes de guardar que el usuario exista en `usuarios`. |
| **Rol arquitectónico** | Garantiza integridad referencial (`RNF14`, `RNF22`) entre cada compra y el cliente propietario. |
| **Diccionario** | Vínculo obligatorio que asegura que toda compra pertenezca a un usuario real. |

---

### Fase 2 — Capa Modelo (`logic/compra.py`)

**Archivo afectado:** `logic/compra.py` *(nuevo)*  
**Objetivo:** Implementar las reglas de negocio, validaciones de dominio, consulta de compra previa exitosa (`RN07`, `RN08`) y registro atómico en `compras` (`RN11`–`RN15`, `RN21`) sin importar Flask.

```python
import sqlite3
from database.conexion import obtener_conexion

RESULTADOS_PERMITIDOS = (
    'ÉXITO',
    'NO APROBADO',
    'EXCEPCIÓN DEL SISTEMA',
)


def validar_resultado_simulacion(resultado):
    """Valida que el resultado pertenezca a los tres valores oficiales (RN11)."""
    if not isinstance(resultado, str) or resultado not in RESULTADOS_PERMITIDOS:
        return (False, 'RESULTADO_INVALIDO')
    return (True, resultado)


def tiene_compra_exitosa(usuario_id, plantilla_id):
    """Consulta si el cliente ya tiene una compra con resultado ÉXITO (RN07, RN08)."""
    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT 1 FROM compras WHERE usuario_id = ? AND plantilla_id = ? AND resultado = 'ÉXITO' LIMIT 1",
            (usuario_id, plantilla_id),
        )
        existe = cursor.fetchone() is not None
        return (True, existe)
    except sqlite3.Error:
        return (False, 'ERROR_BD')
    finally:
        if conexion:
            conexion.close()


def registrar_compra(usuario_id, plantilla_id, resultado):
    """Revalida disponibilidad, bloquea duplicado ÉXITO y registra en transacción atómica (RN12–RN15, RN21)."""
    valido, dato = validar_resultado_simulacion(resultado)
    if not valido:
        return (False, dato)

    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        # Paso 11: revalidar existencia y estado ACTIVO en plantillas
        cursor.execute("SELECT estado FROM plantillas WHERE id = ?", (plantilla_id,))
        fila_plantilla = cursor.fetchone()
        if fila_plantilla is None:
            return (False, 'NO_EXISTE')
        if fila_plantilla['estado'] != 'ACTIVO':
            return (False, 'INACTIVA')

        # Paso 12.2: impedir segunda adquisición exitosa bajo concurrencia
        cursor.execute(
            "SELECT 1 FROM compras WHERE usuario_id = ? AND plantilla_id = ? AND resultado = 'ÉXITO' LIMIT 1",
            (usuario_id, plantilla_id),
        )
        if cursor.fetchone() is not None:
            return (False, 'YA_ADQUIRIDA')

        # Paso 12: insertar operación con SQL parametrizado
        cursor.execute(
            "INSERT INTO compras (usuario_id, plantilla_id, resultado) VALUES (?, ?, ?)",
            (usuario_id, plantilla_id, resultado),
        )
        conexion.commit()
        return (True, resultado)
    except sqlite3.Error:
        if conexion:
            conexion.rollback()
        return (False, 'ERROR_BD')
    finally:
        if conexion:
            conexion.close()
```

#### Documentación en 5 partes — Fase 2 (`logic/compra.py`)

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `RESULTADOS_PERMITIDOS = ('ÉXITO', 'NO APROBADO', 'EXCEPCIÓN DEL SISTEMA')` |
| **Comentario técnico** | `RESULTADOS_PERMITIDOS`: constante en mayúsculas; tupla inmutable con las tres cadenas oficiales del dominio. |
| **Función técnica** | Almacena en memoria los únicos tres valores aceptados por el servidor para validar la selección recibida del formulario. |
| **Rol arquitectónico** | Materializa `RN11` y `RNF11` en la capa Modelo impidiendo que manipulaciones del navegador inserten estados inválidos. |
| **Diccionario** | Lista cerrada e inmodificable de los resultados válidos de una simulación de compra. |

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `cursor.execute("SELECT 1 FROM compras WHERE usuario_id = ? AND plantilla_id = ? AND resultado = 'ÉXITO' LIMIT 1", (usuario_id, plantilla_id))` |
| **Comentario técnico** | `cursor.execute`: ejecuta SQL; `SELECT 1`: consulta liviana de existencia; `?`: marcadores parametrizados; `resultado = 'ÉXITO'`: filtra solo adquisiciones efectivas; `LIMIT 1`: detiene al primer hallazgo. |
| **Función técnica** | Busca en SQLite si ya existe una compra exitosa para ese usuario y plantilla, ignorando intentos previos `'NO APROBADO'` o `'EXCEPCIÓN DEL SISTEMA'`. |
| **Rol arquitectónico** | Implementa `RN07`, `RN08` y `RNF07` previniendo inyección SQL y bloqueando compras exitosas duplicadas. |
| **Diccionario** | Consulta segura que verifica si el cliente ya compró exitosamente una plantilla. |

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `conexion.commit()` / `conexion.rollback()` |
| **Comentario técnico** | `conexion`: enlace activo a SQLite; `commit()`: confirma los cambios; `rollback()`: deshace cualquier cambio pendiente ante error. |
| **Función técnica** | Guarda definitivamente la fila en `compras` si todas las validaciones pasaron, o revierte la transacción completa si ocurre un `sqlite3.Error`. |
| **Rol arquitectónico** | Garantiza atomicidad y durabilidad (`RN21`, `RNF21`) evitando registros parciales ante fallos (`EXC03`). |
| **Diccionario** | Mecanismo de todo o nada que asegura que una operación quede guardada completa o no quede guardada. |

---

### Fase 3 — Capa Controlador y Adendos (`controllers/compra.py` y `app.py`)

**Archivos afectados:**
* `controllers/compra.py` *(nuevo — Blueprint `compra_bp`)*
* `app.py` *(adendo marcado para registrar `compra_bp` y conservar el adendo de retorno en `CU-02`)*

```python
from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from auxiliares_controlador import requiere_rol
from logic.compra import registrar_compra, tiene_compra_exitosa
from logic.plantilla import consultar_plantilla_por_id, formatear_precio

compra_bp = Blueprint('compra', __name__)


@compra_bp.route('/comprar/<id_plantilla>', methods=['GET', 'POST'])
@requiere_rol('CLIENTE')
def comprar_documento(id_plantilla):
    """Controla el flujo de Comprar Documento (Pasos 3–14, RN02–RN18)."""
    if not str(id_plantilla).isdigit() or int(id_plantilla) <= 0:
        flash('La plantilla solicitada no existe', 'excepcion')
        return redirect(url_for('inicio'))

    plantilla_id = int(id_plantilla)
    usuario_id = session.get('cliente_id')

    if request.method == 'GET':
        ok_p, plantilla = consultar_plantilla_por_id(plantilla_id)
        if not ok_p:
            if plantilla == 'NO_EXISTE':
                flash('La plantilla solicitada no existe', 'excepcion')
                return redirect(url_for('inicio'))
            flash('No fue posible verificar la disponibilidad de la plantilla. Intente nuevamente', 'excepcion')
            return redirect(url_for('detalle_documento', id_plantilla=plantilla_id))

        if plantilla['estado'] != 'ACTIVO':
            flash('La plantilla ya no está disponible', 'excepcion')
            return redirect(url_for('inicio'))

        ok_c, ya_adquirida = tiene_compra_exitosa(usuario_id, plantilla_id)
        if not ok_c:
            flash('No fue posible completar la verificación. Intente nuevamente', 'excepcion')
            return redirect(url_for('detalle_documento', id_plantilla=plantilla_id))

        if ya_adquirida:
            flash('Ya adquirió esta plantilla', 'excepcion')
            return redirect(url_for('detalle_documento', id_plantilla=plantilla_id))

        return render_template(
            'comprar_documento.html',
            plantilla=plantilla,
            precio_formateado=formatear_precio(plantilla['precio']),
        )

    # Método POST: Paso 10–14 (validar resultado, revalidar, registrar y redirigir)
    resultado = request.form.get('resultado_simulacion', '').strip()
    ok_reg, codigo = registrar_compra(usuario_id, plantilla_id, resultado)

    if not ok_reg:
        if codigo == 'RESULTADO_INVALIDO':
            return redirect(url_for('compra.comprar_documento', id_plantilla=plantilla_id))
        if codigo == 'NO_EXISTE':
            flash('La plantilla solicitada no existe', 'excepcion')
            return redirect(url_for('inicio'))
        if codigo == 'INACTIVA':
            flash('La plantilla ya no está disponible', 'excepcion')
            return redirect(url_for('inicio'))
        if codigo == 'YA_ADQUIRIDA':
            flash('Ya adquirió esta plantilla', 'excepcion')
            return redirect(url_for('detalle_documento', id_plantilla=plantilla_id))
        flash('No fue posible guardar la operación. Intente nuevamente', 'excepcion')
        return redirect(url_for('compra.comprar_documento', id_plantilla=plantilla_id))

    if codigo == 'ÉXITO':
        flash('¡Compra realizada exitosamente! Puede consultar su compra en Mis compras', 'exito')
    elif codigo == 'NO APROBADO':
        flash('La compra no fue aprobada por fondos insuficientes. Puede intentarlo nuevamente', 'excepcion')
    else:
        flash('Ocurrió un error al procesar la compra. Intente nuevamente', 'excepcion')

    return redirect(url_for('mis_compras'))
```

#### Documentación en 5 partes — Fase 3 (`controllers/compra.py`)

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `@requiere_rol('CLIENTE')` |
| **Comentario técnico** | `@`: decorador de Python; `requiere_rol`: función protectora de `auxiliares_controlador.py`; `'CLIENTE'`: único rol autorizado. |
| **Función técnica** | Intercepta cada petición `GET` y `POST` antes de ejecutar la función; si no hay sesión redirige a `/ingreso` (conservando `id_plantilla`), y si el rol es `ADMINISTRADOR` rechaza la solicitud sin consultar ni escribir en `compras`. |
| **Rol arquitectónico** | Cumple `RN02`, `RN03`, `RN04` y `RNF03` asegurando control de acceso centralizado en el servidor. |
| **Diccionario** | Candado de seguridad que solo deja pasar a clientes autenticados. |

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `flash('¡Compra realizada exitosamente! Puede consultar su compra en Mis compras', 'exito')` |
| **Comentario técnico** | `flash(...)`: función de Flask para mensajes temporales de sesión; primer argumento: texto literal `MSJ-FP-01`; segundo argumento: categoría `'exito'`. |
| **Función técnica** | Guarda el mensaje en la sesión para que se muestre una sola vez en la pantalla destino tras la redirección. |
| **Rol arquitectónico** | Implementa `RN16` y `RNF16` respetando el orden estricto `flash(mensaje, categoria)` del proyecto. |
| **Diccionario** | Aviso temporal que confirma al usuario el resultado de su operación en la siguiente pantalla. |

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `return redirect(url_for('mis_compras'))` |
| **Comentario técnico** | `return`: devuelve la respuesta HTTP; `redirect(...)`: ordena cambiar de URL; `url_for('mis_compras')`: genera la ruta de la sección «Mis compras». |
| **Función técnica** | Envía un código HTTP 302 al navegador para cargar «Mis compras» bajo el patrón Post-Redirect-Get. |
| **Rol arquitectónico** | Cumple `RN18` y `RNF18` evitando que recargar el navegador reenvíe la simulación y duplique registros. |
| **Diccionario** | Redirección segura que lleva al cliente a consultar su operación sin repetir el envío del formulario. |

---

### Fase 4 — Capa Vista, Estilos y JavaScript Vanilla

**Archivos afectados:**
* `templates/comprar_documento.html` *(nuevo — hereda `base.html`)*
* `static/css/comprar.css` *(nuevo — complementa `static/css/registro.css`)*
* `static/js/comprar_validaciones.js` *(nuevo — validación de comodidad en navegador)*
* `templates/detalle.html` *(adendo mínimo marcado para enlazar el botón «Comprar plantilla» a `url_for('compra.comprar_documento', id_plantilla=plantilla.id)`)*

#### Fragmento clave de `templates/comprar_documento.html`

```html
{% extends "base.html" %}
{% block titulo_pestana %}Resumen de compra — Legalis{% endblock %}

{% block estilos_adicionales %}
<link rel="stylesheet" href="{{ url_for('static', filename='css/registro.css') }}">
<link rel="stylesheet" href="{{ url_for('static', filename='css/comprar.css') }}">
{% endblock %}

{% block contenido %}
<section class="contenedor-formulario">
    <h1 class="titulo-formulario">Resumen de compra</h1>
    <div class="resumen-plantilla">
        <span class="badge-categoria">{{ plantilla.categoria }}</span>
        <span class="etiqueta-version">Versión {{ plantilla.version }}</span>
        <h2 class="nombre-plantilla">{{ plantilla.nombre }}</h2>
        <p class="valor-precio">{{ precio_formateado }}</p>
    </div>

    <form id="form-comprar-documento" method="POST" action="{{ url_for('compra.comprar_documento', id_plantilla=plantilla.id) }}" novalidate>
        <div class="grupo-campo">
            <span class="etiqueta-campo">Seleccione el resultado de la simulación *</span>
            <label class="opcion-simulacion"><input type="radio" name="resultado_simulacion" value="ÉXITO"> ÉXITO</label>
            <label class="opcion-simulacion"><input type="radio" name="resultado_simulacion" value="NO APROBADO"> NO APROBADO</label>
            <label class="opcion-simulacion"><input type="radio" name="resultado_simulacion" value="EXCEPCIÓN DEL SISTEMA"> EXCEPCIÓN DEL SISTEMA</label>
            <span class="error-campo" id="error-resultado"></span>
        </div>
        <button type="submit" class="boton-comprar">Confirmar compra</button>
    </form>
</section>
<script src="{{ url_for('static', filename='js/comprar_validaciones.js') }}"></script>
{% endblock %}
```

#### Documentación en 5 partes — Fase 4 (`templates/comprar_documento.html` y `static/css/comprar.css`)

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `{% extends "base.html" %}` |
| **Comentario técnico** | `{% ... %}`: etiqueta de bloque Jinja2; `extends`: herencia de plantilla; `"base.html"`: plantilla maestra del proyecto. |
| **Función técnica** | Inserta automáticamente el encabezado, la navegación según sesión/rol y el pie de página comunes antes de renderizar el HTML final. |
| **Rol arquitectónico** | Garantiza consistencia visual (`RNF09`) y evita duplicar código HTML en la capa Vista. |
| **Diccionario** | Directiva que reutiliza el marco general de Legalis en una página nueva. |

| Campo | Explicación |
| :--- | :--- |
| **Elemento** | `<link rel="stylesheet" href="{{ url_for('static', filename='css/registro.css') }}">` |
| **Comentario técnico** | `<link rel="stylesheet">`: carga una hoja CSS; `url_for('static', ...)`: genera la ruta pública al archivo `registro.css`. |
| **Función técnica** | Aplica las clases genéricas ya probadas (`.contenedor-formulario`, `.mensaje-exito`, `.mensaje-exception`, `.error-campo`) antes de cargar `comprar.css`. |
| **Rol arquitectónico** | Sigue el patrón arquitectónico oficial de `paleta_colores_y_estilos.md` para vistas de formulario sin duplicar estilos. |
| **Diccionario** | Enlace que hereda los estilos base de formularios y alertas de la plataforma. |

---

### Fase 5 — Verificación y Pruebas de Aceptación

Antes de cerrar el incremento, el aprendiz debe comprobar y evidenciar cada escenario:

* [ ] **Control de acceso (`RN02–RN04`):** Visitante redirige a `/ingreso` conservando `id_plantilla`; Administrador es rechazado por `requiere_rol('CLIENTE')` sin escribir en `compras`; sesión expirada antes de `POST` redirige a `/ingreso` sin registrar (`Paso 3.3`).
* [ ] **Disponibilidad y duplicados (`RN05–RN08`, `RN12–RN15`):** ID inválido/inexistente (`5.1`, `11.1`) e `INACTIVO` (`6.1`, `11.2`) redirigen a `/` con sus mensajes literales; compra previa `'ÉXITO'` bloquea (`7.1`, `12.2`); intentos previos `'NO APROBADO'` o `'EXCEPCIÓN DEL SISTEMA'` permiten reintentar (`7.2`).
* [ ] **Resumen y dominio (`RN09–RN11`):** Solo se muestran los 4 datos oficiales con formato `$ XX.XXX` y `Versión X.Y`; el servidor rechaza valores fuera de las 3 opciones (`10.1`).
* [ ] **Persistencia y redirección (`RN14`, `RN16–RN18`, `RN21`):** Los 3 resultados se guardan en `compras` (`id`, `usuario_id`, `plantilla_id`, `resultado`), se muestra el mensaje literal exacto (`MSJ-FP-01`, `MSJ-FA-11`, `MSJ-FA-12`) y se redirige a `/mis-compras` bajo Post-Redirect-Get.
* [ ] **Alcance y responsividad (`RN19–RN20`, `RNF09`):** No existe descarga `.docx` ni carrito en este módulo; en `<= 768 px` (390 px) no hay desbordamiento horizontal.
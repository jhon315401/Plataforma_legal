# Guía de Implementación por Fases — Caso de Uso: Mis compras (PMV Plataforma Legalis)

Esta guía traduce el mockup **`mis_compras_mockup.html`** y la documentación del incremento (**Matriz de Requisitos**, **Caso de Uso**, **Modelos Conceptual, Lógico y de Clases**, **Diagramas de Actividades y Secuencia**, y **`paleta_colores_y_estilos.md`**) a un plan de implementación por fases completamente alineado con la estructura real de **`app.py`**.

En tu proyecto, los módulos independientes se organizan en **Blueprints** dentro de la carpeta `controllers/` (como `controllers/catalogo.py` con `catalogo_bp` y `controllers/compra.py` con `compra_bp`), y las rutas protegidas reutilizan `requiere_rol('CLIENTE')` desde `auxiliares_controlador.py`. Esta guía respeta ese mismo patrón sin romper la lógica de ningún incremento anterior.

---

## Mapa de Archivos Afectados

| Fase | Archivo del proyecto | Tipo de cambio | Reglas / Requisitos que implementa |
| :--- | :--- | :--- | :--- |
| **Fase 1** | `database/schema.sql` | Adendo (columnas históricas en `compras`) | RN06, RN07, RN08, RN15, RN17 |
| **Fase 2** | `logic/compra.py` | Extensión de la clase `Compra` (solo lectura en Mis compras) | RN06–RN08, RN12, RN15–RN17, RN19 |
| **Fase 3** | `controllers/mis_compras.py` | **Nuevo controlador modular** (`mis_compras_bp`, mismo patrón de `catalogo.py` y `compra.py`) | RN01–RN05, RN09–RN19, `MSJ-FA-01` a `MSJ-FA-11` |
| **Fase 4** | `app.py` | Adendo controlado: registrar `mis_compras_bp`, retirar la ruta reservada `/mis-compras` y agregar retorno en `ingreso()` (Alt 2.1) | RN01, RN02, Alt 2.1, integración con `CU-02` |
| **Fase 5** | `templates/base.html` | Adendo en el menú desplegable de la cuenta (solo rol `CLIENTE`) | RN01, RNF01 |
| **Fase 6** | `templates/mis_compras.html` y `static/css/mis_compras.css` | Nueva vista (reemplazando la vista reservada) y hoja de estilos desde el mockup | RN07–RN14, RNF09–RNF14, `paleta_colores_y_estilos.md` |

> **Reglas de no regresión verificadas contra `app.py` y la documentación:**
> * **`controllers/mis_compras.py`** se conecta en `app.py` con `app.register_blueprint(mis_compras_bp)` y **reemplaza** la ruta reservada `@app.route('/mis-compras')` que hoy existe al final de `app.py` (evitando rutas duplicadas).
> * **Verificación obligatoria en `controllers/compra.py`:** al pasar `/mis-compras` a un Blueprint (`mis_compras_bp`), comprueba si la redirección del Paso 14 (`RN18`) en `controllers/compra.py` usa `url_for('mis_compras')`; si es así, actualízala a `url_for('mis_compras.ver_historial')` (o usa redirección a `/mis-compras`).
> * **`logic/compra.py`** no importa Flask, `session`, `flash` ni lee o envía archivos físicos; conserva intactos sus 4 métodos existentes (`verificar_compra_previa`, `validar_resultado_simulacion`, `tiene_compra_exitosa`, `registrar_compra`).
> * **`logic/usuario.py`**, **`logic/plantilla.py`** y **`auxiliares_controlador.py`** no se modifican.
> * El botón de la barra de filtros es **«Filtrar»** (junto a **«Limpiar filtros»**) y el mensaje **MSJ-FA-06** se conserva intacto: *«No fue posible realizar la búsqueda. Intente nuevamente»*.

---

## Fase 1 — Base de Datos (`database/schema.sql`)

### Objetivo
Asegurar que la tabla `compras` contenga los **7 campos históricos** definidos en `RN07` y `RN08`, admitiendo `NULL` en registros anteriores al adendo, sin borrar ni recrear la base de datos existente (`database/plataforma_legal.db`).

### Código SQLite comentado línea por línea (estilo del proyecto)

```sql
-- ═══════════════════════════════════════════════════════════
-- ARCHIVO:    database/schema.sql (Adendo — Mis compras)
-- FUNCIÓN:    Definición de la tabla compras con los 7 campos históricos
-- PROYECTO:   PMV Plataforma Legalis — SENA ADSO
-- ═══════════════════════════════════════════════════════════

-- ───────────────────────────────────────────────────────────
-- Elemento:           PRAGMA foreign_keys = ON;
-- Comentario técnico: Activa la directiva de configuración de SQLite que exige cumplir las llaves foráneas.
-- Función técnica:    Cuando SQLite ejecuta esta línea, valida que usuario_id y plantilla_id existan en sus tablas padre.
-- Rol arquitectónico: Garantiza la integridad referencial entre compras, usuarios y plantillas en todo el esquema.
-- Diccionario:
--   - PRAGMA: orden especial de configuración propia de SQLite.
--   - foreign_keys: verificación de llaves foráneas (relaciones entre tablas).
-- ───────────────────────────────────────────────────────────
PRAGMA foreign_keys = ON;

-- ───────────────────────────────────────────────────────────
-- Elemento:           CREATE TABLE IF NOT EXISTS compras (...)
-- Comentario técnico: Crea la tabla compras únicamente si todavía no existe en la base de datos.
-- Función técnica:    Al ejecutarse desde inicializar_bd(), prepara la estructura de compras sin destruir datos previos.
-- Rol arquitectónico: Permite evolución incremental de la base de datos sin romper usuarios ni plantillas existentes.
-- Diccionario:
--   - CREATE TABLE: orden SQL para crear una tabla nueva.
--   - IF NOT EXISTS: condición que evita errores si la tabla ya había sido creada.
-- ───────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS compras (
    -- ───────────────────────────────────────────────────────
    -- Elemento:           id INTEGER PRIMARY KEY AUTOINCREMENT
    -- Comentario técnico: Columna entera, llave primaria y con incremento automático.
    -- Función técnica:    Asigna un número entero positivo único y creciente a cada operación de compra.
    -- Rol arquitectónico: Identifica cada registro y sirve como criterio auxiliar de orden (id DESC) cuando fecha_hora es NULL (RN08).
    -- Diccionario:
    --   - PRIMARY KEY: identificador único de cada fila.
    --   - AUTOINCREMENT: numeración automática creciente.
    -- ───────────────────────────────────────────────────────
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    -- ───────────────────────────────────────────────────────
    -- Elemento:           usuario_id INTEGER NOT NULL
    -- Comentario técnico: Columna entera obligatoria que almacena el identificador del cliente.
    -- Función técnica:    Impide guardar una compra sin dueño asociado.
    -- Rol arquitectónico: Permite aislar el historial por session['cliente_id'] y verificar titularidad al descargar (RN05, RN15).
    -- Diccionario:
    --   - NOT NULL: prohíbe dejar el campo vacío.
    -- ───────────────────────────────────────────────────────
    usuario_id INTEGER NOT NULL,

    -- ───────────────────────────────────────────────────────
    -- Elemento:           plantilla_id INTEGER NOT NULL
    -- Comentario técnico: Columna entera obligatoria que guarda el identificador de la plantilla adquirida.
    -- Función técnica:    Vincula la compra con su registro en la tabla plantillas.
    -- Rol arquitectónico: Permite consultar plantillas.archivo_word para localizar el .docx en almacen_privado/plantillas_word/ (RN17).
    -- Diccionario:
    --   - plantilla_id: llave foránea hacia plantillas(id).
    -- ───────────────────────────────────────────────────────
    plantilla_id INTEGER NOT NULL,

    -- ───────────────────────────────────────────────────────
    -- Elemento:           codigo_transaccion, nombre_plantilla, categoria_plantilla, version_plantilla, precio_pagado, fecha_hora y resultado
    -- Comentario técnico: Siete columnas históricas sin NOT NULL (TEXT para textos/fechas e INTEGER para precio_pagado).
    -- Función técnica:    Almacenan la fotografía exacta de la compra y admiten NULL en registros anteriores al adendo.
    -- Rol arquitectónico: Garantizan inmutabilidad histórica (RN07): ante NULL se muestra «No registrado» sin consultar datos vigentes de plantillas.
    -- Diccionario:
    --   - NULL: ausencia de valor registrado en una columna.
    --   - desnormalización histórica: guardar copias de datos de otra tabla para que no cambien si el catálogo se edita después.
    -- ───────────────────────────────────────────────────────
    codigo_transaccion TEXT,
    nombre_plantilla TEXT,
    categoria_plantilla TEXT,
    version_plantilla TEXT,
    precio_pagado INTEGER,
    fecha_hora TEXT,
    resultado TEXT,

    -- ───────────────────────────────────────────────────────
    -- Elemento:           FOREIGN KEY (usuario_id) REFERENCES usuarios(id) y FOREIGN KEY (plantilla_id) REFERENCES plantillas(id)
    -- Comentario técnico: Restricciones referenciales hacia las llaves primarias de usuarios y plantillas sin borrado en cascada.
    -- Función técnica:    SQLite rechaza cualquier inserción o actualización que apunte a un usuario o plantilla inexistente.
    -- Rol arquitectónico: Materializa las relaciones lógicas 1 : 0..* definidas en el Modelo Lógico.
    -- Diccionario:
    --   - FOREIGN KEY: columna que referencia la llave primaria de otra tabla.
    --   - REFERENCES: indica la tabla y columna destino de la relación.
    -- ───────────────────────────────────────────────────────
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    FOREIGN KEY (plantilla_id) REFERENCES plantillas(id)
);
```

> **Nota sobre bases de datos locales preexistentes:** si `database/plataforma_legal.db` ya contiene una tabla `compras` creada en un incremento previo sin alguna de las 7 columnas históricas, `CREATE TABLE IF NOT EXISTS` no agrega columnas nuevas. En ese caso, en `database/conexion.py` (dentro de `inicializar_bd()`) verifica `PRAGMA table_info(compras)` y ejecuta `ALTER TABLE compras ADD COLUMN ...` únicamente para las columnas que falten, preservando intactos los registros existentes.

---

## Fase 2 — Capa Modelo (`logic/compra.py`)

### Objetivo
Agregar a la clase `Compra` los métodos de **solo lectura** de *Mis compras* sin modificar los 4 métodos ya existentes de *Comprar Documento* ni romper la separación MVC (`logic/compra.py` no importa Flask, `session`, `flash` ni accede al sistema de archivos).

### Código Python comentado línea por línea (estilo del proyecto)

```python
# ═══════════════════════════════════════════════════════════
# ADENDO EN ARCHIVO: logic/compra.py
# FUNCIÓN:           Métodos de consulta, filtrado histórico y validación de descarga (Mis compras)
# PROYECTO:          PMV Plataforma Legalis — SENA ADSO
# ═══════════════════════════════════════════════════════════
# Nota: Conservar sin cambios los métodos existentes de Comprar Documento:
#   - verificar_compra_previa(usuario_id, plantilla_id)
#   - validar_resultado_simulacion(resultado)
#   - tiene_compra_exitosa(usuario_id, plantilla_id)
#   - registrar_compra(usuario_id, plantilla_id, resultado)

# >>> INICIO ADENDO INCREMENTO MIS COMPRAS — Constantes y métodos de solo lectura

    # ───────────────────────────────────────────────────────
    # Elemento:           CATEGORIAS_VALIDAS, RESULTADOS_PERMITIDOS y VALOR_NO_REGISTRADO
    # Comentario técnico: Tuplas inmutables con las 6 categorías oficiales, los 3 resultados oficiales y el texto de respaldo ante NULL.
    # Función técnica:    Definen en el servidor las listas cerradas usadas para validar filtros y formatear campos históricos faltantes.
    # Rol arquitectónico: Constantes de dominio de la clase Compra (RN06, RN07, RN10, RN12, RNF12).
    # Diccionario:
    #   - tupla: colección ordenada entre paréntesis que no puede modificarse en ejecución.
    #   - lista cerrada: conjunto fijo de opciones oficiales aceptadas por el servidor.
    # ───────────────────────────────────────────────────────
    CATEGORIAS_VALIDAS = (
        'Salud',
        'Educación',
        'Laboral',
        'Pensión',
        'Derecho de petición',
        'Habeas data',
    )
    RESULTADO_EXITO = 'ÉXITO'
    RESULTADO_NO_APROBADO = 'NO APROBADO'
    RESULTADO_EXCEPCION = 'EXCEPCIÓN DEL SISTEMA'
    RESULTADOS_PERMITIDOS = (
        RESULTADO_EXITO,
        RESULTADO_NO_APROBADO,
        RESULTADO_EXCEPCION,
    )
    VALOR_NO_REGISTRADO = 'No registrado'

    # ───────────────────────────────────────────────────────
    # Elemento:           Códigos de retorno (ID_INVALIDO, NO_AUTORIZADA, NO_EXITOSA, ERROR_BD)
    # Comentario técnico: Constantes de texto que identifican de forma exacta el resultado de las validaciones en base de datos.
    # Función técnica:    Permiten que el Controlador decida qué mensaje MSJ-FA mostrar sin que el Modelo genere mensajes flash ni HTML.
    # Rol arquitectónico: Convención de retorno Tipo C entre Modelo y Controlador (AGENTS.md).
    # Diccionario:
    #   - código de retorno: etiqueta corta que comunica un estado exacto entre capas.
    # ───────────────────────────────────────────────────────
    ID_INVALIDO = 'ID_INVALIDO'
    NO_AUTORIZADA = 'NO_AUTORIZADA'
    NO_EXITOSA = 'NO_EXITOSA'
    ERROR_BD = 'ERROR_BD'

    # ───────────────────────────────────────────────────────
    # Elemento:           @classmethod def normalizar_filtros(cls, nombre='', categoria='Todas', resultado='Todos')
    # Comentario técnico: Método de clase que limpia espacios extremos del nombre y valida categoría y resultado contra las listas oficiales.
    # Función técnica:    Aplica strip() al nombre y convierte cualquier categoría o resultado fuera de lista en «Todas» o «Todos».
    # Rol arquitectónico: Validación en servidor de criterios de filtrado (RN12, RNF12).
    # Diccionario:
    #   - @classmethod: decorador que permite llamar al método desde la clase (Compra.normalizar_filtros) sin crear un objeto.
    #   - strip(): elimina espacios al inicio y al final de un texto.
    # ───────────────────────────────────────────────────────
    @classmethod
    def normalizar_filtros(cls, nombre='', categoria='Todas', resultado='Todos'):
        nombre_limpio = str(nombre or '').strip()
        categoria_valida = categoria if categoria in cls.CATEGORIAS_VALIDAS else 'Todas'
        resultado_valido = resultado if resultado in cls.RESULTADOS_PERMITIDOS else 'Todos'
        return {
            'nombre': nombre_limpio,
            'categoria': categoria_valida,
            'resultado': resultado_valido,
        }

    # ───────────────────────────────────────────────────────
    # Elemento:           @classmethod def formatear_registro_historico(cls, fila)
    # Comentario técnico: Método de clase que transforma una fila de la tabla compras en un diccionario con los 7 campos históricos formateados.
    # Función técnica:    Formatea versión como «Versión X.Y», precio como «$ XX.XXX» y reemplaza únicamente los valores NULL por «No registrado».
    # Rol arquitectónico: Protege la inmutabilidad histórica (RN07, paso 5.1) sin consultar datos actuales de plantillas.
    # Diccionario:
    #   - diccionario: estructura clave-valor que la Vista lee por nombre de campo.
    #   - puede_descargar: booleano que es True únicamente cuando resultado es exactamente 'ÉXITO' (RN13).
    # ───────────────────────────────────────────────────────
    @classmethod
    def formatear_registro_historico(cls, fila):
        version_raw = fila['version_plantilla']
        if version_raw is None or str(version_raw).strip() == '':
            version_fmt = cls.VALOR_NO_REGISTRADO
        elif str(version_raw).startswith('Versión '):
            version_fmt = str(version_raw)
        else:
            version_fmt = f'Versión {version_raw}'

        precio_raw = fila['precio_pagado']
        if precio_raw is None:
            precio_fmt = cls.VALOR_NO_REGISTRADO
        else:
            precio_fmt = f'$ {int(precio_raw):,}'.replace(',', '.')

        codigo_raw = fila['codigo_transaccion']
        nombre_raw = fila['nombre_plantilla']
        categoria_raw = fila['categoria_plantilla']
        fecha_raw = fila['fecha_hora']
        resultado_raw = fila['resultado']

        return {
            'id': fila['id'],
            'codigo_transaccion': codigo_raw if codigo_raw else cls.VALOR_NO_REGISTRADO,
            'nombre_plantilla': nombre_raw if nombre_raw else cls.VALOR_NO_REGISTRADO,
            'categoria_plantilla': categoria_raw if categoria_raw else cls.VALOR_NO_REGISTRADO,
            'version_plantilla': version_fmt,
            'precio_pagado': precio_fmt,
            'fecha_hora': fecha_raw if fecha_raw else cls.VALOR_NO_REGISTRADO,
            'resultado': resultado_raw if resultado_raw else cls.VALOR_NO_REGISTRADO,
            'puede_descargar': (resultado_raw == cls.RESULTADO_EXITO),
        }

    # ───────────────────────────────────────────────────────
    # Elemento:           @classmethod def listar_por_cliente(cls, usuario_id, nombre='', categoria='Todas', resultado='Todos')
    # Comentario técnico: Método de clase que consulta en SQLite los registros propios del cliente con filtros combinados (AND) y orden descendente.
    # Función técnica:    Aplica usuario_id = ?, LIKE ? en nombre_plantilla (coherente con RN20 de CU-04), igualdad exacta en categoría/resultado y ORDER BY (fecha_hora IS NULL) ASC, fecha_hora DESC, id DESC.
    # Rol arquitectónico: Núcleo de consulta de las Actividades 2 y 3 (RF06, RF07, RF08, RF12, EXC01).
    # Diccionario:
    #   - consulta parametrizada (?): sustituye valores de forma segura para evitar inyección SQL.
    #   - (fecha_hora IS NULL) ASC: coloca primero las filas con fecha (0) y al final las filas sin fecha (1) ordenadas por id DESC (RN08).
    # ───────────────────────────────────────────────────────
    @classmethod
    def listar_por_cliente(cls, usuario_id, nombre='', categoria='Todas', resultado='Todos'):
        filtros = cls.normalizar_filtros(nombre, categoria, resultado)
        condiciones = ['usuario_id = ?']
        parametros = [usuario_id]

        if filtros['nombre']:
            condiciones.append('nombre_plantilla LIKE ?')
            parametros.append(f"%{filtros['nombre']}%")

        if filtros['categoria'] != 'Todas':
            condiciones.append('categoria_plantilla = ?')
            parametros.append(filtros['categoria'])

        if filtros['resultado'] != 'Todos':
            condiciones.append('resultado = ?')
            parametros.append(filtros['resultado'])

        clausula_where = ' AND '.join(condiciones)
        consulta = f'''
            SELECT id, codigo_transaccion, nombre_plantilla, categoria_plantilla,
                   version_plantilla, precio_pagado, fecha_hora, resultado
            FROM compras
            WHERE {clausula_where}
            ORDER BY (fecha_hora IS NULL) ASC, fecha_hora DESC, id DESC
        '''

        conexion = None
        try:
            conexion = obtener_conexion()
            filas = conexion.execute(consulta, parametros).fetchall()
            registros = [cls.formatear_registro_historico(fila) for fila in filas]
            return True, registros
        except Exception:
            return False, cls.ERROR_BD
        finally:
            if conexion is not None:
                conexion.close()

    # ───────────────────────────────────────────────────────
    # Elemento:           @classmethod def validar_id_compra(cls, id_compra)
    # Comentario técnico: Comprueba que el identificador recibido sea un texto numérico o entero estrictamente mayor que cero.
    # Función técnica:    Rechaza valores vacíos, letras, negativos o cero antes de tocar la base de datos.
    # Rol arquitectónico: Primera validación de entrada para descargas (Paso 14, RN15, RF15).
    # Diccionario:
    #   - isdigit(): verifica que una cadena contenga solo dígitos 0–9 sin signos ni espacios.
    # ───────────────────────────────────────────────────────
    @classmethod
    def validar_id_compra(cls, id_compra):
        texto = str(id_compra or '').strip()
        if not texto.isdigit():
            return False, cls.ID_INVALIDO
        valor = int(texto)
        if valor <= 0:
            return False, cls.ID_INVALIDO
        return True, valor

    # ───────────────────────────────────────────────────────
    # Elemento:           @classmethod def obtener_compra_para_descarga(cls, id_compra, usuario_id)
    # Comentario técnico: Valida ID entero positivo, titularidad (usuario_id), resultado exacto ÉXITO y consulta plantillas.archivo_word vía compras.plantilla_id.
    # Función técnica:    Autoriza o rechaza la descarga sin exigir que plantillas.estado sea ACTIVO (RN17 / RN20 de Comprar Documento) y sin leer archivos físicos.
    # Rol arquitectónico: Control de acceso a objetos (IDOR) y autorización en servidor (Pasos 14–16, RF15–RF17, RNF15–RNF17).
    # Diccionario:
    #   - INNER JOIN: une cada fila de compras con su plantilla correspondiente mediante compras.plantilla_id = plantillas.id.
    #   - titularidad: comprobación de que el registro pertenece al cliente dueño de la sesión activa.
    # ───────────────────────────────────────────────────────
    @classmethod
    def obtener_compra_para_descarga(cls, id_compra, usuario_id):
        es_valido, id_entero = cls.validar_id_compra(id_compra)
        if not es_valido:
            return False, cls.ID_INVALIDO

        consulta = '''
            SELECT c.id, c.usuario_id, c.resultado, c.nombre_plantilla, p.archivo_word
            FROM compras c
            INNER JOIN plantillas p ON p.id = c.plantilla_id
            WHERE c.id = ? AND c.usuario_id = ?
        '''

        conexion = None
        try:
            conexion = obtener_conexion()
            fila = conexion.execute(consulta, (id_entero, usuario_id)).fetchone()
            if fila is None:
                return False, cls.NO_AUTORIZADA
            if fila['resultado'] != cls.RESULTADO_EXITO:
                return False, cls.NO_EXITOSA
            return True, {
                'id': fila['id'],
                'nombre_plantilla': fila['nombre_plantilla'],
                'archivo_word': fila['archivo_word'],
            }
        except Exception:
            return False, cls.ERROR_BD
        finally:
            if conexion is not None:
                conexion.close()

# <<< FIN ADENDO INCREMENTO MIS COMPRAS
```

---

## Fase 3 — Nuevo Controlador Modular (`controllers/mis_compras.py`)

### Objetivo
Crear un controlador independiente con **Blueprint** (`mis_compras_bp`) siguiendo exactamente el mismo patrón de `controllers/catalogo.py` y `controllers/compra.py`. Reutiliza `requiere_rol('CLIENTE')` desde `auxiliares_controlador.py` en **cada solicitud HTTP** (consulta inicial, búsqueda filtrada y descarga) y gestiona el envío seguro del `.docx` desde `almacen_privado/plantillas_word/` sin exponer rutas internas.

### Código Python comentado línea por línea (estilo del proyecto)

```python
# ═══════════════════════════════════════════════════════════
# ARCHIVO:    controllers/mis_compras.py
# FUNCIÓN:    Controlador modular (Blueprint) del Caso de Uso: Mis compras
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.0
# ═══════════════════════════════════════════════════════════
#
# ¿Qué hace este archivo?
# Atiende las solicitudes HTTP del módulo «Mis compras»:
#   1. GET /mis-compras                        -> consulta inicial y filtrado combinado.
#   2. GET /mis-compras/descargar/<id_texto>   -> descarga segura e ilimitada del archivo .docx.
# No contiene consultas SQL (delegadas a logic/compra.py) ni modifica otros módulos.
# ═══════════════════════════════════════════════════════════

# ───────────────────────────────────────────────────────────
# Elemento:           import os
# Comentario técnico: Importa el módulo estándar del sistema operativo para manipular nombres y rutas de archivos de forma segura.
# Función técnica:    Permite comprobar con os.path.isfile() si el archivo Word existe y extraer solo el nombre base con os.path.basename().
# Rol arquitectónico: Utilidad de verificación de archivos en la capa Controlador (el Modelo no toca el disco).
# Diccionario:
#   - os.path.basename(): extrae únicamente el nombre del archivo, evitando recorridos de carpetas (path traversal).
#   - os.path.isfile(): devuelve True solo si el archivo existe físicamente en disco.
# ───────────────────────────────────────────────────────────
import os

# ───────────────────────────────────────────────────────────
# Elemento:           from flask import Blueprint, flash, redirect, render_template, request, send_from_directory, session, url_for
# Comentario técnico: Trae las herramientas de Flask necesarias para crear el Blueprint, leer la sesión/filtros y enviar archivos descargables.
# Función técnica:    Construye las respuestas HTTP del módulo (vistas HTML, redirecciones, mensajes flash y descarga adjunta).
# Rol arquitectónico: Dependencias web de la capa Controlador.
# Diccionario:
#   - Blueprint: grupo de rutas definido en un archivo aparte que luego se registra en app.py.
#   - send_from_directory: envía un archivo de una carpeta controlada como adjunto descargable sin revelar rutas internas.
# ───────────────────────────────────────────────────────────
from flask import (  # type: ignore
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    send_from_directory,
    session,
    url_for,
)

# ───────────────────────────────────────────────────────────
# Elemento:           from auxiliares_controlador import requiere_rol
# Comentario técnico: Importa el portero oficial de sesión y rol ya existente en el proyecto Legalis.
# Función técnica:    Verifica en el servidor que exista sesión activa y que el rol sea exactamente CLIENTE.
# Rol arquitectónico: Reutilización del control de acceso central del proyecto (RN02, RN03, RN04).
# Diccionario:
#   - requiere_rol('CLIENTE'): función de auxiliares_controlador.py que devuelve una redirección si no autoriza, o None si aprueba.
# ───────────────────────────────────────────────────────────
from auxiliares_controlador import requiere_rol

# ───────────────────────────────────────────────────────────
# Elemento:           from logic.compra import Compra
# Comentario técnico: Importa la clase Compra de la capa Modelo.
# Función técnica:    Delegar la normalización de filtros, la consulta histórica en compras y la validación de titularidad/resultado.
# Rol arquitectónico: Conexión Controlador -> Modelo (arquitectura MVC).
# Diccionario:
#   - Compra: clase del archivo logic/compra.py.
# ───────────────────────────────────────────────────────────
from logic.compra import Compra

# ───────────────────────────────────────────────────────────
# Elemento:           RUTA_PRIVADA_WORD = os.path.join('almacen_privado', 'plantillas_word')
# Comentario técnico: Define la ruta del almacenamiento privado de archivos Word (.docx).
# Función técnica:    Indica al Controlador dónde buscar el archivo .docx verificado (nota: si database/config.py ya exporta esta constante, impórtela desde allí).
# Rol arquitectónico: Protección y confidencialidad del almacenamiento privado (RN17, RNF17).
# Diccionario:
#   - almacenamiento privado: carpeta fuera de static/ inaccesible directamente desde el navegador.
# ───────────────────────────────────────────────────────────
RUTA_PRIVADA_WORD = os.path.join('almacen_privado', 'plantillas_word')

# ───────────────────────────────────────────────────────────
# Elemento:           mis_compras_bp = Blueprint('mis_compras', __name__)
# Comentario técnico: Crea el Blueprint del módulo bajo el nombre interno 'mis_compras'.
# Función técnica:    Agrupa las rutas de historial y descarga para conectarlas en app.py con app.register_blueprint(mis_compras_bp).
# Rol arquitectónico: Modularización del Controlador al nivel de catalogo_bp y compra_bp.
# Diccionario:
#   - endpoint con Blueprint: se referencia en url_for() como 'mis_compras.<nombre_funcion>'.
# ───────────────────────────────────────────────────────────
mis_compras_bp = Blueprint('mis_compras', __name__)


# ───────────────────────────────────────────────────────────
# Elemento:           def _validar_sesion_y_rol_cliente(es_accion_posterior=False)
# Comentario técnico: Función auxiliar interna que prepara el manejo de Alt 2.1, Alt 2.2 (MSJ-FA-01) y Alt 2.3 (MSJ-FA-02) y ejecuta requiere_rol('CLIENTE').
# Función técnica:    Conserva /mis-compras en sesión para visitantes en consulta inicial, avisa MSJ-FA-02 si la sesión expiró antes de filtrar/descargar, avisa MSJ-FA-01 si el rol es distinto de CLIENTE y delega siempre la autorización final a requiere_rol('CLIENTE').
# Rol arquitectónico: Validación independiente en cada solicitud HTTP del módulo sin alterar auxiliares_controlador.py (RN02–RN04, RNF02–RNF04).
# Diccionario:
#   - es_accion_posterior: True cuando la solicitud corresponde a filtrar o descargar; False en la consulta inicial.
#   - destino_mis_compras: clave temporal en sesión que lee ingreso() en app.py para retornar a /mis-compras (Alt 2.1).
# ───────────────────────────────────────────────────────────
def _validar_sesion_y_rol_cliente(es_accion_posterior=False):
    if not session.get('cliente_id'):
        if es_accion_posterior:
            # Alt 2.3 (MSJ-FA-02): sesión expirada o cerrada antes de filtrar o descargar.
            flash('Su sesión ha expirado o fue cerrada. Inicie sesión nuevamente para continuar.', 'excepcion')
        else:
            # Alt 2.1: conserva el destino /mis-compras en sesión antes de ir a /ingreso (CU-02).
            session['destino_mis_compras'] = '/mis-compras'
    elif session.get('rol') != 'CLIENTE':
        # Alt 2.2 (MSJ-FA-01): rol ADMINISTRADOR u otro distinto de CLIENTE.
        session.pop('destino_mis_compras', None)
        flash('No tiene autorización para acceder a «Mis compras».', 'excepcion')

    redireccion = requiere_rol('CLIENTE')
    if redireccion is not None:
        return redireccion
    return None


# ───────────────────────────────────────────────────────────
# Elemento:           @mis_compras_bp.route('/mis-compras', methods=['GET']) y def ver_historial()
# Comentario técnico: Atiende la carga inicial del historial y la consulta filtrada al pulsar «Filtrar» o «Limpiar filtros».
# Función técnica:    Revalida sesión/rol en servidor, lee session['cliente_id'], consulta Compra.listar_por_cliente() y renderiza mis_compras.html dentro de base.html.
# Rol arquitectónico: Controlador de las Actividades 1, 2 y 3 (Pasos 1–12, Alt 2.1–2.3, Alt 4.1–4.2, Alt 10.1–12.1).
# Diccionario:
#   - request.args: parámetros enviados en la URL por un formulario GET (?nombre=...&categoria=...&resultado=...).
#   - es_busqueda: booleano que distingue la consulta inicial (Alt 4.1 / Alt 4.2) de una consulta filtrada (Alt 11.1 / Alt 11.2).
# ───────────────────────────────────────────────────────────
@mis_compras_bp.route('/mis-compras', methods=['GET'])
def ver_historial():
    es_busqueda = any(k in request.args for k in ('nombre', 'categoria', 'resultado'))

    redireccion = _validar_sesion_y_rol_cliente(es_accion_posterior=es_busqueda)
    if redireccion is not None:
        return redireccion

    # Paso 3 (RN05): el identificador del cliente se obtiene exclusivamente desde la sesión del servidor.
    cliente_id = session['cliente_id']

    nombre = request.args.get('nombre', '')
    categoria = request.args.get('categoria', 'Todas')
    resultado = request.args.get('resultado', 'Todos')
    filtros = Compra.normalizar_filtros(nombre, categoria, resultado)

    # Pasos 4–6 y 11–12: consulta en la tabla compras a través del Modelo.
    ok, respuesta = Compra.listar_por_cliente(
        cliente_id,
        nombre=filtros['nombre'],
        categoria=filtros['categoria'],
        resultado=filtros['resultado'],
    )

    if not ok:
        if es_busqueda:
            # Alt 11.2 (MSJ-FA-06 / EXC01): texto literal conservado sin cambios.
            flash('No fue posible realizar la búsqueda. Intente nuevamente', 'excepcion')
        else:
            # Alt 4.2 (MSJ-FA-04 / EXC01): no presenta información incompleta como historial definitivo.
            flash('No fue posible consultar su historial de compras. Intente nuevamente', 'excepcion')

        return render_template(
            'mis_compras.html',
            compras=[],
            filtros=filtros,
            categorias=Compra.CATEGORIAS_VALIDAS,
            resultados=Compra.RESULTADOS_PERMITIDOS,
            error_consulta=True,
            es_busqueda=es_busqueda,
        )

    return render_template(
        'mis_compras.html',
        compras=respuesta,
        filtros=filtros,
        categorias=Compra.CATEGORIAS_VALIDAS,
        resultados=Compra.RESULTADOS_PERMITIDOS,
        error_consulta=False,
        es_busqueda=es_busqueda,
    )


# ───────────────────────────────────────────────────────────
# Elemento:           @mis_compras_bp.route('/mis-compras/descargar/<id_texto>', methods=['GET']) y def descargar_documento(id_texto)
# Comentario técnico: Atiende la descarga segura de un documento Word (.docx) de una adquisición exitosa del cliente autenticado.
# Función técnica:    Revalida sesión/rol (Alt 2.3), verifica ID/titularidad (Alt 14.1) y resultado ÉXITO (Alt 15.1) en el Modelo, comprueba el archivo en almacen_privado/plantillas_word/ (Alt 16.1–16.3) y lo envía como adjunto sin alterar la tabla compras (Alt 17.1, RN18–RN19).
# Rol arquitectónico: Controlador de la Actividad 4 (Pasos 13–19, RF14–RF19, EXC02, EXC03).
# Diccionario:
#   - id_texto: identificador de compra recibido como texto en la URL para validarlo sin excepciones de tipo.
#   - as_attachment=True: indica al navegador que descargue el archivo en lugar de intentar abrirlo en línea.
# ───────────────────────────────────────────────────────────
@mis_compras_bp.route('/mis-compras/descargar/<id_texto>', methods=['GET'])
def descargar_documento(id_texto):
    redireccion = _validar_sesion_y_rol_cliente(es_accion_posterior=True)
    if redireccion is not None:
        return redireccion

    cliente_id = session['cliente_id']
    ok, datos = Compra.obtener_compra_para_descarga(id_texto, cliente_id)

    if not ok:
        if datos in (Compra.ID_INVALIDO, Compra.NO_AUTORIZADA):
            # Alt 14.1 (MSJ-FA-07): ID inválido, inexistente o perteneciente a otro usuario.
            flash('La solicitud de descarga fue rechazada porque la compra no es válida o no pertenece a su cuenta.', 'excepcion')
        elif datos == Compra.NO_EXITOSA:
            # Alt 15.1 (MSJ-FA-08): resultado distinto de ÉXITO (incluso mediante acceso directo por URL).
            flash('La descarga está habilitada únicamente para compras con resultado ÉXITO.', 'excepcion')
        else:
            # Alt 16.2 (MSJ-FA-10): error técnico al localizar o preparar el archivo sin detalles internos.
            flash('No fue posible preparar el documento para su descarga. Intente nuevamente', 'excepcion')
        return redirect(url_for('mis_compras.ver_historial'))

    try:
        nombre_archivo = os.path.basename(str(datos.get('archivo_word') or ''))
        ruta_archivo = os.path.join(RUTA_PRIVADA_WORD, nombre_archivo)
        if not nombre_archivo or not os.path.isfile(ruta_archivo):
            # Alt 16.1 (MSJ-FA-09 / EXC02): archivo inexistente en el almacenamiento privado.
            flash('El documento no está disponible para descarga. Comuníquese con soporte', 'excepcion')
            return redirect(url_for('mis_compras.ver_historial'))
    except Exception:
        # Alt 16.2 (MSJ-FA-10 / EXC02): error técnico al localizar o preparar sin exponer rutas internas.
        flash('No fue posible preparar el documento para su descarga. Intente nuevamente', 'excepcion')
        return redirect(url_for('mis_compras.ver_historial'))

    try:
        # Paso 17 (RN18): envía el .docx como adjunto descargable sin registrar nuevas compras ni limitar descargas.
        return send_from_directory(
            RUTA_PRIVADA_WORD,
            nombre_archivo,
            as_attachment=True,
        )
    except Exception:
        # Alt 17.1 (MSJ-FA-11 / EXC03): permite reintentar desde el mismo registro sin alterar la tabla compras.
        flash('No fue posible completar la descarga. Intente nuevamente', 'excepcion')
        return redirect(url_for('mis_compras.ver_historial'))
```

---

## Fase 4 — Adendos Mínimos en `app.py` (y Verificación de Enlace en `controllers/compra.py`)

### Objetivo
Conectar el Blueprint `mis_compras_bp` en `app.py` justo debajo de `catalogo_bp` y `compra_bp`, retirar la ruta reservada `@app.route('/mis-compras')` al final de `app.py` y añadir el retorno post-ingreso para **Alt 2.1** dentro de `ingreso()`.

### Cambio 4.1 — Registrar `mis_compras_bp` debajo de `compra_bp` en `app.py`

```python
# >>> INICIO ADENDO INCREMENTO MIS COMPRAS — Registro del Blueprint mis_compras_bp
# ───────────────────────────────────────────────────────────
# Elemento:           from controllers.mis_compras import mis_compras_bp y app.register_blueprint(mis_compras_bp)
# Comentario técnico: Importa el Blueprint del módulo Mis compras y lo conecta a la aplicación principal Flask.
# Función técnica:    Activa las rutas /mis-compras y /mis-compras/descargar/<id_texto> después de inicializar la base de datos.
# Rol arquitectónico: Conecta app.py con el Controlador modular controllers/mis_compras.py (mismo patrón que catalogo_bp y compra_bp).
# Diccionario:
#   - register_blueprint: método de Flask que incorpora las rutas de un Blueprint a la aplicación.
# ───────────────────────────────────────────────────────────
from controllers.mis_compras import mis_compras_bp
app.register_blueprint(mis_compras_bp)
# <<< FIN ADENDO INCREMENTO MIS COMPRAS
```

### Cambio 4.2 — Agregar retorno automático a `/mis-compras` dentro de `ingreso()` en `app.py` (Alt 2.1)

Ubicar este bloque inmediatamente después del adendo de `plantilla_pendiente_compra` (antes de `return redirect(url_for('inicio'))`):

```python
        # >>> INICIO ADENDO INCREMENTO MIS COMPRAS — Retorno automático desde CU-02 (Alt 2.1, RN02)
        # ───────────────────────────────────────────────────────────
        # Elemento:           destino_mis_compras = session.pop('destino_mis_compras', None)
        # Comentario técnico: Extrae y borra de la sesión el destino /mis-compras; si existe y el usuario autenticado tiene rol CLIENTE, lo redirige al historial.
        # Función técnica:    Cumple el flujo alterno 2.1: un visitante que intentó entrar a /mis-compras retorna automáticamente tras iniciar sesión como CLIENTE; si ingresa como ADMINISTRADOR, se descarta y continúa a «/».
        # Rol arquitectónico: Integración controlada entre Iniciar Sesión (CU-02) y el módulo Mis compras.
        # Diccionario:
        #   - session.pop(clave, None): lee el valor guardado en sesión y lo elimina inmediatamente para no repetir redirecciones.
        # ───────────────────────────────────────────────────────────
        destino_mis_compras = session.pop('destino_mis_compras', None)
        if destino_mis_compras and usuario.rol == 'CLIENTE':
            return redirect(url_for('mis_compras.ver_historial'))
        # <<< FIN ADENDO INCREMENTO MIS COMPRAS
```

### Cambio 4.3 — Retirar la ruta reservada `@app.route('/mis-compras')` al final de `app.py`

Eliminar el bloque provisional `# >>> INICIO ADENDO INCREMENTO COMPRAR DOCUMENTO — Ruta reservada /mis-compras (RN18, RN19)` que se encuentra antes de `if __name__ == '__main__':`, ya que esa URL ahora es atendida por `controllers/mis_compras.py`.

> **Verificación en `controllers/compra.py` (Paso 14, RN18):**
> Revisa cómo redirige `controllers/compra.py` hacia `/mis-compras` al terminar una compra:
> * Si usa `redirect('/mis-compras')`, sigue funcionando sin cambios.
> * Si usa `redirect(url_for('mis_compras'))`, cámbialo a `redirect(url_for('mis_compras.ver_historial'))` para apuntar al endpoint del nuevo Blueprint.

---

## Fase 5 — Plantilla Base (`templates/base.html`)

### Objetivo
Incorporar el enlace **«Mis compras»** en el menú desplegable de la cuenta únicamente cuando el usuario tiene sesión activa con rol `CLIENTE` (`RN01`, `RNF01`), sin alterar las opciones de visitante ni de `ADMINISTRADOR`.

### Código Jinja2/HTML comentado línea por línea

```html
{# ───────────────────────────────────────────────────────────
   Elemento:           {% if session.get('rol') == 'CLIENTE' %} ... {% endif %}
   Comentario técnico: Condicional Jinja2 evaluado en el servidor dentro del menú desplegable de cuenta (.menu-desplegable).
   Función técnica:    Renderiza el enlace «Mis compras» únicamente cuando la sesión activa pertenece al rol CLIENTE.
   Rol arquitectónico: Cumple mínima exposición (RN01, RNF01): el enlace no existe en el HTML para ADMINISTRADOR ni visitantes.
   Diccionario:
     - url_for('mis_compras.ver_historial'): calcula la URL /mis-compras desde el Blueprint mis_compras_bp.
     - enlace-menu-desplegable: clase CSS oficial de base.css para las opciones del menú de usuario.
   ─────────────────────────────────────────────────────────── #}
{% if session.get('rol') == 'CLIENTE' %}
    <a href="{{ url_for('mis_compras.ver_historial') }}" class="enlace-menu-desplegable">Mis compras</a>
{% endif %}
```

---

## Fase 6 — Vista y Estilos (`templates/mis_compras.html` y `static/css/mis_compras.css`)

### Objetivo
Trasladar el mockup **`mis_compras_mockup.html`** a la vista oficial de producción heredando `base.html`, aplicando la paleta oficial (`paleta_colores_y_estilos.md`), el botón **«Filtrar»** y **«Limpiar filtros»**, los 7 campos históricos y el diseño responsivo en `@media (max-width: 768px)`.

### Código Jinja2/HTML (`templates/mis_compras.html`) comentado línea por línea

```html
{# ═══════════════════════════════════════════════════════════
   ARCHIVO:    templates/mis_compras.html
   FUNCIÓN:    Vista del historial de compras, filtros combinados y descarga (.docx)
   PROYECTO:   PMV Plataforma Legalis — SENA ADSO
   ═══════════════════════════════════════════════════════════ #}

{# ───────────────────────────────────────────────────────────
   Elemento:           {% extends "base.html" %}
   Comentario técnico: Hereda la estructura maestra de Legalis (encabezado, menú desplegable, mensajes flash y pie de página).
   Función técnica:    Inserta la vista «Mis compras» dentro de la plantilla común del proyecto sin duplicar HTML.
   Rol arquitectónico: Cumple RN09 y RNF09 (consistencia visual y comunicativa).
   Diccionario:
     - extends: instrucción de Jinja2 que toma otra plantilla como base.
   ─────────────────────────────────────────────────────────── #}
{% extends "base.html" %}

{# ───────────────────────────────────────────────────────────
   Elemento:           {% block estilos_adicionales %} (registro.css + mis_compras.css)
   Comentario técnico: Enlaza primero registro.css (reutilizando .input-campo, .etiqueta-campo y alertas) y luego mis_compras.css.
   Función técnica:    Aplica el patrón arquitectónico definido en paleta_colores_y_estilos.md sin duplicar reglas CSS.
   Rol arquitectónico: Reutilización de estilos del sistema de diseño de Legalis.
   Diccionario:
     - static: carpeta de Flask donde residen archivos CSS, JS e imágenes públicas.
   ─────────────────────────────────────────────────────────── #}
{% block estilos_adicionales %}
    <link rel="stylesheet" href="{{ url_for('static', filename='css/registro.css') }}">
    <link rel="stylesheet" href="{{ url_for('static', filename='css/mis_compras.css') }}">
{% endblock %}

{% block contenido %}
<section class="contenedor-mis-compras">
    <div class="encabezado-vista">
        <h1 class="titulo-vista">Mis compras</h1>
        <p class="subtitulo-vista">Consulte su historial de adquisiciones y descargue sus documentos Word (.docx) de compras exitosas.</p>
    </div>

    {# Si ocurrió error técnico en la consulta (Alt 4.2 / Alt 11.2), el mensaje flash ya se muestra arriba y no se dibujan datos incompletos #}
    {% if not error_consulta %}

        {# ───────────────────────────────────────────────────
           Elemento:           {% if not compras and not es_busqueda %}
           Comentario técnico: Evalúa si el cliente no tiene ningún registro en compras durante la consulta inicial.
           Función técnica:    Presenta el mensaje MSJ-FA-03 y el enlace para regresar a la tienda (Alt 4.1, RN06).
           Rol arquitectónico: Manejo explícito del estado vacío inicial sin mostrar tabla vacía.
           Diccionario:
             - es_busqueda: indicador booleano enviado desde controllers/mis_compras.py.
           ─────────────────────────────────────────────────── #}
        {% if not compras and not es_busqueda %}
            <div class="tarjeta-estado">
                <h2>Todavía no tiene compras registradas</h2>
                <p>Cuando adquiera una plantilla jurídica en Legalis, podrá consultar aquí el historial de sus operaciones.</p>
                <a href="{{ url_for('inicio') }}" class="boton-primario">Regresar a la tienda</a>
            </div>
        {% else %}
            {# ───────────────────────────────────────────────
               Elemento:           <form method="GET" action="{{ url_for('mis_compras.ver_historial') }}">
               Comentario técnico: Formulario GET con los 3 filtros oficiales y los botones «Filtrar» y «Limpiar filtros».
               Función técnica:    Envía nombre, categoria y resultado al Controlador conservando los valores tras filtrar (RN10–RN12).
               Rol arquitectónico: Interfaz de la Actividad 3 (Pasos 8–11, Alt 10.1).
               Diccionario:
                 - method="GET": envía los filtros en la URL para consultas de solo lectura.
               ─────────────────────────────────────────────── #}
            <section class="tarjeta-filtros" aria-label="Filtros del historial de compras">
                <form method="GET" action="{{ url_for('mis_compras.ver_historial') }}" class="formulario-filtros">
                    <div class="grupo-campo">
                        <label for="nombre" class="etiqueta-campo">Nombre de la plantilla</label>
                        <input type="text" id="nombre" name="nombre" class="input-campo" value="{{ filtros.nombre }}" placeholder="Ej: Derecho de petición">
                    </div>

                    <div class="grupo-campo">
                        <label for="categoria" class="etiqueta-campo">Categoría</label>
                        <select id="categoria" name="categoria" class="input-campo">
                            <option value="Todas" {% if filtros.categoria == 'Todas' %}selected{% endif %}>Todas</option>
                            {% for cat in categorias %}
                                <option value="{{ cat }}" {% if filtros.categoria == cat %}selected{% endif %}>{{ cat }}</option>
                            {% endfor %}
                        </select>
                    </div>

                    <div class="grupo-campo">
                        <label for="resultado" class="etiqueta-campo">Resultado de la operación</label>
                        <select id="resultado" name="resultado" class="input-campo">
                            <option value="Todos" {% if filtros.resultado == 'Todos' %}selected{% endif %}>Todos</option>
                            {% for res in resultados %}
                                <option value="{{ res }}" {% if filtros.resultado == res %}selected{% endif %}>{{ res }}</option>
                            {% endfor %}
                        </select>
                    </div>

                    <div class="acciones-filtros">
                        <button type="submit" class="boton-primario">Filtrar</button>
                        <a href="{{ url_for('mis_compras.ver_historial') }}" class="boton-secundario">Limpiar filtros</a>
                    </div>
                </form>
            </section>

            {# Alt 11.1 (MSJ-FA-05): ningún registro coincide; los filtros permanecen cargados arriba #}
            {% if not compras and es_busqueda %}
                <div class="tarjeta-estado">
                    <h2>No se encontraron compras con los filtros aplicados</h2>
                    <p>Puede ajustar los criterios seleccionados o pulsar «Limpiar filtros» para consultar su historial completo.</p>
                </div>
            {% else %}
                {# ───────────────────────────────────────────
                   Elemento:           <table class="tabla-compras"> dentro de <div class="tabla-scroll">
                   Comentario técnico: Tabla histórica con los 7 campos de RN07 más la columna Acción, envuelta en un contenedor desplazable en móvil.
                   Función técnica:    Muestra cada registro en orden descendente y habilita «Descargar documento» solo cuando item.puede_descargar es True (RN13).
                   Rol arquitectónico: Presentación de resultados de las Actividades 2 y 3 (Pasos 7 y 12, RNF13, RNF14).
                   Diccionario:
                     - tabla-scroll: contenedor con overflow-x: auto para pantallas <= 768 px.
                   ─────────────────────────────────────────── #}
                <section class="tarjeta-tabla" aria-label="Historial de compras">
                    <div class="tabla-scroll">
                        <table class="tabla-compras">
                            <thead>
                                <tr>
                                    <th>Código de transacción</th>
                                    <th>Nombre de la plantilla</th>
                                    <th>Categoría</th>
                                    <th>Versión</th>
                                    <th>Precio pagado</th>
                                    <th>Fecha y hora</th>
                                    <th>Resultado</th>
                                    <th>Acción</th>
                                </tr>
                            </thead>
                            <tbody>
                                {% for item in compras %}
                                    <tr>
                                        <td class="col-codigo">{{ item.codigo_transaccion }}</td>
                                        <td class="col-nombre">{{ item.nombre_plantilla }}</td>
                                        <td>{{ item.categoria_plantilla }}</td>
                                        <td>{{ item.version_plantilla }}</td>
                                        <td class="col-precio">{{ item.precio_pagado }}</td>
                                        <td class="col-fecha">{{ item.fecha_hora }}</td>
                                        <td>
                                            <span class="badge-resultado {% if item.resultado == 'ÉXITO' %}badge-exito{% elif item.resultado == 'NO APROBADO' %}badge-no-aprobado{% else %}badge-excepcion{% endif %}">
                                                {{ item.resultado }}
                                            </span>
                                        </td>
                                        <td>
                                            {% if item.puede_descargar %}
                                                <a href="{{ url_for('mis_compras.descargar_documento', id_texto=item.id) }}" class="boton-descarga">Descargar documento</a>
                                            {% else %}
                                                <span class="texto-reintento">Descarga no disponible. Puede realizar un nuevo intento desde la Página de Documento.</span>
                                            {% endif %}
                                        </td>
                                    </tr>
                                {% endfor %}
                            </tbody>
                        </table>
                    </div>
                </section>
            {% endif %}
        {% endif %}
    {% endif %}
</section>
{% endblock %}
```

### Estilos específicos (`static/css/mis_compras.css`)

Los estilos de `.contenedor-mis-compras`, `.tarjeta-filtros`, `.formulario-filtros`, `.boton-primario` (`#1F4E79` / hover `#163A5C`), `.boton-secundario`, `.tarjeta-tabla`, `.tabla-scroll`, `.tabla-compras`, `.badge-exito`, `.badge-no-aprobado`, `.badge-excepcion`, `.boton-descarga`, `.tarjeta-estado` y el breakpoint `@media (max-width: 768px)` se toman directamente del bloque `<style>` del mockup **`mis_compras_mockup.html`**, omitiendo únicamente las reglas de la barra temporal `.barra-simulador` y las del encabezado/pie ya provistas por `base.css`.

---

## Fase 7 — Lista de Verificación y No Regresión

| Código / Prueba | Escenario a verificar | Resultado esperado |
| :--- | :--- | :--- |
| `RN01 / RNF01` | Revisar menú desplegable en `base.html` con visitante, `ADMINISTRADOR` y `CLIENTE` | «Mis compras» existe en el DOM solo para `CLIENTE`. |
| `Alt 2.1` | Visitante ingresa a `/mis-compras` | Conserva `/mis-compras` en sesión, redirige a `/ingreso` (`CU-02`) y retorna al autenticarse como `CLIENTE`. |
| `MSJ-FA-01` | `ADMINISTRADOR` intenta acceder a `/mis-compras` | `requiere_rol('CLIENTE')` rechaza el acceso y no muestra historial ni permite descargar. |
| `MSJ-FA-02` | Sesión expirada antes de pulsar «Filtrar» o «Descargar documento» | Rechaza la operación sin entregar datos ni archivos y redirige a `/ingreso`. |
| `MSJ-FA-03` | Cliente autenticado sin registros en `compras` | Muestra *«Todavía no tiene compras registradas»* y enlace a la tienda (`/`). |
| `MSJ-FA-04` | Error técnico de BD al cargar `/mis-compras` | Muestra *«No fue posible consultar su historial de compras. Intente nuevamente»* sin historial incompleto. |
| `RN07 / RN08` | Registro antiguo con `NULL` en versión y `fecha_hora` | Muestra `No registrado` sin sustituir desde `plantillas` y aparece al final ordenado por `id DESC`. |
| `MSJ-FA-05` | Pulsar «Filtrar» sin coincidencias | Muestra *«No se encontraron compras con los filtros aplicados»* conservando los filtros digitados. |
| `MSJ-FA-06` | Error técnico de BD al pulsar «Filtrar» | Muestra *«No fue posible realizar la búsqueda. Intente nuevamente»* sin resultados incompletos. |
| `Alt 10.1` | Pulsar «Limpiar filtros» | Restablece todos los controles y presenta el historial completo en orden descendente. |
| `MSJ-FA-07` | Descarga con ID no numérico, negativo, inexistente o de otro usuario | Rechaza la descarga y no entrega ningún archivo. |
| `MSJ-FA-08` | Descarga por URL directa de compra `NO APROBADO` o `EXCEPCIÓN DEL SISTEMA` | Rechaza la solicitud y no permite descargar el `.docx`. |
| `Alt 16.3 / RN17` | Descarga de compra `ÉXITO` cuya plantilla está actualmente `INACTIVO` | Descarga habilitada mientras el archivo exista en `almacen_privado/plantillas_word/`. |
| `MSJ-FA-09` | Archivo `.docx` ausente en `almacen_privado/plantillas_word/` | Muestra *«El documento no está disponible para descarga. Comuníquese con soporte»*. |
| `MSJ-FA-10` | Error técnico al localizar o preparar el archivo | Muestra *«No fue posible preparar el documento para su descarga. Intente nuevamente»* sin rutas internas. |
| `MSJ-FA-11` | Error técnico al enviar el archivo | Muestra *«No fue posible completar la descarga. Intente nuevamente»* sin crear compras ni alterar resultado. |
| `RN18 / RN19` | Descargar el mismo documento exitoso varias veces | Descarga ilimitada ejecutando pasos 14–16 en cada intento sin duplicar filas en `compras`. |
| **No regresión** | Probar `CU-01`, `CU-02`, `CU-003`, `CU-04` (`catalogo_bp`), `CU-05`, Página de Documento y `Comprar Documento` (`compra_bp`) | Todos los flujos previos siguen funcionando; la redirección final de `Comprar Documento` llega correctamente a `/mis-compras`. |
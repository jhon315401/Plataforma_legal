# Informe Descriptivo del Incremento — Consultar compras (Panel Administrador)

**Proyecto:** PMV Plataforma Legalis — SENA ADSO  
**Caso de Uso:** Consultar compras (módulo exclusivo para `ADMINISTRADOR`, solo lectura y exportación PDF)  
**Trazabilidad:** `RN01`–`RN19`, `RF01`–`RF19`, `RNF01`–`RNF19`, `EXC01`–`EXC04`  

---

## 1. Propósito y alcance del incremento

El incremento **«Consultar compras»** habilita un panel administrativo de **solo lectura** que permite al usuario con rol `ADMINISTRADOR` supervisar todas las transacciones registradas en la plataforma Legalis, revisar seis indicadores globales del conjunto total, filtrar registros de manera combinada por comprador/plantilla y resultado de la compra, y exportar en memoria el **«Informe general de transacciones»** en formato PDF.

Restricciones de alcance cumplidas:
- **Solo lectura (`RN17`, `RN19`):** no crea, edita ni elimina registros en `compras`, `usuarios` ni `plantillas`; no modifica `database/schema.sql` ni agrega tablas o columnas nuevas.
- **Confidencialidad (`RN18`):** nunca consulta ni expone `usuarios.contrasena_hash`, `plantillas.archivo_word`, rutas internas del servidor ni enlaces de descarga `.docx`.
- **Inmutabilidad histórica (`RN08`):** los registros antiguos con `NULL` en campos históricos muestran `'No registrado'` sin sustituirlos con datos vigentes de `plantillas`.
- **Cero dependencias externas no autorizadas (`AGENTS.md`):** el generador PDF se implementó de forma nativa en memoria (`io.BytesIO`, formato PDF 1.4 con `WinAnsiEncoding`), sin agregar librerías fuera de `requirements.txt`.

---

## 2. Arquitectura MVC y trazabilidad de archivos

| Fase | Capa | Archivo | Tipo | Responsabilidad principal |
| :---: | :--- | :--- | :---: | :--- |
| **Fase 0** | Diagnóstico | `auxiliares_controlador.py`, `database/conexion.py`, `requirements.txt`, `templates/base.html`, `app.py` | Solo lectura | Verificación del contrato real de `requiere_rol('ADMINISTRADOR')` (función, no decorador), conexión SQLite con `PRAGMA foreign_keys = ON` y librerías autorizadas. |
| **Fase 1** | **Modelo** | `logic/consulta_compras_admin.py` | Nuevo | Clase `ConsultaComprasAdmin` sin atributos de instancia: normalización/validación de filtros, formateo (`$ XX.XXX`, `DD/MM/AAAA HH:MM`, `'No registrado'`) y consultas SQL parametrizadas (`?`) de solo lectura. |
| **Fase 2** | **Controlador** | `controllers/consulta_compras_admin.py` | Nuevo | Blueprint `consulta_compras_admin_bp` con rutas `GET /admin/consultar-compras` y `GET /admin/consultar-compras/pdf`, validación de rol en servidor, cabeceras HTTP anti-caché, mensajes literales `MSJ-FA-01` a `MSJ-FA-08` y generador PDF en memoria (`io.BytesIO`). |
| **Fase 3** | **Vista** | `templates/consultar_compras.html` | Nuevo | Hereda `base.html`, muestra avisos `flash`, 6 tarjetas KPI globales, barra de filtros combinados, botón «Generar informe PDF» con aclaración de alcance total y tabla de 7 columnas (`.tabla-responsive`). |
| **Fase 3** | **Estilos** | `static/css/consultar_compras.css` | Nuevo | Aplica la paleta institucional oficial (`#1F4E79`, `#163A5C`, `#E8EEF4`, `#FAFAFA`, `#FFFFFF`), etiquetas semánticas con texto y color, y adaptación responsiva `@media (max-width: 768px)`. |
| **Fase 4** | **Adendos** | `templates/base.html` y `app.py` | Adendo | Enlace «Consultar compras» visible solo para `ADMINISTRADOR` en menú de escritorio y panel lateral móvil (`base.html`), y registro de `consulta_compras_admin_bp` en `app.py`. |

---

## 3. Descripción técnica por capa

### 3.1. Capa Modelo (`logic/consulta_compras_admin.py`)
- **Constantes:** `RESULTADOS_PERMITIDOS = ('ÉXITO', 'NO APROBADO', 'EXCEPCIÓN DEL SISTEMA')`, `TEXTO_NO_REGISTRADO = 'No registrado'` y `ERROR_BD = 'ERROR_BD'`.
- **Preparación de filtros y formateo:** `normalizar_texto_busqueda()` aplica `strip()`; `validar_resultado_filtro()` devuelve `None` («Todos») ante cualquier valor manipulado fuera de lista; `formatear_precio()`, `formatear_fecha_hora()` y `formatear_campo_historico()` aplican formato oficial y protegen la inmutabilidad ante `NULL`.
- **Indicadores globales (`obtener_indicadores_generales`):** calcula siempre sobre el total real de `compras` y `plantillas` (`estado = 'ACTIVO'`) los 6 indicadores: total de transacciones, total `ÉXITO`, total `NO APROBADO`, total `EXCEPCIÓN DEL SISTEMA`, valor acumulado de compras exitosas (`COALESCE(SUM(CASE WHEN resultado = 'ÉXITO' THEN precio_pagado ELSE 0 END), 0)`) y total de plantillas activas.
- **Listado y filtros (`listar_transacciones`):** ejecuta `INNER JOIN` entre `compras` y `usuarios` seleccionando únicamente `nombre_completo` y `correo_electronico` del comprador, filtrando con `LIKE ?` sobre comprador o plantilla histórica y coincidencia exacta en `compras.resultado`, ordenado por `(c.fecha_hora IS NULL) ASC, c.fecha_hora DESC, c.id DESC`.
- **Orquestación (`obtener_datos_panel` y `obtener_datos_informe_pdf`):** detiene la respuesta ante cualquier `sqlite3.Error` devolviendo `(False, 'ERROR_BD')` para evitar indicadores parciales o falsos ceros; el informe PDF invoca siempre la consulta sin filtros.

### 3.2. Capa Controlador (`controllers/consulta_compras_admin.py`)
- **Seguridad en cada petición (`_validar_sesion_y_rol_admin`):** valida sesión y rol `ADMINISTRADOR` en carga inicial, filtrado, limpieza de filtros y generación de PDF mediante `requiere_rol('ADMINISTRADOR')`. Emite `MSJ-FA-01` para roles distintos de `ADMINISTRADOR` (Alt 2.2) y `MSJ-FA-02` ante sesión expirada en acciones posteriores (Alt 2.3).
- **Anti-caché (`_aplicar_no_cache`):** aplica `Cache-Control: no-store, no-cache, must-revalidate, max-age=0`, `Pragma: no-cache` y `Expires: 0` en todas las respuestas.
- **Generación PDF en memoria (`_construir_pdf_en_memoria`):** construye un documento PDF 1.4 horizontal (`792 × 612 pt`) en `io.BytesIO()` con franja institucional `#1F4E79`, título, fecha y hora del servidor (`DD/MM/AAAA HH:MM`), resumen de 6 indicadores, tabla paginada de 7 columnas con encabezados repetibles en cada página, numeración `Página X de Y`, y nota «No hay transacciones registradas para mostrar.» cuando no existen compras (Paso 17.2). Se entrega como adjunto con `send_file()` sin dejar archivos temporales en disco.

### 3.3. Capa Vista y Adendos (`templates/consultar_compras.html`, `static/css/consultar_compras.css`, `templates/base.html`, `app.py`)
- **Vista:** oculta indicadores y tabla ante `error_carga` (`Paso 3.1`), muestra estados vacíos `MSJ-FA-04` (sin compras) y `MSJ-FA-06` (sin coincidencias conservando filtros), presenta las 7 columnas oficiales y badges con texto + color distintivo por resultado.
- **Adendos:** encapsulados entre marcas `INICIO/FIN ADENDO INCREMENTO CONSULTAR COMPRAS` en `templates/base.html` (escritorio y menú móvil, solo `ADMINISTRADOR`) y `app.py` (`app.register_blueprint(consulta_compras_admin_bp)`).
- **Documentación pedagógica:** todos los bloques clave de las fases 1 a 4 incluyen comentarios en el estándar de 5 partes (`Elemento`, `Comentario técnico`, `Función técnica`, `Rol arquitectónico` y `Diccionario`) redactados en trato formal («usted»).

---

## 4. Resultados de verificación y pruebas

Se ejecutaron pruebas automatizadas aisladas sobre base de datos temporal (sin alterar `database/plataforma_legal.db`), verificando con éxito todos los escenarios:
1. **Control de acceso (`RN01`–`RN04`):** Visitante redirigido a `/ingreso` sin ver la opción en `base.html`; Cliente rechazado con `MSJ-FA-01`; sesión expirada en filtros y PDF rechazada con `MSJ-FA-02`; cabeceras `no-store` presentes.
2. **Estado vacío y PDF sin compras (`Paso 5.1`, `17.2`):** muestra `MSJ-FA-04`, `$ 0`, conteo real de plantillas activas y genera PDF válido con la nota sin transacciones.
3. **Indicadores, ordenamiento y `NULL` (`RN06`–`RN09`):** calcula `$ 25.000` solo sobre compras `ÉXITO`, ordena `fecha_hora DESC` dejando `NULL` al final con `'No registrado'` y nunca expone `contrasena_hash` ni `archivo_word`.
4. **Filtros y PDF general (`RN10`–`RN16`):** `strip()` + `LIKE`, resultado inválido tratado como «Todos», `MSJ-FA-06` sin coincidencias, «Limpiar filtros» restablece el listado y el PDF exporta siempre el conjunto completo en memoria.

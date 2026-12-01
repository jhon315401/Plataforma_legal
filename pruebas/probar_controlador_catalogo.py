# ═══════════════════════════════════════════════════════════
# ARCHIVO:    probar_controlador_catalogo.py
# FUNCIÓN:    Suite de 67 pruebas automatizadas (CO-01 a CO-67) de la Capa Controlador (CU-04 Gestionar catálogo)
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.0 (Incremento 4 — Aislamiento total en copia temporal)
# ═══════════════════════════════════════════════════════════
#
# Ejecución desde la raíz del proyecto:
#   .\env_legal\Scripts\python.exe -m pruebas.probar_controlador_catalogo
#
# Todas las pruebas se ejecutan sobre una copia temporal de la base de datos
# y carpetas temporales para Word y portadas. Nunca modifica la BD real ni
# las carpetas reales del proyecto (verificado en CO-67).
# ═══════════════════════════════════════════════════════════

import io
import os
import re
import shutil
import sqlite3
import sys
import tempfile

if sys.stdout and hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if sys.stderr and hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

RAIZ_PROYECTO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if RAIZ_PROYECTO not in sys.path:
    sys.path.insert(0, RAIZ_PROYECTO)

import app as modulo_app
import controllers.catalogo as ctl
import database.conexion as db_conexion
import database.config as db_config
from logic.plantilla import Plantilla

# ── SNAPSHOT REAL PARA VERIFICACIÓN DE AISLAMIENTO (CO-67) ───
RUTA_BD_REAL = db_config.RUTA_BD
RUTA_WORD_REAL = db_config.RUTA_WORD_PRIVADA
RUTA_PORTADAS_REAL = db_config.RUTA_PORTADAS


def _snapshot_estado_real():
    """Captura el estado real de BD y carpetas antes/después de la suite."""
    bd_stat = os.stat(RUTA_BD_REAL)
    bd_info = (bd_stat.st_size, bd_stat.st_mtime_ns)
    word_files = sorted(os.listdir(RUTA_WORD_REAL)) if os.path.isdir(RUTA_WORD_REAL) else []
    portadas_files = sorted(os.listdir(RUTA_PORTADAS_REAL)) if os.path.isdir(RUTA_PORTADAS_REAL) else []
    return (bd_info, word_files, portadas_files)


SNAPSHOT_INICIAL = _snapshot_estado_real()

# ── ENTORNO TEMPORAL AISLADO ─────────────────────────────────
CARPETA_TEMP = tempfile.mkdtemp(prefix='legalis_co_')
BD_TEMP = os.path.join(CARPETA_TEMP, 'plataforma_legal_test.db')
WORD_TEMP = os.path.join(CARPETA_TEMP, 'almacen_word')
PORTADAS_TEMP = os.path.join(CARPETA_TEMP, 'portadas')
os.makedirs(WORD_TEMP, exist_ok=True)
os.makedirs(PORTADAS_TEMP, exist_ok=True)
shutil.copy2(RUTA_BD_REAL, BD_TEMP)

# Redirigir rutas a entorno temporal
db_config.RUTA_BD = BD_TEMP
db_conexion.RUTA_BD = BD_TEMP
ctl.RUTA_WORD_PRIVADA = WORD_TEMP
ctl.RUTA_PORTADAS = PORTADAS_TEMP

# Limpiar tabla plantillas en la BD temporal para empezar en estado conocido
_con_init = db_conexion.obtener_conexion()
_con_init.execute("DELETE FROM plantillas")
_con_init.commit()
_con_init.close()

# Obtener ID real del administrador en la BD temporal
_con_adm = db_conexion.obtener_conexion()
_fila_adm = _con_adm.execute("SELECT id, nombre_completo FROM usuarios WHERE rol = 'ADMINISTRADOR' LIMIT 1").fetchone()
ADMIN_ID = _fila_adm['id']
ADMIN_NOMBRE = _fila_adm['nombre_completo']
_con_adm.close()

app = modulo_app.app
app.config['TESTING'] = True


def _limpiar_entorno():
    """Deja vacía la tabla plantillas y las carpetas temporales entre pruebas."""
    con = db_conexion.obtener_conexion()
    con.execute("DELETE FROM plantillas")
    con.commit()
    con.close()
    for carpeta in (WORD_TEMP, PORTADAS_TEMP):
        if os.path.isdir(carpeta):
            for nombre in os.listdir(carpeta):
                ruta = os.path.join(carpeta, nombre)
                if os.path.isfile(ruta):
                    os.remove(ruta)


def _cliente_admin():
    c = app.test_client()
    with c.session_transaction() as s:
        s['cliente_id'] = ADMIN_ID
        s['cliente_nombre'] = ADMIN_NOMBRE
        s['rol'] = 'ADMINISTRADOR'
    return c


def _cliente_normal():
    c = app.test_client()
    with c.session_transaction() as s:
        s['cliente_id'] = 999
        s['cliente_nombre'] = 'CLIENTE PRUEBA'
        s['rol'] = 'CLIENTE'
    return c


def _archivo(nombre, tamano=64):
    return (io.BytesIO(b'A' * tamano), nombre)


def _datos_validos(nombre='Tutela Salud', version='1.0', categoria='Salud',
                   estado='ACTIVO', precio='25000',
                   descripcion='Plantilla completa para tutela por derecho fundamental a la salud.',
                   word='doc.docx', portada='img.jpg',
                   tam_word=128, tam_portada=128):
    data = {
        'nombre': nombre,
        'version': version,
        'categoria': categoria,
        'estado': estado,
        'precio': precio,
        'descripcion': descripcion,
    }
    if word is not None:
        data['archivo_word'] = _archivo(word, tam_word)
    if portada is not None:
        data['portada'] = _archivo(portada, tam_portada)
    return data


def _insertar_plantilla(nombre='Tutela Base', version='1.0', categoria='Salud',
                        estado='ACTIVO', precio=20000,
                        descripcion='Descripcion suficientemente larga para cumplir veinte caracteres.',
                        crear_archivos=True):
    w_name = f"w_{nombre.replace(' ', '_')}_{version}.docx"
    p_name = f"p_{nombre.replace(' ', '_')}_{version}.jpg"
    if crear_archivos:
        with open(os.path.join(WORD_TEMP, w_name), 'wb') as f:
            f.write(b'WORD')
        with open(os.path.join(PORTADAS_TEMP, p_name), 'wb') as f:
            f.write(b'IMG')
    p = Plantilla()
    p.nombre = nombre
    p.version = version
    p.descripcion = descripcion
    p.categoria = categoria
    p.precio = precio
    p.estado = estado
    p.archivo_word = w_name
    p.portada = p_name
    p.registrado_por = ADMIN_ID
    ok, _ = p.registrar()
    assert ok, "Fallo al insertar plantilla auxiliar"
    return p


def _contar_plantillas():
    con = db_conexion.obtener_conexion()
    n = con.execute("SELECT COUNT(*) FROM plantillas").fetchone()[0]
    con.close()
    return n


# ── REGISTRO Y EJECUCIÓN DE LOS 67 CASOS ─────────────────────
RESULTADOS = []


def caso(codigo, titulo, fn):
    _limpiar_entorno()
    try:
        fn()
        RESULTADOS.append((codigo, True, titulo))
        print(f"{codigo} OK — {titulo}")
    except Exception as exc:
        RESULTADOS.append((codigo, False, f"{titulo} -> {exc}"))
        print(f"{codigo} FALLO — {titulo}: {exc}")


# ── GRUPO 1: AUTORIZACIÓN (CO-01 a CO-06) ────────────────────
def co_01():
    c = app.test_client()
    r = c.get('/gestionar-catalogo/')
    assert r.status_code == 302 and '/ingreso' in r.headers['Location']


def co_02():
    c = _cliente_normal()
    r = c.get('/gestionar-catalogo/')
    assert r.status_code == 302 and ('/ingreso' in r.headers['Location'] or r.headers['Location'].endswith('/'))


def co_03():
    c = app.test_client()
    r = c.post('/gestionar-catalogo/registrar', data=_datos_validos(), content_type='multipart/form-data')
    assert r.status_code == 302 and '/ingreso' in r.headers['Location']
    assert _contar_plantillas() == 0
    assert os.listdir(WORD_TEMP) == [] and os.listdir(PORTADAS_TEMP) == []


def co_04():
    p = _insertar_plantilla()
    c = _cliente_normal()
    r = c.get(f'/gestionar-catalogo/editar/{p.id}')
    assert r.status_code == 302 and ('/ingreso' in r.headers['Location'] or r.headers['Location'].endswith('/'))


def co_05():
    p = _insertar_plantilla()
    c = app.test_client()
    r = c.post(f'/gestionar-catalogo/editar/{p.id}/guardar', data=_datos_validos(word=None, portada=None))
    assert r.status_code == 302 and '/ingreso' in r.headers['Location']


def co_06():
    p = _insertar_plantilla()
    c = _cliente_normal()
    r = c.post(f'/gestionar-catalogo/estado/{p.id}')
    assert r.status_code == 302 and ('/ingreso' in r.headers['Location'] or r.headers['Location'].endswith('/'))


# ── GRUPO 2: LISTADO Y FILTROS (CO-07 a CO-15) ───────────────
def co_07():
    _insertar_plantilla(nombre='Tutela A', version='1.0')
    c = _cliente_admin()
    r = c.get('/gestionar-catalogo/')
    html = r.get_data(as_text=True)
    assert r.status_code == 200
    assert 'Tutela A' in html
    assert 'Gestionar catálogo' in html


def co_08():
    _insertar_plantilla(nombre='Tutela Salud EPS', version='1.0', categoria='Salud', estado='ACTIVO')
    _insertar_plantilla(nombre='Tutela Laboral', version='1.0', categoria='Laboral', estado='INACTIVO')
    c = _cliente_admin()
    r = c.get('/gestionar-catalogo/?nombre=Salud&categoria=Salud&estado=ACTIVO')
    html = r.get_data(as_text=True)
    assert r.status_code == 200
    assert 'Tutela Salud EPS' in html
    assert 'Tutela Laboral' not in html
    assert 'value="Salud"' in html


def co_09():
    _insertar_plantilla(nombre='Tutela Unica', version='1.0')
    c = _cliente_admin()
    r = c.get('/gestionar-catalogo/?categoria=Invalida&estado=OTRO')
    html = r.get_data(as_text=True)
    assert r.status_code == 200 and 'Tutela Unica' in html


def co_10():
    _insertar_plantilla(nombre='Tutela Pension', version='1.0', categoria='Pensión')
    c = _cliente_admin()
    r = c.get('/gestionar-catalogo/?nombre=+++Pension+++')
    html = r.get_data(as_text=True)
    assert r.status_code == 200 and 'Tutela Pension' in html


def co_11():
    _insertar_plantilla(nombre='Tutela Precio', version='1.0', precio=125000, crear_archivos=False)
    c = _cliente_admin()
    r = c.get('/gestionar-catalogo/')
    html = r.get_data(as_text=True)
    assert '$ 125.000' in html
    assert 'Sin portada' in html
    assert re.search(r'\d{2}/\d{2}/\d{4}', html)


def co_12():
    _insertar_plantilla(nombre='Tutela Salud', version='1.0')
    c = _cliente_admin()
    r = c.get('/gestionar-catalogo/?nombre=NoExisteNada')
    html = r.get_data(as_text=True)
    assert r.status_code == 200
    assert 'No se encontraron plantillas con los filtros indicados' in html


def co_13():
    c = _cliente_admin()
    r = c.get('/gestionar-catalogo/')
    assert 'no-store' in r.headers.get('Cache-Control', '')
    assert r.headers.get('Pragma') == 'no-cache'
    assert r.headers.get('Expires') == '0'


def co_14():
    orig = Plantilla.listar
    Plantilla.listar = staticmethod(lambda *a, **kw: (False, Plantilla.ERROR_BD))
    try:
        c = _cliente_admin()
        r = c.get('/gestionar-catalogo/')
        assert r.status_code == 200
        assert ctl.MSJ_FA02 in r.get_data(as_text=True)
    finally:
        Plantilla.listar = orig


def co_15():
    orig = Plantilla.listar
    def _falla(*a, **kw):
        raise RuntimeError("Fallo tecnico simulado")
    Plantilla.listar = staticmethod(_falla)
    try:
        c = _cliente_admin()
        r = c.get('/gestionar-catalogo/')
        assert r.status_code == 200
        assert ctl.MSJ_FA01 in r.get_data(as_text=True)
    finally:
        Plantilla.listar = orig


# ── GRUPO 3: REGISTRAR PLANTILLA (CO-16 a CO-31) ─────────────
def co_16():
    c = _cliente_admin()
    r = c.post('/gestionar-catalogo/registrar', data=_datos_validos(), content_type='multipart/form-data', follow_redirects=True)
    html = r.get_data(as_text=True)
    assert r.status_code == 200
    assert ctl.MSJ_FP01 in html
    assert _contar_plantillas() == 1


def co_17():
    c = _cliente_admin()
    r = c.post('/gestionar-catalogo/registrar', data=_datos_validos(word='original.docx', portada='foto.png'), content_type='multipart/form-data')
    assert r.status_code == 302
    words = os.listdir(WORD_TEMP)
    ports = os.listdir(PORTADAS_TEMP)
    assert len(words) == 1 and words[0].endswith('.docx') and words[0] != 'original.docx'
    assert len(ports) == 1 and ports[0].endswith('.png') and ports[0] != 'foto.png'


def co_18():
    c = _cliente_admin()
    r = c.post('/gestionar-catalogo/registrar', data=_datos_validos(word='DOC.DOCX', portada='IMG.PNG'), content_type='multipart/form-data')
    assert r.status_code == 302
    assert os.listdir(WORD_TEMP)[0].endswith('.docx')
    assert os.listdir(PORTADAS_TEMP)[0].endswith('.png')


def co_19():
    c = _cliente_admin()
    c.post('/gestionar-catalogo/registrar', data=_datos_validos(nombre='Acción de Tutela EPS', version='2.1'), content_type='multipart/form-data')
    con = db_conexion.obtener_conexion()
    fila = con.execute("SELECT nombre, version FROM plantillas").fetchone()
    con.close()
    assert fila['nombre'] == 'Acción de Tutela EPS' and fila['version'] == '2.1'


def co_20():
    c = _cliente_admin()
    r1 = c.post('/gestionar-catalogo/registrar', data=_datos_validos(nombre='Tutela Misma', version='1.0'), content_type='multipart/form-data')
    r2 = c.post('/gestionar-catalogo/registrar', data=_datos_validos(nombre='Tutela Misma', version='2.0'), content_type='multipart/form-data')
    assert r1.status_code == 302 and r2.status_code == 302
    assert _contar_plantillas() == 2


def co_21():
    c = _cliente_admin()
    r = c.post(
        '/gestionar-catalogo/registrar',
        data=_datos_validos(tam_word=Plantilla.LIMITE_WORD_BYTES, tam_portada=Plantilla.LIMITE_PORTADA_BYTES),
        content_type='multipart/form-data',
    )
    assert r.status_code == 302 and _contar_plantillas() == 1


def co_22():
    c = _cliente_admin()
    r = c.post('/gestionar-catalogo/registrar', data={}, content_type='multipart/form-data')
    html = r.get_data(as_text=True)
    assert r.status_code == 200
    assert ctl.MSJ_FA22 in html
    assert 'data-abrir-al-cargar="si"' in html
    assert _contar_plantillas() == 0


def co_23():
    c = _cliente_admin()
    datos = _datos_validos(nombre='Mi Tutela Conservada', precio='0')
    r = c.post('/gestionar-catalogo/registrar', data=datos, content_type='multipart/form-data')
    html = r.get_data(as_text=True)
    assert r.status_code == 200
    assert 'Mi Tutela Conservada' in html
    assert 'input-error' in html


def co_24():
    c = _cliente_admin()
    r = c.post('/gestionar-catalogo/registrar', data=_datos_validos(word='malo.pdf', portada='mala.gif'), content_type='multipart/form-data')
    assert r.status_code == 200
    assert _contar_plantillas() == 0
    assert os.listdir(WORD_TEMP) == [] and os.listdir(PORTADAS_TEMP) == []


def co_25():
    c = _cliente_admin()
    r = c.post(
        '/gestionar-catalogo/registrar',
        data=_datos_validos(tam_word=Plantilla.LIMITE_WORD_BYTES + 1, tam_portada=Plantilla.LIMITE_PORTADA_BYTES + 1),
        content_type='multipart/form-data',
    )
    assert r.status_code == 200 and _contar_plantillas() == 0


def co_26():
    _insertar_plantilla(nombre='Tutela Repetida', version='1.0')
    c = _cliente_admin()
    r = c.post('/gestionar-catalogo/registrar', data=_datos_validos(nombre='Tutela Repetida', version='1.0'), content_type='multipart/form-data')
    assert r.status_code == 200
    assert ctl.MSJ_FA23 in r.get_data(as_text=True)


def co_27():
    orig = Plantilla.validar_todo
    Plantilla.validar_todo = lambda self, *a, **kw: (False, {'servidor': Plantilla.ERROR_BD})
    try:
        c = _cliente_admin()
        r = c.post('/gestionar-catalogo/registrar', data=_datos_validos(), content_type='multipart/form-data')
        assert r.status_code == 200
        assert ctl.MSJ_FA24 in r.get_data(as_text=True)
    finally:
        Plantilla.validar_todo = orig


def co_28():
    _insertar_plantilla(nombre='Tutela Conc', version='1.0')
    orig_val = Plantilla.validar_todo
    Plantilla.validar_todo = lambda self, *a, **kw: (True, {})
    try:
        antes_w = set(os.listdir(WORD_TEMP))
        antes_p = set(os.listdir(PORTADAS_TEMP))
        c = _cliente_admin()
        r = c.post('/gestionar-catalogo/registrar', data=_datos_validos(nombre='Tutela Conc', version='1.0'), content_type='multipart/form-data')
        assert r.status_code == 200
        assert ctl.MSJ_FA23 in r.get_data(as_text=True)
        assert set(os.listdir(WORD_TEMP)) == antes_w
        assert set(os.listdir(PORTADAS_TEMP)) == antes_p
    finally:
        Plantilla.validar_todo = orig_val


def co_29():
    orig = Plantilla.registrar
    Plantilla.registrar = lambda self: (False, Plantilla.ERROR_BD)
    try:
        c = _cliente_admin()
        r = c.post('/gestionar-catalogo/registrar', data=_datos_validos(), content_type='multipart/form-data')
        assert r.status_code == 200
        assert ctl.MSJ_FA24 in r.get_data(as_text=True)
        assert os.listdir(WORD_TEMP) == [] and os.listdir(PORTADAS_TEMP) == []
    finally:
        Plantilla.registrar = orig


def co_30():
    orig = ctl._guardar_archivo
    llamadas = {'n': 0}
    def _falla_segundo(archivo, carpeta, nombre):
        llamadas['n'] += 1
        if llamadas['n'] == 2:
            return False
        return orig(archivo, carpeta, nombre)
    ctl._guardar_archivo = _falla_segundo
    try:
        c = _cliente_admin()
        r = c.post('/gestionar-catalogo/registrar', data=_datos_validos(), content_type='multipart/form-data')
        assert r.status_code == 200
        assert ctl.MSJ_FA24 in r.get_data(as_text=True)
        assert os.listdir(WORD_TEMP) == [] and os.listdir(PORTADAS_TEMP) == []
    finally:
        ctl._guardar_archivo = orig


def co_31():
    orig = Plantilla.registrar
    def _boom(self):
        raise RuntimeError("Error inesperado simulado")
    Plantilla.registrar = _boom
    try:
        c = _cliente_admin()
        r = c.post('/gestionar-catalogo/registrar', data=_datos_validos(), content_type='multipart/form-data', follow_redirects=True)
        assert ctl.MSJ_FA01 in r.get_data(as_text=True)
        assert os.listdir(WORD_TEMP) == [] and os.listdir(PORTADAS_TEMP) == []
    finally:
        Plantilla.registrar = orig


# ── GRUPO 4: ABRIR EDICIÓN (CO-32 a CO-37) ───────────────────
def co_32():
    p = _insertar_plantilla(nombre='Tutela Editable', version='1.2')
    c = _cliente_admin()
    r = c.get(f'/gestionar-catalogo/editar/{p.id}')
    html = r.get_data(as_text=True)
    assert r.status_code == 200
    assert 'Editar plantilla' in html
    assert 'Tutela Editable' in html
    assert 'data-abrir-al-cargar="si"' in html


def co_33():
    c = _cliente_admin()
    r = c.get('/gestionar-catalogo/editar/99999', follow_redirects=True)
    assert ctl.MSJ_FA25 in r.get_data(as_text=True)


def co_34():
    orig = Plantilla.cargar_por_id
    llamado = {'si': False}
    def _espia(self, i):
        llamado['si'] = True
        return orig(self, i)
    Plantilla.cargar_por_id = _espia
    try:
        c = _cliente_admin()
        for malo in ('abc', '-5', '1.5'):
            r = c.get(f'/gestionar-catalogo/editar/{malo}', follow_redirects=True)
            assert ctl.MSJ_FA25 in r.get_data(as_text=True)
        assert not llamado['si']
    finally:
        Plantilla.cargar_por_id = orig


def co_35():
    c = _cliente_admin()
    r = c.get('/gestionar-catalogo/editar/0', follow_redirects=True)
    assert ctl.MSJ_FA25 in r.get_data(as_text=True)


def co_36():
    orig = Plantilla.cargar_por_id
    Plantilla.cargar_por_id = lambda self, i: (False, Plantilla.ERROR_BD)
    try:
        c = _cliente_admin()
        r = c.get('/gestionar-catalogo/editar/1', follow_redirects=True)
        assert ctl.MSJ_FA01 in r.get_data(as_text=True)
    finally:
        Plantilla.cargar_por_id = orig


def co_37():
    orig = Plantilla.cargar_por_id
    def _boom(self, i):
        raise RuntimeError("Fallo al abrir")
    Plantilla.cargar_por_id = _boom
    try:
        c = _cliente_admin()
        r = c.get('/gestionar-catalogo/editar/1', follow_redirects=True)
        assert ctl.MSJ_FA01 in r.get_data(as_text=True)
    finally:
        Plantilla.cargar_por_id = orig


# ── GRUPO 5: GUARDAR EDICIÓN (CO-38 a CO-51) ─────────────────
def co_38():
    p = _insertar_plantilla(nombre='Original', version='1.0')
    w_orig, port_orig = p.archivo_word, p.portada
    c = _cliente_admin()
    r = c.post(
        f'/gestionar-catalogo/editar/{p.id}/guardar',
        data=_datos_validos(nombre='Editada Sin Archivos', version='1.1', word=None, portada=None),
        content_type='multipart/form-data',
        follow_redirects=True,
    )
    html = r.get_data(as_text=True)
    assert ctl.MSJ_FP02 in html and 'Editada Sin Archivos' in html
    assert os.path.isfile(os.path.join(WORD_TEMP, w_orig))
    assert os.path.isfile(os.path.join(PORTADAS_TEMP, port_orig))


def co_39():
    p = _insertar_plantilla(nombre='Reemplazo Word', version='1.0')
    w_orig, port_orig = p.archivo_word, p.portada
    c = _cliente_admin()
    r = c.post(
        f'/gestionar-catalogo/editar/{p.id}/guardar',
        data=_datos_validos(nombre='Reemplazo Word', version='1.0', word='nuevo.docx', portada=None),
        content_type='multipart/form-data',
    )
    assert r.status_code == 302
    assert not os.path.exists(os.path.join(WORD_TEMP, w_orig))
    assert len(os.listdir(WORD_TEMP)) == 1
    assert os.path.isfile(os.path.join(PORTADAS_TEMP, port_orig))


def co_40():
    p = _insertar_plantilla(nombre='Reemplazo Ambos', version='1.0')
    w_orig, port_orig = p.archivo_word, p.portada
    c = _cliente_admin()
    r = c.post(
        f'/gestionar-catalogo/editar/{p.id}/guardar',
        data=_datos_validos(nombre='Reemplazo Ambos', version='1.0', word='nuevo.docx', portada='nueva.png'),
        content_type='multipart/form-data',
    )
    assert r.status_code == 302
    assert not os.path.exists(os.path.join(WORD_TEMP, w_orig))
    assert not os.path.exists(os.path.join(PORTADAS_TEMP, port_orig))
    assert len(os.listdir(WORD_TEMP)) == 1 and len(os.listdir(PORTADAS_TEMP)) == 1


def co_41():
    p = _insertar_plantilla()
    c = _cliente_admin()
    r = c.post(
        f'/gestionar-catalogo/editar/{p.id}/guardar',
        data=_datos_validos(precio='0', word='nuevo.docx', portada=None),
        content_type='multipart/form-data',
    )
    assert r.status_code == 200 and ctl.MSJ_FA22 in r.get_data(as_text=True)


def co_42():
    p = _insertar_plantilla()
    c = _cliente_admin()
    r = c.post(
        f'/gestionar-catalogo/editar/{p.id}/guardar',
        data=_datos_validos(precio='0', word=None, portada=None),
        content_type='multipart/form-data',
    )
    assert r.status_code == 200 and ctl.MSJ_FA22 not in r.get_data(as_text=True)


def co_43():
    p1 = _insertar_plantilla(nombre='Plantilla Uno', version='1.0')
    p2 = _insertar_plantilla(nombre='Plantilla Dos', version='2.0')
    c = _cliente_admin()
    r = c.post(
        f'/gestionar-catalogo/editar/{p2.id}/guardar',
        data=_datos_validos(nombre=p1.nombre, version=p1.version, word=None, portada=None),
        content_type='multipart/form-data',
    )
    assert r.status_code == 200 and ctl.MSJ_FA23 in r.get_data(as_text=True)


def co_44():
    p = _insertar_plantilla()
    w_orig, port_orig = p.archivo_word, p.portada
    orig = Plantilla.actualizar
    Plantilla.actualizar = lambda self: (False, Plantilla.ERROR_BD)
    try:
        c = _cliente_admin()
        r = c.post(
            f'/gestionar-catalogo/editar/{p.id}/guardar',
            data=_datos_validos(word='nuevo.docx', portada='nueva.jpg'),
            content_type='multipart/form-data',
        )
        assert r.status_code == 200 and ctl.MSJ_FA26 in r.get_data(as_text=True)
        assert os.listdir(WORD_TEMP) == [w_orig]
        assert os.listdir(PORTADAS_TEMP) == [port_orig]
    finally:
        Plantilla.actualizar = orig


def co_45():
    p = _insertar_plantilla()
    w_orig = p.archivo_word
    orig = Plantilla.actualizar
    Plantilla.actualizar = lambda self: (False, Plantilla.NO_EXISTE)
    try:
        c = _cliente_admin()
        r = c.post(
            f'/gestionar-catalogo/editar/{p.id}/guardar',
            data=_datos_validos(word='nuevo.docx', portada=None),
            content_type='multipart/form-data',
            follow_redirects=True,
        )
        assert ctl.MSJ_FA25 in r.get_data(as_text=True)
        assert os.listdir(WORD_TEMP) == [w_orig]
    finally:
        Plantilla.actualizar = orig


def co_46():
    p1 = _insertar_plantilla(nombre='Conc Uno', version='1.0')
    p2 = _insertar_plantilla(nombre='Conc Dos', version='2.0')
    antes_w = set(os.listdir(WORD_TEMP))
    orig_val = Plantilla.validar_todo
    Plantilla.validar_todo = lambda self, *a, **kw: (True, {})
    try:
        c = _cliente_admin()
        r = c.post(
            f'/gestionar-catalogo/editar/{p2.id}/guardar',
            data=_datos_validos(nombre=p1.nombre, version=p1.version, word='nuevo.docx', portada=None),
            content_type='multipart/form-data',
        )
        assert r.status_code == 200 and ctl.MSJ_FA23 in r.get_data(as_text=True)
        assert set(os.listdir(WORD_TEMP)) == antes_w
    finally:
        Plantilla.validar_todo = orig_val


def co_47():
    p = _insertar_plantilla()
    orig = Plantilla.validar_todo
    Plantilla.validar_todo = lambda self, *a, **kw: (False, {'servidor': Plantilla.ERROR_BD})
    try:
        c = _cliente_admin()
        r = c.post(
            f'/gestionar-catalogo/editar/{p.id}/guardar',
            data=_datos_validos(word=None, portada=None),
            content_type='multipart/form-data',
        )
        assert r.status_code == 200 and ctl.MSJ_FA26 in r.get_data(as_text=True)
    finally:
        Plantilla.validar_todo = orig


def co_48():
    p = _insertar_plantilla()
    w_orig, port_orig = p.archivo_word, p.portada
    orig = ctl._guardar_archivo
    llamadas = {'n': 0}
    def _falla_segundo(archivo, carpeta, nombre):
        llamadas['n'] += 1
        if llamadas['n'] == 2:
            return False
        return orig(archivo, carpeta, nombre)
    ctl._guardar_archivo = _falla_segundo
    try:
        c = _cliente_admin()
        r = c.post(
            f'/gestionar-catalogo/editar/{p.id}/guardar',
            data=_datos_validos(word='nuevo.docx', portada='nueva.jpg'),
            content_type='multipart/form-data',
        )
        assert r.status_code == 200 and ctl.MSJ_FA26 in r.get_data(as_text=True)
        assert os.listdir(WORD_TEMP) == [w_orig]
        assert os.listdir(PORTADAS_TEMP) == [port_orig]
    finally:
        ctl._guardar_archivo = orig


def co_49():
    c = _cliente_admin()
    for id_malo in ('abc', '99999'):
        r = c.post(f'/gestionar-catalogo/editar/{id_malo}/guardar', data=_datos_validos(word=None, portada=None), follow_redirects=True)
        assert ctl.MSJ_FA25 in r.get_data(as_text=True)


def co_50():
    p = _insertar_plantilla()
    w_orig = p.archivo_word
    orig = Plantilla.actualizar
    estaba_antes = {'si': False}
    def _espia(self):
        estaba_antes['si'] = os.path.isfile(os.path.join(WORD_TEMP, w_orig))
        return orig(self)
    Plantilla.actualizar = _espia
    try:
        c = _cliente_admin()
        r = c.post(
            f'/gestionar-catalogo/editar/{p.id}/guardar',
            data=_datos_validos(word='nuevo.docx', portada=None),
            content_type='multipart/form-data',
        )
        assert r.status_code == 302
        assert estaba_antes['si'] is True
        assert not os.path.exists(os.path.join(WORD_TEMP, w_orig))
    finally:
        Plantilla.actualizar = orig


def co_51():
    p = _insertar_plantilla()
    w_orig = p.archivo_word
    orig = Plantilla.actualizar
    def _boom(self):
        raise RuntimeError("Error inesperado en actualizar")
    Plantilla.actualizar = _boom
    try:
        c = _cliente_admin()
        r = c.post(
            f'/gestionar-catalogo/editar/{p.id}/guardar',
            data=_datos_validos(word='nuevo.docx', portada=None),
            content_type='multipart/form-data',
            follow_redirects=True,
        )
        assert ctl.MSJ_FA01 in r.get_data(as_text=True)
        assert os.listdir(WORD_TEMP) == [w_orig]
    finally:
        Plantilla.actualizar = orig


# ── GRUPO 6: CAMBIAR ESTADO (CO-52 a CO-58) ──────────────────
def co_52():
    p = _insertar_plantilla(nombre='Tutela Estado', version='1.0', estado='ACTIVO')
    c = _cliente_admin()
    r = c.post(f'/gestionar-catalogo/estado/{p.id}', follow_redirects=True)
    esperado = ctl.MSJ_FP03.format(nombre='Tutela Estado', version='1.0', estado='INACTIVO')
    assert esperado in r.get_data(as_text=True)


def co_53():
    p = _insertar_plantilla(nombre='Tutela Estado', version='1.0', estado='INACTIVO')
    c = _cliente_admin()
    r = c.post(f'/gestionar-catalogo/estado/{p.id}', follow_redirects=True)
    esperado = ctl.MSJ_FP03.format(nombre='Tutela Estado', version='1.0', estado='ACTIVO')
    assert esperado in r.get_data(as_text=True)


def co_54():
    p = _insertar_plantilla()
    c = _cliente_admin()
    r = c.get(f'/gestionar-catalogo/estado/{p.id}')
    assert r.status_code == 405


def co_55():
    orig = Plantilla.cargar_por_id
    llamado = {'si': False}
    def _espia(self, i):
        llamado['si'] = True
        return orig(self, i)
    Plantilla.cargar_por_id = _espia
    try:
        c = _cliente_admin()
        for malo in ('xyz', '-1', '3.14'):
            r = c.post(f'/gestionar-catalogo/estado/{malo}', follow_redirects=True)
            assert ctl.MSJ_FA27 in r.get_data(as_text=True)
        assert not llamado['si']
    finally:
        Plantilla.cargar_por_id = orig


def co_56():
    c = _cliente_admin()
    r = c.post('/gestionar-catalogo/estado/99999', follow_redirects=True)
    assert ctl.MSJ_FA27 in r.get_data(as_text=True)


def co_57():
    p = _insertar_plantilla()
    orig = Plantilla.cambiar_estado
    Plantilla.cambiar_estado = lambda self: (False, Plantilla.ERROR_BD)
    try:
        c = _cliente_admin()
        r = c.post(f'/gestionar-catalogo/estado/{p.id}', follow_redirects=True)
        assert ctl.MSJ_FA28 in r.get_data(as_text=True)
    finally:
        Plantilla.cambiar_estado = orig


def co_58():
    p = _insertar_plantilla()
    orig = Plantilla.cambiar_estado
    def _boom(self):
        raise RuntimeError("Error estado")
    Plantilla.cambiar_estado = _boom
    try:
        c = _cliente_admin()
        r = c.post(f'/gestionar-catalogo/estado/{p.id}', follow_redirects=True)
        assert ctl.MSJ_FA01 in r.get_data(as_text=True)
    finally:
        Plantilla.cambiar_estado = orig


# ── GRUPO 7: AUXILIARES, RUTAS, MENSAJES Y AISLAMIENTO (CO-59 a CO-67) ─
def co_59():
    assert ctl._convertir_id('15') == 15
    assert ctl._convertir_id('0') == 0
    for inv in ('', 'abc', '-1', '1.2', ' 5 ', None):
        assert ctl._convertir_id(inv) is None


def co_60():
    n1 = ctl._nombre_unico('archivo.DOCX')
    n2 = ctl._nombre_unico('archivo.DOCX')
    assert n1 != n2
    assert re.fullmatch(r'[0-9a-f]{32}\.docx', n1)


def co_61():
    with app.test_request_context(
        '/gestionar-catalogo/registrar',
        method='POST',
        data={'archivo_word': (io.BytesIO(b'1234567890'), 'prueba.docx')},
        content_type='multipart/form-data',
    ):
        fs, info = ctl._leer_archivo('archivo_word')
        assert info == ('prueba.docx', 10)
        assert fs.stream.tell() == 0


def co_62():
    with app.test_request_context('/gestionar-catalogo/registrar', method='POST', data={'nombre': '  Tutela Mayus  ', 'version': ' 1.0 '}):
        datos = ctl._leer_formulario()
        assert datos['nombre'] == '  Tutela Mayus  '
        assert datos['version'] == ' 1.0 '


def co_63():
    from werkzeug.datastructures import FileStorage
    sub = os.path.join(CARPETA_TEMP, 'nueva_subcarpeta')
    fs = FileStorage(stream=io.BytesIO(b'hola'), filename='a.docx')
    assert ctl._guardar_archivo(fs, sub, 'ok.docx') is True
    assert os.path.isfile(os.path.join(sub, 'ok.docx'))
    archivo_bloqueo = os.path.join(CARPETA_TEMP, 'soy_archivo.txt')
    with open(archivo_bloqueo, 'wb') as f:
        f.write(b'x')
    fs2 = FileStorage(stream=io.BytesIO(b'hola'), filename='b.docx')
    assert ctl._guardar_archivo(fs2, archivo_bloqueo, 'no.docx') is False


def co_64():
    ruta = os.path.join(WORD_TEMP, 'borrarme.docx')
    with open(ruta, 'wb') as f:
        f.write(b'x')
    ctl._borrar_archivo(WORD_TEMP, '../borrarme.docx')
    assert not os.path.exists(ruta)
    ctl._borrar_archivo(WORD_TEMP, 'no_existe.docx')


def co_65():
    reglas = [r for r in app.url_map.iter_rules() if r.endpoint.startswith('catalogo.')]
    assert len(reglas) == 5
    for r in reglas:
        assert 'eliminar' not in r.rule.lower() and 'DELETE' not in r.methods


def co_66():
    assert ctl.MSJ_FA01 == 'No fue posible cargar el módulo. Intente nuevamente o comuníquese con soporte'
    assert ctl.MSJ_FA02 == 'No fue posible consultar las plantillas. Intente nuevamente o comuníquese con soporte'
    assert ctl.MSJ_FA22 == 'Vuelva a seleccionar el archivo'
    assert ctl.MSJ_FA23 == 'Ya existe una plantilla con ese nombre y esa versión. Cambie el nombre o la versión'
    assert ctl.MSJ_FA24 == 'No fue posible guardar la plantilla. Intente nuevamente o comuníquese con soporte'
    assert ctl.MSJ_FA25 == 'La plantilla solicitada no existe'
    assert ctl.MSJ_FA26 == 'No fue posible guardar los cambios. Intente nuevamente o comuníquese con soporte'
    assert ctl.MSJ_FA27 == 'La plantilla solicitada no existe'
    assert ctl.MSJ_FA28 == 'No fue posible cambiar el estado. Intente nuevamente o comuníquese con soporte'
    assert ctl.MSJ_FP01 == 'Plantilla registrada correctamente'
    assert ctl.MSJ_FP02 == 'Plantilla actualizada correctamente'
    assert ctl.MSJ_FP03 == 'La plantilla {nombre} versión {version} cambió su estado a {estado}'


def co_67():
    assert _snapshot_estado_real() == SNAPSHOT_INICIAL


CASOS = [
    ('CO-01', 'listado sin sesión', co_01),
    ('CO-02', 'listado con rol CLIENTE', co_02),
    ('CO-03', 'registrar sin sesión con formulario válido', co_03),
    ('CO-04', 'abrir_edicion con rol CLIENTE', co_04),
    ('CO-05', 'guardar_edicion sin sesión', co_05),
    ('CO-06', 'cambiar_estado con rol CLIENTE', co_06),
    ('CO-07', 'Listado sin filtros y datos base para la Vista', co_07),
    ('CO-08', 'Filtros combinados se aplican y conservan', co_08),
    ('CO-09', 'Categoría o estado inválidos se tratan como Todas/Todos', co_09),
    ('CO-10', 'Nombre del filtro se entrega sin espacios en extremos', co_10),
    ('CO-11', 'Formato de precio, fecha y existencia de portada', co_11),
    ('CO-12', 'Filtro sin coincidencias', co_12),
    ('CO-13', 'Encabezados anti-caché', co_13),
    ('CO-14', 'listar responde ERROR_BD (FA-02)', co_14),
    ('CO-15', 'Error inesperado al listar (FA-01)', co_15),
    ('CO-16', 'Registro correcto: redirección, FP-01 y fila', co_16),
    ('CO-17', 'Archivos guardados con nombre único en carpeta correcta', co_17),
    ('CO-18', 'Extensiones en mayúsculas válidas y guardadas en minúsculas', co_18),
    ('CO-19', 'No cambia mayúsculas ni tildes de nombre y versión', co_19),
    ('CO-20', 'Mismo nombre con otra versión permitido', co_20),
    ('CO-21', 'Archivos en el límite exacto de tamaño válidos', co_21),
    ('CO-22', 'Formulario vacío: los 8 errores obligatorios y FA-22', co_22),
    ('CO-23', 'Conserva lo digitado y devuelve errores por campo', co_23),
    ('CO-24', 'Archivos con extensión no permitida', co_24),
    ('CO-25', 'Archivos que superan el tamaño máximo', co_25),
    ('CO-26', 'Duplicado detectado por el Modelo (FA-23)', co_26),
    ('CO-27', 'validar_todo reporta falla técnica (FA-24)', co_27),
    ('CO-28', 'registrar responde DUPLICADA y borra archivos nuevos', co_28),
    ('CO-29', 'registrar responde ERROR_BD y borra archivos nuevos', co_29),
    ('CO-30', 'Falla al guardar portada: borra el Word ya guardado', co_30),
    ('CO-31', 'Error inesperado tras guardar archivos (FA-01 y limpieza)', co_31),
    ('CO-32', 'Abrir edición de plantilla existente', co_32),
    ('CO-33', 'Abrir edición de plantilla inexistente (FA-25)', co_33),
    ('CO-34', 'Números alterados en edición no llegan al Modelo', co_34),
    ('CO-35', 'Número 0 es válido como texto pero responde FA-25', co_35),
    ('CO-36', 'cargar_por_id responde ERROR_BD (FA-01)', co_36),
    ('CO-37', 'Error inesperado al abrir edición (FA-01)', co_37),
    ('CO-38', 'Editar solo datos sin archivos nuevos', co_38),
    ('CO-39', 'Reemplazar solo el Word borra el anterior y conserva portada', co_39),
    ('CO-40', 'Reemplazar los dos archivos borra ambos anteriores', co_40),
    ('CO-41', 'Rechazo al editar con archivo seleccionado avisa FA-22', co_41),
    ('CO-42', 'Rechazo al editar sin archivos no avisa FA-22', co_42),
    ('CO-43', 'Duplicado con otra plantilla al editar (FA-23)', co_43),
    ('CO-44', 'actualizar responde ERROR_BD (FA-26) y conserva originales', co_44),
    ('CO-45', 'actualizar responde NO_EXISTE (FA-25) y borra archivo nuevo', co_45),
    ('CO-46', 'actualizar responde DUPLICADA (concurrencia) y borra archivo nuevo', co_46),
    ('CO-47', 'validar_todo reporta falla técnica al editar (FA-26)', co_47),
    ('CO-48', 'Falla al guardar segundo archivo nuevo en edición: borra el primero', co_48),
    ('CO-49', 'Números alterados o inexistentes al guardar edición (FA-25)', co_49),
    ('CO-50', 'Archivo anterior se borra solo DESPUÉS de actualizar con éxito (RN53)', co_50),
    ('CO-51', 'Error inesperado al guardar edición (FA-01 y limpieza)', co_51),
    ('CO-52', 'ACTIVO pasa a INACTIVO con mensaje FP-03', co_52),
    ('CO-53', 'INACTIVO pasa a ACTIVO con mensaje FP-03', co_53),
    ('CO-54', 'Cambiar estado solo acepta POST (405 en GET)', co_54),
    ('CO-55', 'Números alterados en cambiar_estado no llegan al Modelo', co_55),
    ('CO-56', 'Plantilla inexistente en cambiar_estado (FA-27)', co_56),
    ('CO-57', 'cambiar_estado responde ERROR_BD (FA-28)', co_57),
    ('CO-58', 'Error inesperado en cambiar_estado (FA-01)', co_58),
    ('CO-59', '_convertir_id (DD-C2, DD-C3)', co_59),
    ('CO-60', '_nombre_unico genera nombres hexadecimales únicos', co_60),
    ('CO-61', '_leer_archivo mide tamaño y devuelve cursor al inicio', co_61),
    ('CO-62', '_leer_formulario conserva espacios y mayúsculas', co_62),
    ('CO-63', '_guardar_archivo crea carpeta y no lanza error al fallar', co_63),
    ('CO-64', '_borrar_archivo seguro con basename y sin excepciones', co_64),
    ('CO-65', 'Exactamente 5 rutas y ninguna de eliminación (RN58)', co_65),
    ('CO-66', 'Constantes de mensajes idénticas al CU-04 letra por letra', co_66),
    ('CO-67', 'La base de datos y carpetas reales no fueron modificadas', co_67),
]


def ejecutar_suite():
    try:
        for codigo, titulo, fn in CASOS:
            caso(codigo, titulo, fn)
        aprobados = sum(1 for _, ok, _ in RESULTADOS if ok)
        total = len(RESULTADOS)
        print(f"\nRESUMEN: {aprobados}/{total} casos OK")
        if aprobados != total:
            sys.exit(1)
    finally:
        db_config.RUTA_BD = RUTA_BD_REAL
        db_conexion.RUTA_BD = RUTA_BD_REAL
        ctl.RUTA_WORD_PRIVADA = RUTA_WORD_REAL
        ctl.RUTA_PORTADAS = RUTA_PORTADAS_REAL
        shutil.rmtree(CARPETA_TEMP, ignore_errors=True)


if __name__ == '__main__':
    ejecutar_suite()

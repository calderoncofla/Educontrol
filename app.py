import re
import sqlite3
from datetime import date
from flask import Flask, render_template_string, request, redirect, url_for, flash, abort
from base_datos import conectar, crear_base_datos

app = Flask(__name__)
app.secret_key = 'educontrol-local-cambiar-antes-de-publicar'
crear_base_datos()


# FRAN: Diseño moderno de EduControl Docente.
# Solo modifica la apariencia, no las funciones ni la base de datos.

STYLE = '''
<style>
* {
    box-sizing: border-box;
}

body {
    font-family: "Segoe UI", Arial, sans-serif;
    background: #f1f5f9;
    color: #1e293b;
    margin: 0;
    min-height: 100vh;
}

header {
    background: linear-gradient(120deg, #0f172a, #0f766e);
    color: white;
    padding: 30px 5%;
    box-shadow: 0 4px 16px rgba(0,0,0,.12);
}

header h1 {
    margin: 0 0 8px;
    font-size: 30px;
    font-weight: 750;
}

nav {
    background: #123b48;
    padding: 14px 5%;
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
}

nav a {
    color: white;
    text-decoration: none;
    font-weight: 600;
    font-size: 14px;
    padding: 10px 14px;
    border-radius: 9px;
    transition: .2s;
}

nav a:hover {
    background: #14b8a6;
    color: #062b2b;
}

main {
    max-width: 1250px;
    margin: 35px auto;
    padding: 0 20px;
}

.card {
    background: white;
    padding: 28px;
    border-radius: 18px;
    margin: 20px 0;
    box-shadow: 0 6px 24px rgba(15,23,42,.06);
    border: 1px solid #e5edf2;
}

.grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px,1fr));
    gap: 20px;
}

label {
    display: block;
    font-weight: 600;
    margin: 14px 0 7px;
}

input, select, textarea {
    padding: 12px;
    border: 1px solid #cbd5e1;
    border-radius: 9px;
    width: 100%;
    max-width: 420px;
    font: inherit;
    background: white;
}

input:focus, select:focus, textarea:focus {
    outline: none;
    border-color: #0d9488;
    box-shadow: 0 0 0 3px rgba(13,148,136,.12);
}

button, .btn {
    display: inline-block;
    background: #0f766e;
    color: white;
    border: 0;
    border-radius: 10px;
    padding: 12px 18px;
    cursor: pointer;
    text-decoration: none;
    font-size: 14px;
    font-weight: 600;
    margin: 5px 5px 5px 0;
    transition: .2s;
}

button:hover, .btn:hover {
    background: #115e59;
    transform: translateY(-1px);
}

button.danger {
    background: #dc2626;
}

button.danger:hover {
    background: #b91c1c;
}

.btn.secondary {
    background: #64748b;
}

table {
    border-collapse: collapse;
    width: 100%;
    background: white;
}

th, td {
    border-bottom: 1px solid #e2e8f0;
    padding: 14px;
    text-align: left;
}

th {
    background: #e0f2f1;
    color: #134e4a;
    font-weight: 700;
}

tr:hover td {
    background: #f8fafc;
}

.notice {
    background: #fef3c7;
    border-left: 4px solid #f59e0b;
    padding: 15px;
    border-radius: 9px;
    margin: 15px 0;
}

.small {
    font-size: 13px;
    color: #64748b;
}

.score {
    font-size: 36px;
    font-weight: 800;
    color: #0f766e;
}

.scroll {
    overflow-x: auto;
}

@media (max-width: 700px) {
    header {
        padding: 24px 5%;
    }

    header h1 {
        font-size: 24px;
    }

    nav {
        gap: 5px;
    }

    nav a {
        font-size: 13px;
        padding: 8px;
    }

    main {
        margin: 20px auto;
        padding: 0 12px;
    }

    .card {
        padding: 18px;
    }
}    

/* FRAN: Nuevo menú lateral de EduControl Docente. */

body {
    padding-left: 245px;
}

header {
    padding: 25px 35px;
}

nav {
    position: fixed;
    top: 0;
    left: 0;
    width: 245px;
    height: 100vh;
    background: linear-gradient(180deg, #102f3c, #0f766e);
    display: flex;
    flex-direction: column;
    flex-wrap: nowrap;
    gap: 7px;
    padding: 35px 14px;
    overflow-y: auto;
    z-index: 100;
    box-shadow: 4px 0 18px rgba(0,0,0,.12);
}

nav a {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 13px 14px;
    border-radius: 10px;
    color: white;
    font-size: 14px;
}

nav a:hover {
    background: rgba(255,255,255,.17);
    color: white;
}

nav a.activo {
    background: #14b8a6;
    color: #062e32;
}

main {
    max-width: 1350px;
    margin: 30px auto;
}

@media (max-width: 850px) {
    body {
        padding-left: 0;
    }

    nav {
        position: relative;
        width: 100%;
        height: auto;
        flex-direction: row;
        flex-wrap: wrap;
        padding: 12px;
    }

    nav a {
        padding: 10px;
    }
}    
   
/* FRAN: Cuadritos pequeños para registrar asistencia. */
.cuadro-asistencia {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 20px !important;
    height: 20px !important;
    min-width: 20px;
    min-height: 20px;
    padding: 0 !important;
    background: #e5e7eb;
    border: 2px solid #cbd5e1;
    border-radius: 4px;
    color: transparent;
    font-size: 13px;
    font-weight: bold;
    line-height: 1;
    transition: 0.2s;
}

/* FRAN: Ocultar el botón de radio original.
   Se mostrará únicamente el cuadrito personalizado. */
.opcion-asistencia input[type="radio"] {
    position: absolute !important;
    opacity: 0 !important;
    width: 0 !important;
    height: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
    appearance: none !important;
}

.opcion-presente input:checked + .cuadro-asistencia {
    background: #138568;
}

.opcion-ausente input:checked + .cuadro-asistencia {
    background: #d45a57;
}

.opcion-tardia input:checked + .cuadro-asistencia {
    background: #bd842b;
}

.opcion-justificada input:checked + .cuadro-asistencia {
    background: #4679bc;
}

/* FRAN: Mantener el cuadrito centrado. */
.opcion-asistencia {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    position: relative;
    cursor: pointer;
}
/* FRAN: Tabla compacta para registrar calificaciones. */
.tabla-notas {
    width: 100%;
    border-collapse: collapse;
}

.tabla-notas th,
.tabla-notas td {
    padding: 7px 10px;
    border-bottom: 1px solid #e5e7eb;
}

.tabla-notas input[type="number"] {
    width: 95px;
    max-width: 100%;
    padding: 7px;
    text-align: center;
}

.aporte-nota {
    color: #138568;
    font-weight: bold;
}

.resumen-actividad {
    padding: 10px 14px;
    background: #e8f5f2;
    border-radius: 8px;
    margin-bottom: 12px;
}
/* FRAN: Tabla compacta de calificaciones. */
.tabla-notas {
    width: 100%;
    border-collapse: collapse;
}

.tabla-notas th,
.tabla-notas td {
    padding: 6px 10px;
    border-bottom: 1px solid #e5e7eb;
}

.tabla-notas input[type="number"] {
    width: 85px;
    max-width: 100%;
    padding: 5px 7px;
    text-align: center;
}

.aporte-nota {
    color: #138568;
    font-weight: bold;
}

.resumen-actividad {
    padding: 10px 14px;
    background: #e8f5f2;
    border-radius: 8px;
    margin-bottom: 12px;
}
/* ==========================================
   FRAN: NUEVO DISEÑO ADMINISTRATIVO MODERNO
   EduControl Docente
   ========================================== */

:root {
    --azul-marino: #142744;
    --azul-principal: #3478f6;
    --azul-claro: #eaf1ff;
    --fondo: #f1f5fa;
    --texto: #1e293b;
    --borde: #e2e8f0;
    --verde: #0c9d83;
}

body {
    background: var(--fondo);
    color: var(--texto);
    font-family: "Segoe UI", Arial, sans-serif;
    padding-left: 260px;
}

/* FRAN: Encabezado profesional. */

header {
    background: white;
    color: var(--azul-marino);
    padding: 22px 32px;
    border-bottom: 1px solid var(--borde);
    box-shadow: 0 2px 10px rgba(20,39,68,.04);
}

header h1 {
    font-size: 26px;
    font-weight: 750;
    margin-bottom: 5px;
}

header div {
    color: #64748b;
    font-size: 14px;
}

/* FRAN: Menú lateral administrativo. */

nav {
    width: 260px;
    background: linear-gradient(
        180deg, #142744, #1c3557
    );
    padding: 24px 14px;
    gap: 7px;
    box-shadow: 4px 0 20px rgba(20,39,68,.10);
}

nav::before {
    content: "EDUCONTROL";
    display: block;
    color: white;
    font-size: 21px;
    font-weight: 800;
    letter-spacing: 2px;
    padding: 10px 14px 25px;
}

nav a {
    color: #cbd8eb;
    font-size: 14px;
    font-weight: 600;
    padding: 14px 16px;
    border-radius: 8px;
    transition: background .2s;
}

nav a:hover {
    background: #29466d;
    color: white;
}

nav a.activo {
    background: var(--azul-principal);
    color: white;
}

/* FRAN: Área principal. */

main {
    max-width: 1600px;
    margin: 25px auto;
    padding: 0 30px;
}

h2 {
    color: var(--azul-marino);
    font-size: 28px;
    font-weight: 750;
}

h3 {
    color: var(--azul-marino);
}

.card {
    background: white;
    border: 1px solid var(--borde);
    border-radius: 14px;
    padding: 25px;
    box-shadow: 0 4px 15px rgba(20,39,68,.04);
}

.grid {
    gap: 20px;
}

/* FRAN: Botones modernos. */

button, .btn {
    background: var(--azul-principal);
    color: white;
    border-radius: 8px;
    padding: 12px 20px;
    font-weight: 600;
}

button:hover, .btn:hover {
    background: #245ac2;
}

button.danger,
button.btn-eliminar {
    background: #dc2626;
}

button:disabled {
    background: #cbd5e1;
    color: #64748b;
    cursor: not-allowed;
    transform: none;
}

/* FRAN: Formularios. */

input, select, textarea {
    border: 1px solid #d4deeb;
    border-radius: 8px;
    color: var(--texto);
}

input:focus,
select:focus,
textarea:focus {
    border-color: var(--azul-principal);
    box-shadow: 0 0 0 3px rgba(52,120,246,.12);
}

/* FRAN: Tablas administrativas. */

table {
    border-collapse: collapse;
    width: 100%;
}

th {
    background: #eaf1ff;
    color: #24466f;
    font-weight: 700;
    font-size: 13px;
}

td {
    font-size: 14px;
    border-bottom: 1px solid var(--borde);
}

tr:hover td {
    background: #f3f7ff;
}

.score {
    color: var(--azul-principal);
    font-size: 38px;
    font-weight: 800;
}

.aporte-nota {
    color: var(--verde);
}

.resumen-actividad {
    background: var(--azul-claro);
}

/* FRAN: Accesibilidad de asistencia. */

.opcion-asistencia input:checked
+ .cuadro-asistencia {
    color: white;
}

.opcion-asistencia input:focus-visible
+ .cuadro-asistencia {
    outline: 2px solid var(--azul-principal);
    outline-offset: 3px;
}

/* FRAN: Diseño adaptable a pantallas pequeñas. */

@media (max-width: 850px) {

    body {
        padding-left: 0;
    }

    nav {
        position: relative;
        width: 100%;
        height: auto;
        flex-direction: row;
        flex-wrap: wrap;
    }

    nav::before {
        width: 100%;
        padding: 8px;
    }

    main {
        padding: 0 15px;
    }

    header {
        padding: 20px;
    }

    .card {
        padding: 18px;
    }
}

/* FRAN: FIN DEL NUEVO DISEÑO */
</style>
'''


# FRAN: Estructura principal de EduControl Docente.
# Conservamos las rutas originales y agregamos iconos al menú.

SHELL = '''
<!doctype html>
<html lang="es">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>EduControl Docente</title>
''' + STYLE + '''
</head>
<body>

<header>
    <h1>🎓 EduControl Docente</h1>
    <div>Gestión académica local · Informática</div>
</header>

<nav>
    <a href="/">🏠 Inicio</a>
    <a href="/secciones">🏫 Secciones</a>
    <a href="/estudiantes">👩‍🎓 Estudiantes</a>
    <a href="/asistencia">📋 Asistencia</a>
    <a href="/periodos">📊 Períodos y porcentajes</a>
    <a href="/actividades">📝 Actividades</a>
    <!-- FRAN: Acceso directo a la hoja de calificaciones. -->
    <a href="/registro_notas">📒 Hoja de calificaciones</a>
    <a href="/horario">📅 Horario semanal</a>
    <a href="/resumen">📈 Resumen de notas</a>
</nav>

<main>
    {% with mensajes=get_flashed_messages() %}
        {% for m in mensajes %}
            <div class="notice">{{m}}</div>
        {% endfor %}
    {% endwith %}

    {{ contenido|safe }}
</main>

</body>
</html>
'''


def pagina(html, **contexto):
    contenido = render_template_string(html, **contexto)
    return render_template_string(SHELL, contenido=contenido)

def filas(sql, parametros=()):
    with conectar() as db:
        return db.execute(sql, parametros).fetchall()

def secciones_lista():
    return filas('SELECT * FROM secciones ORDER BY CAST(substr(nombre,1,instr(nombre,"-")-1) AS INTEGER), CAST(substr(nombre,instr(nombre,"-")+1) AS INTEGER)')

def periodo_actual():
    anio = date.today().year
    return anio

@app.get('/')
def inicio():
    with conectar() as db:
        secciones=db.execute('SELECT COUNT(*) FROM secciones').fetchone()[0]
        estudiantes=db.execute('SELECT COUNT(*) FROM estudiantes').fetchone()[0]
        actividades=db.execute('SELECT COUNT(*) FROM actividades').fetchone()[0]
    return pagina('''<h2>Panel principal</h2><div class="grid">
    <div class="card"><div class="score">{{s}}</div>Secciones</div>
    <div class="card"><div class="score">{{e}}</div>Estudiantes</div>
    <div class="card"><div class="score">{{a}}</div>Actividades registradas</div></div>
    <div class="card"><h3>Bienvenida al sistema académico</h3><p>Selecciona una opción del menú para comenzar. Los datos se guardan en esta computadora.</p>
    <a class="btn" href="/secciones">Administrar secciones</a><a class="btn" href="/actividades">Registrar actividades</a></div>''',s=secciones,e=estudiantes,a=actividades)

@app.route('/secciones',methods=['GET','POST'])
def secciones():
    if request.method=='POST':
        nombre=request.form.get('nombre','').strip()
        if not re.fullmatch(r'[1-7]-[1-9][0-9]*',nombre):
            flash('Escribe una sección válida, por ejemplo 3-4 o 7-2.')
        else:
            try:
                with conectar() as db:
                    db.execute('INSERT INTO secciones(nombre) VALUES (?)',(nombre,))
                flash('Sección creada correctamente.')
            except sqlite3.IntegrityError:
                flash('Esa sección ya existe.')
        return redirect(url_for('secciones'))
    return pagina('''<h2>Administrar secciones</h2><div class="card"><form method="post"><label>Nueva sección</label>
    <input name="nombre" placeholder="Ejemplo: 3-4" required><button>+ Agregar sección</button></form></div>
    <div class="card"><h3>Secciones registradas</h3><div class="grid">{% for s in secciones %}
    <a class="btn secondary" href="{{url_for('estudiantes',seccion=s.id)}}">Sección {{s.nombre}}</a>
    {% endfor %}</div></div>''',secciones=secciones_lista())

@app.route('/estudiantes',methods=['GET','POST'])
def estudiantes():
    if request.method=='POST':
        nombre=request.form.get('nombre','').strip()
        try: sid=int(request.form.get('seccion_id','0'))
        except ValueError: sid=0
        if not nombre or len(nombre)>150 or not filas('SELECT id FROM secciones WHERE id=?',(sid,)):
            flash('Revisa el nombre (máximo 150 caracteres) y la sección.')
        elif filas('SELECT id FROM estudiantes WHERE seccion_id=? AND nombre=? COLLATE NOCASE',(sid,nombre)):
            flash('Ese estudiante ya existe en la sección.')
        else:
            with conectar() as db:
                db.execute('INSERT INTO estudiantes(nombre,seccion_id) VALUES (?,?)',(nombre,sid))
            flash('Estudiante registrado.')
        return redirect(url_for('estudiantes',seccion=sid))
    try: sid=int(request.args.get('seccion','0'))
    except ValueError: sid=0
    lista=filas('SELECT * FROM estudiantes WHERE seccion_id=? ORDER BY nombre',(sid,)) if sid else []
    return pagina('''<h2>Estudiantes</h2><div class="card"><form method="get"><label>Consultar sección</label>
    <select name="seccion" required><option value="">Seleccionar</option>{% for s in secciones %}<option value="{{s.id}}" {% if s.id==sid %}selected{% endif %}>{{s.nombre}}</option>{% endfor %}</select><button>Ver estudiantes</button></form></div>
    <div class="card"><h3>Registrar estudiante</h3><form method="post"><label>Nombre completo</label><input name="nombre" maxlength="150" required>
    <label>Sección</label><select name="seccion_id" required>{% for s in secciones %}<option value="{{s.id}}" {% if s.id==sid %}selected{% endif %}>{{s.nombre}}</option>{% endfor %}</select><button>Guardar estudiante</button></form></div>
    {% if sid %}<div class="card scroll"><h3>Estudiantes registrados: {{lista|length}}</h3><table><tr><th>N.º</th><th>Nombre</th><th>Acciones</th></tr>
    {% for e in lista %}<tr><td>{{loop.index}}</td><td>{{e.nombre}}</td><td><a class="btn" href="{{url_for('editar_estudiante',id_estudiante=e.id)}}">Editar</a>
    <form style="display:inline" method="post" action="{{url_for('eliminar_estudiante',id_estudiante=e.id)}}" onsubmit="return confirm('¿Eliminar definitivamente a este estudiante y sus calificaciones?')"><button class="danger">Eliminar</button></form></td></tr>{% endfor %}</table></div>{% endif %}''',secciones=secciones_lista(),sid=sid,lista=lista)

@app.route('/registrar_estudiante',methods=['GET','POST'])
def registrar_estudiante():
    return estudiantes()

@app.route('/editar_estudiante/<int:id_estudiante>',methods=['GET','POST'])
def editar_estudiante(id_estudiante):
    estudiante=filas('SELECT * FROM estudiantes WHERE id=?',(id_estudiante,))
    if not estudiante: abort(404)
    e=estudiante[0]
    if request.method=='POST':
        nombre=request.form.get('nombre','').strip()
        if not nombre or len(nombre)>150:
            flash('Nombre inválido.')
        elif filas('SELECT id FROM estudiantes WHERE seccion_id=? AND nombre=? COLLATE NOCASE AND id<>?',(e['seccion_id'],nombre,id_estudiante)):
            flash('Ya existe otro estudiante con ese nombre en la sección.')
        else:
            with conectar() as db:
                db.execute('UPDATE estudiantes SET nombre=? WHERE id=?',(nombre,id_estudiante))
            flash('Nombre actualizado.')
            return redirect(url_for('estudiantes',seccion=e['seccion_id']))
    return pagina('''<div class="card"><h2>Editar estudiante</h2><form method="post"><label>Nombre</label><input name="nombre" maxlength="150" value="{{e.nombre}}" required><button>Guardar cambios</button></form>
    <a href="{{url_for('estudiantes',seccion=e.seccion_id)}}">Cancelar</a></div>''',e=e)

@app.post('/eliminar_estudiante/<int:id_estudiante>')
def eliminar_estudiante(id_estudiante):
    estudiante=filas('SELECT seccion_id FROM estudiantes WHERE id=?',(id_estudiante,))
    if not estudiante: abort(404)
    sid=estudiante[0]['seccion_id']
    with conectar() as db:
        db.execute('DELETE FROM calificaciones WHERE estudiante_id=?',(id_estudiante,))
        db.execute('DELETE FROM estudiantes WHERE id=?',(id_estudiante,))
    flash('Estudiante eliminado. Puedes recuperar la información desde un respaldo previo.')
    return redirect(url_for('estudiantes',seccion=sid))

@app.get('/api/estudiantes/<seccion>')
def consultar_estudiantes(seccion):
    return {'estudiantes':[dict(x) for x in filas('SELECT e.id,e.nombre FROM estudiantes e JOIN secciones s ON e.seccion_id=s.id WHERE s.nombre=? ORDER BY e.nombre',(seccion,))]}

@app.route('/periodos',methods=['GET','POST'])
def periodos():
    if request.method=='POST':
        try:
            anio=int(request.form.get('anio','0')); numero=int(request.form.get('numero','0'))
            if not 2020<=anio<=2100 or numero not in (1,2): raise ValueError
            with conectar() as db:
                db.execute('INSERT OR IGNORE INTO periodos(anio,numero) VALUES (?,?)',(anio,numero))
            flash('Período disponible.')
        except ValueError: flash('Año o período inválido.')
        return redirect(url_for('periodos'))
    ps=filas('SELECT * FROM periodos ORDER BY anio DESC,numero')
    return pagina('''<h2>Períodos académicos</h2><div class="card"><form method="post"><label>Año lectivo</label><input name="anio" type="number" min="2020" max="2100" value="{{anio}}" required>
    <label>Período</label><select name="numero"><option value="1">Primero</option><option value="2">Segundo</option></select><button>Crear período</button></form></div>
    <div class="card"><h3>Configurar categorías de evaluación</h3><p class="small">Los porcentajes de las categorías deben sumar 100% antes de completar la evaluación del período.</p>
    {% for p in ps %}<p><a class="btn" href="{{url_for('categorias',periodo_id=p.id)}}">{{p.anio}} · Período {{p.numero}}</a></p>{% endfor %}</div>''',anio=periodo_actual(),ps=ps)

# ==========================================================
# FRAN: ADMINISTRACIÓN DE CATEGORÍAS Y PORCENTAJES
# Permite agregar, editar y eliminar categorías.
# Protege las actividades y calificaciones existentes.
# ==========================================================

@app.route('/categorias/<int:periodo_id>', methods=['GET', 'POST'])
def categorias(periodo_id):

    import math

    ps = filas(
        'SELECT * FROM periodos WHERE id=?',
        (periodo_id,)
    )

    if not ps:
        abort(404)

    if request.method == 'POST':

        accion = request.form.get('accion', 'agregar')
        categoria_id = request.form.get('categoria_id', type=int)

        try:

            with conectar() as db:

                # FRAN: Proteger las validaciones y cambios.
                db.execute('BEGIN IMMEDIATE')

                if accion in ('editar', 'eliminar'):

                    categoria = db.execute(
                        '''
                        SELECT * FROM categorias
                        WHERE id=? AND periodo_id=?
                        ''',
                        (categoria_id, periodo_id)
                    ).fetchone()

                    if not categoria:
                        raise ValueError('Categoría no encontrada.')

                # FRAN: Eliminar solamente categorías sin actividades.
                if accion == 'eliminar':

                    cantidad = db.execute(
                        '''
                        SELECT COUNT(*) FROM actividades
                        WHERE categoria_id=?
                        ''',
                        (categoria_id,)
                    ).fetchone()[0]

                    if cantidad > 0:
                        raise ValueError(
                            'No puedes eliminar esta categoría '
                            'porque tiene actividades asociadas.'
                        )

                    db.execute(
                        'DELETE FROM categorias WHERE id=?',
                        (categoria_id,)
                    )

                    mensaje = 'Categoría eliminada correctamente.'

                elif accion in ('agregar', 'editar'):

                    nombre = request.form.get('nombre', '').strip()

                    try:
                        porcentaje = float(
                            request.form.get('porcentaje', '')
                        )
                    except ValueError:
                        raise ValueError('Porcentaje inválido.')

                    if (
                        not nombre
                        or len(nombre) > 60
                        or not math.isfinite(porcentaje)
                        or not 0 <= porcentaje <= 100
                    ):
                        raise ValueError(
                            'Revisa el nombre y el porcentaje.'
                        )

                    # FRAN: Calcular la distribución disponible.
                    if accion == 'editar':

                        total = db.execute(
                            '''
                            SELECT COALESCE(SUM(porcentaje),0)
                            FROM categorias
                            WHERE periodo_id=? AND id<>?
                            ''',
                            (periodo_id, categoria_id)
                        ).fetchone()[0]

                    else:

                        total = db.execute(
                            '''
                            SELECT COALESCE(SUM(porcentaje),0)
                            FROM categorias
                            WHERE periodo_id=?
                            ''',
                            (periodo_id,)
                        ).fetchone()[0]

                    if total + porcentaje > 100.00001:
                        raise ValueError(
                            'La distribución no puede superar el 100%.'
                        )

                    if accion == 'editar':

                        # FRAN: Validar el porcentaje utilizado
                        # por las actividades de cada sección.
                        utilizado = db.execute(
                            '''
                            SELECT COALESCE(MAX(total),0)
                            FROM (
                                SELECT SUM(porcentaje) AS total
                                FROM actividades
                                WHERE categoria_id=?
                                GROUP BY seccion_id
                            )
                            ''',
                            (categoria_id,)
                        ).fetchone()[0]

                        if porcentaje + 0.00001 < utilizado:
                            raise ValueError(
                                f'El porcentaje no puede ser menor '
                                f'a {utilizado:.2f}% porque existen '
                                f'actividades registradas.'
                            )

                        db.execute(
                            '''
                            UPDATE categorias
                            SET nombre=?, porcentaje=?
                            WHERE id=? AND periodo_id=?
                            ''',
                            (
                                nombre,
                                porcentaje,
                                categoria_id,
                                periodo_id
                            )
                        )

                        mensaje = 'Categoría actualizada correctamente.'

                    else:

                        db.execute(
                            '''
                            INSERT INTO categorias
                            (periodo_id, nombre, porcentaje)
                            VALUES (?, ?, ?)
                            ''',
                            (periodo_id, nombre, porcentaje)
                        )

                        mensaje = 'Categoría agregada correctamente.'

                else:
                    raise ValueError('Acción no válida.')

            flash(mensaje)

        except ValueError as error:
            flash(str(error))

        except sqlite3.IntegrityError:
            flash(
                'No se pudo guardar el cambio. '
                'Revisa si la categoría ya existe.'
            )

        return redirect(
            url_for('categorias', periodo_id=periodo_id)
        )

    # FRAN: Consultar categorías y actividades asociadas.
    cs = filas(
        '''
        SELECT c.*,
            (
                SELECT COUNT(*)
                FROM actividades a
                WHERE a.categoria_id=c.id
            ) AS cantidad_actividades
        FROM categorias c
        WHERE c.periodo_id=?
        ORDER BY c.nombre
        ''',
        (periodo_id,)
    )

    total = sum(c['porcentaje'] for c in cs)

    # FRAN: Nueva presentación visual.
    return pagina('''

    <style>

        .barra-distribucion {
            width: 100%;
            height: 22px;
            background: #e1e8eb;
            border-radius: 12px;
            overflow: hidden;
            margin: 15px 0;
        }

        .barra-ocupada {
            height: 100%;
            background: linear-gradient(
                90deg, #123b48, #0f9d89
            );
        }

        .btn-eliminar {
            background: #c0392b;
            color: white;
        }

        .btn-eliminar:disabled {
            background: #aeb8bd;
            cursor: not-allowed;
        }

        .tabla-categorias input {
            min-width: 90px;
            margin: 0;
        }

        .tabla-categorias button {
            margin: 4px;
        }

    </style>

    <h2>📊 Categorías · {{p.anio}} · Período {{p.numero}}</h2>

    <div class="card">

        <h3>
            Distribución: {{total|round(2)}}% de 100%
        </h3>

        <div class="barra-distribucion">
            <div class="barra-ocupada"
                 style="width: {{total}}%;">
            </div>
        </div>

        <p>
            Porcentaje disponible:
            <strong>{{(100-total)|round(2)}}%</strong>
        </p>

    </div>

    <div class="card scroll">

        <h3>Categorías registradas</h3>

        <table class="tabla-categorias">

            <tr>
                <th>Categoría</th>
                <th>Porcentaje (%)</th>
                <th>Actividades</th>
                <th>Acciones</th>
            </tr>

            {% for c in cs %}

            <tr>

                <td>
                    <input name="nombre"
                           form="editar_{{c.id}}"
                           value="{{c.nombre}}"
                           maxlength="60"
                           required>
                </td>

                <td>
                    <input name="porcentaje"
                           form="editar_{{c.id}}"
                           type="number"
                           step="0.01"
                           min="0"
                           max="100"
                           value="{{c.porcentaje}}"
                           required>
                </td>

                <td>
                    {{c.cantidad_actividades}}
                </td>

                <td>

                    <form method="post"
                          id="editar_{{c.id}}">

                        <input type="hidden"
                               name="accion"
                               value="editar">

                        <input type="hidden"
                               name="categoria_id"
                               value="{{c.id}}">

                        <button type="submit">
                            ✏️ Guardar
                        </button>

                    </form>

                    <form method="post"
                          onsubmit="return confirm(
                              '¿Deseas eliminar esta categoría?'
                          );">

                        <input type="hidden"
                               name="accion"
                               value="eliminar">

                        <input type="hidden"
                               name="categoria_id"
                               value="{{c.id}}">

                        <button type="submit"
                                class="btn-eliminar"
                                {% if c.cantidad_actividades > 0 %}
                                disabled
                                {% endif %}>

                            🗑️ Eliminar

                        </button>

                    </form>

                </td>

            </tr>

            {% endfor %}

        </table>

        <p class="small">
            Las categorías con actividades registradas
            no se pueden eliminar.
        </p>

    </div>

    <div class="card">

        <h3>➕ Agregar nueva categoría</h3>

        <form method="post">

            <input type="hidden"
                   name="accion"
                   value="agregar">

            <label>Nombre de la categoría</label>

            <input name="nombre"
                   maxlength="60"
                   placeholder="Ejemplo: Trabajo cotidiano"
                   required>

            <label>Porcentaje máximo (%)</label>

            <input name="porcentaje"
                   type="number"
                   step="0.01"
                   min="0"
                   max="100"
                   placeholder="Ejemplo: 40"
                   required>

            <p class="small">
                Escribe 5 para representar un 5%.
                No escribas 0.05.
            </p>

            <button type="submit">
                Agregar categoría
            </button>

        </form>

    </div>

    ''', p=ps[0], cs=cs, total=total)


# FRAN: FIN DE ADMINISTRACIÓN DE CATEGORÍAS.
@app.route('/actividades',methods=['GET','POST'])
def actividades():
    if request.method=='POST':
        try:
            sid=int(request.form.get('seccion_id','0')); cid=int(request.form.get('categoria_id','0'))
            porcentaje=float(request.form.get('porcentaje','0')); puntos=float(request.form.get('puntos_maximos','0'))
            fecha=date.fromisoformat(request.form.get('fecha','')).isoformat()
            titulo=request.form.get('titulo','').strip()
            categoria=filas('SELECT * FROM categorias WHERE id=?',(cid,))
            if not categoria or not filas('SELECT id FROM secciones WHERE id=?',(sid,)) or not titulo or len(titulo)>150 or not 0<porcentaje<=100 or puntos<=0: raise ValueError
            usado=filas('''SELECT COALESCE(SUM(a.porcentaje),0) AS total FROM actividades a JOIN categorias c ON a.categoria_id=c.id
                WHERE a.seccion_id=? AND c.periodo_id=? AND a.categoria_id=?''',(sid,categoria[0]['periodo_id'],cid))[0]['total']
            if usado+porcentaje>categoria[0]['porcentaje']+0.00001:
                flash(f'La actividad supera el máximo de la categoría ({categoria[0]["porcentaje"]}%).')
                return redirect(url_for('actividades'))
            with conectar() as db:
                db.execute('INSERT INTO actividades(seccion_id,categoria_id,fecha,titulo,porcentaje,puntos_maximos) VALUES (?,?,?,?,?,?)',(sid,cid,fecha,titulo,porcentaje,puntos))
            flash('Actividad creada. Ahora puedes calificar a los estudiantes.')
        except (ValueError,OverflowError): flash('Revisa los datos de la actividad.')
        return redirect(url_for('actividades'))
    cs=filas('''SELECT c.*,p.anio,p.numero FROM categorias c JOIN periodos p ON p.id=c.periodo_id ORDER BY p.anio DESC,p.numero,c.nombre''')
    acts=filas('''SELECT a.*,s.nombre AS seccion,c.nombre AS categoria,p.anio,p.numero FROM actividades a
        JOIN secciones s ON s.id=a.seccion_id JOIN categorias c ON c.id=a.categoria_id JOIN periodos p ON p.id=c.periodo_id
        ORDER BY a.fecha DESC,a.id DESC LIMIT 200''')
    return pagina('''<h2>Registro diario de actividades</h2><div class="card"><form method="post"><div class="grid"><div><label>Fecha de clase</label><input type="date" name="fecha" value="{{hoy}}" required></div>
    <div><label>Sección</label><select name="seccion_id" required>{% for s in ss %}<option value="{{s.id}}">{{s.nombre}}</option>{% endfor %}</select></div>
    <div><label>Período y categoría</label><select name="categoria_id" required>{% for c in cs %}<option value="{{c.id}}">{{c.anio}} / P{{c.numero}} · {{c.nombre}} ({{c.porcentaje}}%)</option>{% endfor %}</select></div>
    <div><label>Nombre de actividad</label><input name="titulo" maxlength="150" required placeholder="Trabajo cotidiano 1"></div>
    <div><label>Valor de la actividad (%)</label><input type="number" name="porcentaje" step="0.01" min="0.01" max="100" required></div>
    <div><label>Puntos máximos</label><input type="number" name="puntos_maximos" value="100" step="0.01" min="0.01" required></div></div>
    <button>+ Crear actividad</button></form><p class="small">Puedes crear varias actividades en la misma fecha y sección. Primero configura las categorías del período.</p></div>
    <div class="card scroll"><h3>Actividades registradas</h3><table><tr><th>Fecha</th><th>Sección</th><th>Actividad</th><th>Categoría</th><th>Valor</th><th>Calificar</th></tr>
    {% for a in acts %}<tr><td>{{a.fecha}}</td><td>{{a.seccion}}</td><td>{{a.titulo}}</td><td>{{a.categoria}} ({{a.anio}} P{{a.numero}})</td><td>{{a.porcentaje}}%</td><td><a class="btn" href="{{url_for('calificar',actividad_id=a.id)}}">Calificar</a></td></tr>{% endfor %}</table></div>''',hoy=date.today().isoformat(),ss=secciones_lista(),cs=cs,acts=acts)


# FRAN: Registro compacto de calificaciones por actividad.
# Conserva el almacenamiento original de puntos en SQLite.

@app.route('/calificar/<int:actividad_id>', methods=['GET', 'POST'])
def calificar(actividad_id):

    # FRAN: Buscar la actividad seleccionada.
    acts = filas(
        'SELECT * FROM actividades WHERE id=?',
        (actividad_id,)
    )

    if not acts:
        abort(404)

    a = acts[0]

    # FRAN: Mostrar únicamente estudiantes de esta sección.
    es = filas(
        '''SELECT * FROM estudiantes
           WHERE seccion_id=?
           ORDER BY nombre''',
        (a['seccion_id'],)
    )

    # FRAN: Guardar las calificaciones sin modificar la estructura
    # de la base de datos.
    if request.method == 'POST':
        cambios = []

        try:
            for e in es:
                valor = request.form.get(
                    f'nota_{e["id"]}', ''
                ).strip()

                # Un campo vacío conserva la nota anterior.
                if not valor:
                    continue

                puntos = float(valor)

                # FRAN: Validar que los puntos sean finitos
                # y estén dentro del máximo permitido.
                import math
                if not math.isfinite(puntos) or not 0 <= puntos <= a['puntos_maximos']:
                    raise ValueError

                cambios.append((
                    actividad_id,
                    e['id'],
                    puntos
                ))

            with conectar() as db:
                db.executemany(
                    '''
                    INSERT INTO calificaciones
                        (actividad_id, estudiante_id, puntos)
                    VALUES (?, ?, ?)
                    ON CONFLICT(actividad_id, estudiante_id)
                    DO UPDATE SET puntos=excluded.puntos
                    ''',
                    cambios
                )

            flash('Calificaciones guardadas correctamente.')

        except (ValueError, OverflowError):
            flash(
                'No se guardó nada: revisa que cada nota '
                'esté entre 0 y el máximo de puntos.'
            )

        return redirect(
            url_for('calificar', actividad_id=actividad_id)
        )

    # FRAN: Recuperar calificaciones ya registradas.
    notas = {
        x['estudiante_id']: x['puntos']
        for x in filas(
            '''SELECT estudiante_id, puntos
               FROM calificaciones
               WHERE actividad_id=?''',
            (actividad_id,)
        )
    }

    # FRAN: Nueva presentación compacta de calificaciones.
    return pagina('''
    <h2>📝 Calificar: {{a.titulo}}</h2>

    <div class="card">

        <div class="resumen-actividad">
            <strong>Fecha:</strong> {{a.fecha}}
            · <strong>Valor:</strong> {{a.porcentaje}}%
            · <strong>Máximo:</strong> {{a.puntos_maximos}} puntos
        </div>

        <p class="small">
            Escribe los puntos obtenidos por cada estudiante.
            El porcentaje se calcula automáticamente.
            Un campo vacío no modifica la nota guardada.
            Para registrar cero puntos, escribe 0.
        </p>

        {% if es %}
        <form method="post">

            <div class="scroll">
                <table class="tabla-notas">

                    <tr>
                        <th>Estudiante</th>
                        <th>Puntos obtenidos</th>
                        <th>Porcentaje aportado</th>
                    </tr>

                    {% for e in es %}
                    <tr>
                        <td>{{e.nombre}}</td>

                        <td>
                            <input
                                type="number"
                                step="0.01"
                                min="0"
                                max="{{a.puntos_maximos}}"
                                name="nota_{{e.id}}"
                                value="{{notas[e.id] if e.id in notas else ''}}"
                                data-max="{{a.puntos_maximos}}"
                                data-porcentaje="{{a.porcentaje}}"
                                oninput="actualizarAporte(this)"
                            >
                        </td>

                        <td>
                            <span class="aporte-nota">
                                {% if e.id in notas %}
                                    {{(notas[e.id] / a.puntos_maximos * a.porcentaje)|round(2)}}%
                                {% else %}
                                    Sin calificar
                                {% endif %}
                            </span>
                        </td>
                    </tr>
                    {% endfor %}

                </table>
            </div>

            <button type="submit">
                Guardar calificaciones
            </button>

        </form>
        {% else %}
        <p>No hay estudiantes registrados en esta sección.</p>
        {% endif %}

    </div>

    <script>
    // FRAN: Actualizar el porcentaje al escribir.
    // No guarda datos hasta presionar el botón correspondiente.
    function actualizarAporte(campo) {

        const fila = campo.closest('tr');
        const resultado = fila.querySelector('.aporte-nota');

        const maximo = Number(campo.dataset.max);
        const porcentaje = Number(campo.dataset.porcentaje);
        const puntos = Number(campo.value);

        if (campo.value.trim() === '') {
            resultado.textContent = 'Sin calificar';
            return;
        }

        if (!Number.isFinite(puntos) ||
            puntos < 0 || puntos > maximo) {
            resultado.textContent = 'Valor inválido';
            return;
        }

        const aporte = (puntos / maximo) * porcentaje;

        resultado.textContent = aporte.toFixed(2) + '%';
    }
    </script>

    ''', a=a, es=es, notas=notas)

@app.route('/horario',methods=['GET','POST'])
def horario():
    if request.method=='POST':
        try:
            sid=int(request.form.get('seccion_id','0')); dia=int(request.form.get('dia','-1'))
            if not 0<=dia<=6 or not filas('SELECT id FROM secciones WHERE id=?',(sid,)): raise ValueError
            with conectar() as db:
                db.execute('INSERT OR IGNORE INTO horario(seccion_id,dia_semana) VALUES (?,?)',(sid,dia))
            flash('Clase agregada al horario.')
        except ValueError: flash('Horario inválido.')
        return redirect(url_for('horario'))
    hs=filas('SELECT h.*,s.nombre FROM horario h JOIN secciones s ON s.id=h.seccion_id ORDER BY h.dia_semana,s.nombre')
    return pagina('''<h2>Horario semanal</h2><div class="card"><form method="post"><label>Día de clase</label><select name="dia">{% for i,d in dias %}<option value="{{i}}">{{d}}</option>{% endfor %}</select>
    <label>Sección</label><select name="seccion_id">{% for s in ss %}<option value="{{s.id}}">{{s.nombre}}</option>{% endfor %}</select><button>Agregar al horario</button></form></div>
    <div class="card"><h3>Clases habituales</h3><table><tr><th>Día</th><th>Sección</th></tr>{% for h in hs %}<tr><td>{{dias[h.dia_semana][1]}}</td><td>{{h.nombre}}</td></tr>{% endfor %}</table></div>''',dias=list(enumerate(['Lunes','Martes','Miércoles','Jueves','Viernes','Sábado','Domingo'])),ss=secciones_lista(),hs=hs)

@app.get('/resumen')
def resumen():
    try: sid=int(request.args.get('seccion','0')); anio=int(request.args.get('anio',str(date.today().year)))
    except ValueError: sid=0; anio=date.today().year
    es=filas('SELECT * FROM estudiantes WHERE seccion_id=? ORDER BY nombre',(sid,)) if sid else []
    periodos=filas('SELECT * FROM periodos WHERE anio=? ORDER BY numero',(anio,))
    resultados=[]
    for e in es:
        notas={}
        for p in periodos:
            datos=filas('''SELECT COALESCE(SUM(a.porcentaje*c.puntos/a.puntos_maximos),0) AS total,
                COUNT(c.estudiante_id) AS calificadas, COUNT(a.id) AS total_actividades
                FROM actividades a JOIN categorias cat ON cat.id=a.categoria_id
                LEFT JOIN calificaciones c ON c.actividad_id=a.id AND c.estudiante_id=?
                WHERE a.seccion_id=? AND cat.periodo_id=?''',(e['id'],sid,p['id']))[0]
            notas[p['numero']]=dict(datos)
        final=None
        if 1 in notas and 2 in notas and notas[1]['calificadas']==notas[1]['total_actividades'] and notas[2]['calificadas']==notas[2]['total_actividades'] and notas[1]['total_actividades'] and notas[2]['total_actividades']:
            final=(notas[1]['total']+notas[2]['total'])/2
        resultados.append((e,notas,final))
    return pagina('''<h2>Resumen de calificaciones</h2><div class="card"><form method="get"><label>Sección</label><select name="seccion">{% for s in ss %}<option value="{{s.id}}" {% if s.id==sid %}selected{% endif %}>{{s.nombre}}</option>{% endfor %}</select>
    <label>Año lectivo</label><input type="number" name="anio" value="{{anio}}" min="2020" max="2100"><button>Consultar</button></form></div>
    {% if sid %}<div class="card scroll"><table><tr><th>Estudiante</th><th>Primer período</th><th>Segundo período</th><th>Promedio provisional*</th></tr>
    {% for e,notas,final in resultados %}<tr><td>{{e.nombre}}</td><td>{% if 1 in notas %}{{notas[1].total|round(2)}} / 100{% else %}Sin configurar{% endif %}</td>
    <td>{% if 2 in notas %}{{notas[2].total|round(2)}} / 100{% else %}Sin configurar{% endif %}</td><td>{{final|round(2) if final is not none else 'Pendiente'}}</td></tr>{% endfor %}</table>
    <p class="small">* Promedio simple de ambos períodos cuando todas las actividades registradas tienen nota. Antes de usar como nota oficial, verificar pesos, categorías, asistencia y reglas del centro educativo. Una categoría sin actividades no suma puntos.</p></div>{% endif %}''',ss=secciones_lista(),sid=sid,anio=anio,resultados=resultados)
    
   
@app.route('/asistencia', methods=['GET', 'POST'])
def asistencia():
    from datetime import datetime

    secciones = secciones_lista()
    hoy = date.today().isoformat()

    try:
        seccion_id = int(request.values.get('seccion_id', '0'))
    except ValueError:
        seccion_id = 0

    if not seccion_id and secciones:
        seccion_id = secciones[0]['id']

    fecha = request.values.get('fecha', hoy)

    try:
        date.fromisoformat(fecha)
    except ValueError:
        fecha = hoy

    estudiantes = filas(
        '''SELECT id, nombre FROM estudiantes
           WHERE seccion_id = ?
           ORDER BY nombre''',
        (seccion_id,)
    )

    if request.method == 'POST':
        estados_validos = {
            'Presente', 'Ausente', 'Tardia', 'Justificada'
        }

        with conectar() as db:
            for estudiante in estudiantes:
                estado = request.form.get(
                    f"estado_{estudiante['id']}", "Presente"
                )

                if estado not in estados_validos:
                    abort(400)

                db.execute('''
                    INSERT INTO asistencia
                        (estudiante_id, seccion_id, fecha, estado)
                    VALUES (?, ?, ?, ?)
                    ON CONFLICT(estudiante_id, seccion_id, fecha)
                    DO UPDATE SET estado = excluded.estado
                ''', (
                    estudiante['id'],
                    seccion_id,
                    fecha,
                    estado
                ))

            db.commit()

        flash('Asistencia guardada correctamente.')
        return redirect(url_for(
            'asistencia',
            seccion_id=seccion_id,
            fecha=fecha
        ))

    registros = filas(
        '''SELECT estudiante_id, estado
           FROM asistencia
           WHERE seccion_id = ? AND fecha = ?''',
        (seccion_id, fecha)
    )

    estados = {
        registro['estudiante_id']: registro['estado']
        for registro in registros
    }

    return pagina('''
    <h2>Control de asistencia</h2>

    <div class="card">
        <h3>Seleccionar clase</h3>

        <form method="get">
            <label>Sección</label>
            <select name="seccion_id">
                {% for s in secciones %}
                <option value="{{s.id}}"
                    {% if s.id == seccion_id %}selected{% endif %}>
                    {{s.nombre}}
                </option>
                {% endfor %}
            </select>

            <label>Fecha</label>
            <input type="date" name="fecha" value="{{fecha}}">

            <button type="submit">Consultar estudiantes</button>
        </form>
    </div>

    <div class="card">
        <h3>Lista de asistencia</h3>

        {% if estudiantes %}
        <form method="post">
            <input type="hidden" name="seccion_id"
                   value="{{seccion_id}}">
            <input type="hidden" name="fecha"
                   value="{{fecha}}">

           
<!-- FRAN: Registro de asistencia con cuadritos de selección. -->
<div class="scroll">
    <table class="tabla-asistencia">
        <tr>
            <th>Estudiante</th>
            <th>Presente</th>
            <th>Ausente</th>
            <th>Tardía</th>
            <th>Justificada</th>
        </tr>

        {% for e in estudiantes %}
        <tr>
            <td>{{e.nombre}}</td>

            {% for valor, texto in opciones %}
            <td>
                <label class="opcion-asistencia opcion-{{valor|lower}}"
                       title="{{texto}}">
                    <input type="radio"
                           name="estado_{{e.id}}"
                           value="{{valor}}"
                           aria-label="{{e.nombre}}: {{texto}}"
                           {% if estados.get(e.id, 'Presente') == valor %}
                           checked
                           {% endif %}>

                    <span class="cuadro-asistencia">✓</span>
                </label>
            </td>
            {% endfor %}
        </tr>
        {% endfor %}
    </table>
</div>


            <button type="submit">Guardar asistencia</button>
        </form>
        {% else %}
        <p>No hay estudiantes registrados en esta sección.</p>
        {% endif %}
    </div>
    ''',
        secciones=secciones,
        seccion_id=seccion_id,
        fecha=fecha,
        estudiantes=estudiantes,
        estados=estados,
        opciones=[
            ('Presente', 'Presente'),
            ('Ausente', 'Ausente'),
            ('Tardia', 'Tardía'),
            ('Justificada', 'Ausencia justificada')
        ]
    )
    # ==========================================================
# FRAN: HOJA GENERAL DE CALIFICACIONES
# Consulta estudiantes, actividades y notas desde SQLite.
# No modifica ni elimina registros de la base de datos.
# ==========================================================

@app.route('/registro_notas', methods=['GET'])
def registro_notas():

    # FRAN: Consultar secciones y períodos disponibles.
    ss = secciones_lista()

    ps = filas('''
        SELECT * FROM periodos
        ORDER BY anio DESC, numero
    ''')

    # FRAN: Obtener los filtros seleccionados.
    sid = request.args.get('seccion_id', type=int)
    pid = request.args.get('periodo_id', type=int)

    if sid not in [s['id'] for s in ss]:
        sid = ss[0]['id'] if ss else None

    if pid not in [p['id'] for p in ps]:
        pid = ps[0]['id'] if ps else None

    # FRAN: Consultar estudiantes de la sección.
    estudiantes = filas('''
        SELECT * FROM estudiantes
        WHERE seccion_id=?
        ORDER BY nombre
    ''', (sid,))

    # FRAN: Consultar actividades del período y sección.
    actividades = filas('''
        SELECT a.*, c.nombre AS categoria
        FROM actividades a
        JOIN categorias c ON c.id=a.categoria_id
        WHERE a.seccion_id=?
        AND c.periodo_id=?
        ORDER BY c.nombre, a.fecha, a.id
    ''', (sid, pid))

    # FRAN: Recuperar las calificaciones registradas.
    notas = {
        (n['estudiante_id'], n['actividad_id']): n['puntos']
        for n in filas('''
            SELECT n.estudiante_id,
                   n.actividad_id,
                   n.puntos
            FROM calificaciones n
            JOIN actividades a ON a.id=n.actividad_id
            JOIN categorias c ON c.id=a.categoria_id
            WHERE a.seccion_id=?
            AND c.periodo_id=?
        ''', (sid, pid))
    }

    # FRAN: Calcular el porcentaje programado.
    porcentaje_total = sum(
        a['porcentaje'] for a in actividades
    )

    registros = []

    # FRAN: Calcular el aporte de cada actividad.
    for e in estudiantes:

        acumulado = 0
        evaluado = 0
        pendientes = 0
        detalle = []

        for a in actividades:

            puntos = notas.get((e['id'], a['id']))

            if puntos is None:
                pendientes += 1
                detalle.append(None)
            else:
                aporte = (
                    puntos / a['puntos_maximos']
                ) * a['porcentaje']

                acumulado += aporte
                evaluado += a['porcentaje']
                detalle.append(puntos)

        registros.append({
            'nombre': e['nombre'],
            'detalle': detalle,
            'acumulado': round(acumulado, 2),
            'evaluado': round(evaluado, 2),
            'pendientes': pendientes
        })

    # FRAN: Presentación visual de la hoja de notas.
    return pagina('''

    <style>
        .tabla-notas {
            width: 100%;
            border-collapse: collapse;
        }

        .tabla-notas th {
            background: #123b48;
            color: white;
            padding: 12px;
            text-align: center;
        }

        .tabla-notas td {
            padding: 10px;
            border: 1px solid #dce5e7;
            text-align: center;
        }

        .tabla-notas tr:nth-child(even) {
            background: #f0f7f7;
        }

        .tabla-notas td:first-child {
            text-align: left;
            font-weight: bold;
            min-width: 200px;
        }

        .nota-pendiente {
            color: #b7791f;
            font-weight: bold;
        }

        .nota-acumulada {
            color: #187c72;
            font-weight: bold;
        }

        .tabla-notas th a {
            color: white;
        }

        .tabla-notas th small {
            display: block;
            margin-top: 5px;
        }
    </style>

    <h2>📒 Hoja de calificaciones</h2>

    <div class="card">

        <form method="get">

            <div class="grid">

                <div>
                    <label>Sección</label>

                    <select name="seccion_id">

                        {% for s in ss %}

                        <option value="{{s.id}}"
                            {% if s.id == sid %}
                            selected
                            {% endif %}>

                            {{s.nombre}}

                        </option>

                        {% endfor %}

                    </select>
                </div>

                <div>
                    <label>Año lectivo y período</label>

                    <select name="periodo_id">

                        {% for p in ps %}

                        <option value="{{p.id}}"
                            {% if p.id == pid %}
                            selected
                            {% endif %}>

                            {{p.anio}} - Período {{p.numero}}

                        </option>

                        {% endfor %}

                    </select>
                </div>

            </div>

            <button type="submit">
                Consultar calificaciones
            </button>

        </form>

    </div>

    <div class="card">

        <div class="grid">

            <div>
                <h3>👥 Estudiantes</h3>
                <h2>{{registros|length}}</h2>
            </div>

            <div>
                <h3>📝 Actividades</h3>
                <h2>{{actividades|length}}</h2>
            </div>

            <div>
                <h3>📊 Porcentaje programado</h3>
                <h2>{{porcentaje_total}}%</h2>
            </div>

        </div>

    </div>

    <div class="card scroll">

        <h3>Registro general de calificaciones</h3>

        {% if registros and actividades %}

        <table class="tabla-notas">

            <tr>

                <th>Estudiante</th>

                {% for a in actividades %}

                <th>
                    <a href="{{url_for(
                        'calificar',
                        actividad_id=a.id
                    )}}">

                        {{a.titulo}}

                    </a>

                    <small>{{a.categoria}}</small>

                    <small>
                        Valor: {{a.porcentaje}}%
                    </small>

                    <small>
                        Máximo: {{a.puntos_maximos}}
                    </small>

                </th>

                {% endfor %}

                <th>Evaluado (%)</th>
                <th>Acumulado (%)</th>
                <th>Pendientes</th>

            </tr>

            {% for r in registros %}

            <tr>

                <td>{{r.nombre}}</td>

                {% for nota in r.detalle %}

                <td>

                    {% if nota is none %}

                    <span class="nota-pendiente">
                        Pend.
                    </span>

                    {% else %}

                    {{nota}}

                    {% endif %}

                </td>

                {% endfor %}

                <td>{{r.evaluado}}%</td>

                <td class="nota-acumulada">
                    {{r.acumulado}}%
                </td>

                <td>{{r.pendientes}}</td>

            </tr>

            {% endfor %}

        </table>

        {% elif not registros %}

        <p>No hay estudiantes en esta sección.</p>

        {% else %}

        <p>No hay actividades registradas para este período.</p>

        {% endif %}

        <p class="small">
            Pend. significa que la actividad todavía no
            tiene una calificación registrada.
            El acumulado representa el aporte obtenido
            a la nota del período.
        </p>

    </div>

    ''',
        ss=ss,
        ps=ps,
        sid=sid,
        pid=pid,
        actividades=actividades,
        registros=registros,
        porcentaje_total=round(porcentaje_total, 2)
    )


# FRAN: FIN DE HOJA GENERAL DE CALIFICACIONES.
if __name__=='__main__':
    app.run(host='127.0.0.1',port=5000,debug=False)

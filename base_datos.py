import sqlite3
from pathlib import Path

RUTA_BD = Path(__file__).resolve().parent / 'educontrol.db'


def conectar():
    conexion = sqlite3.connect(RUTA_BD)
    conexion.row_factory = sqlite3.Row
    conexion.execute('PRAGMA foreign_keys = ON')
    return conexion


def crear_base_datos():
    with conectar() as db:
        db.executescript('''
        CREATE TABLE IF NOT EXISTS secciones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL UNIQUE
        );
        CREATE TABLE IF NOT EXISTS estudiantes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            seccion_id INTEGER NOT NULL REFERENCES secciones(id)
        );
        CREATE TABLE IF NOT EXISTS periodos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            anio INTEGER NOT NULL,
            numero INTEGER NOT NULL CHECK(numero IN (1,2)),
            UNIQUE(anio, numero)
        );
        CREATE TABLE IF NOT EXISTS categorias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            periodo_id INTEGER NOT NULL REFERENCES periodos(id),
            nombre TEXT NOT NULL,
            porcentaje REAL NOT NULL CHECK(porcentaje >= 0 AND porcentaje <= 100),
            UNIQUE(periodo_id,nombre)
        );
        CREATE TABLE IF NOT EXISTS actividades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            seccion_id INTEGER NOT NULL REFERENCES secciones(id),
            categoria_id INTEGER NOT NULL REFERENCES categorias(id),
            fecha TEXT NOT NULL,
            titulo TEXT NOT NULL,
            porcentaje REAL NOT NULL CHECK(porcentaje > 0 AND porcentaje <= 100),
            puntos_maximos REAL NOT NULL DEFAULT 100 CHECK(puntos_maximos > 0)
        );
        CREATE TABLE IF NOT EXISTS calificaciones (
            actividad_id INTEGER NOT NULL REFERENCES actividades(id) ON DELETE CASCADE,
            estudiante_id INTEGER NOT NULL REFERENCES estudiantes(id) ON DELETE CASCADE,
            puntos REAL NOT NULL CHECK(puntos >= 0),
            PRIMARY KEY(actividad_id,estudiante_id)
        );
        CREATE TABLE IF NOT EXISTS horario (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            seccion_id INTEGER NOT NULL REFERENCES secciones(id),
            dia_semana INTEGER NOT NULL CHECK(dia_semana BETWEEN 0 AND 6),
            UNIQUE(seccion_id,dia_semana)
        );
                CREATE TABLE IF NOT EXISTS asistencia (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            estudiante_id INTEGER NOT NULL
                REFERENCES estudiantes(id) ON DELETE CASCADE,
            seccion_id INTEGER NOT NULL
                REFERENCES secciones(id),
            fecha TEXT NOT NULL,
            estado TEXT NOT NULL
                CHECK(estado IN (
                    'Presente',
                    'Ausente',
                    'Tardia',
                    'Justificada'
                )),
            observaciones TEXT DEFAULT '',
            UNIQUE(estudiante_id, seccion_id, fecha)
        );

        CREATE INDEX IF NOT EXISTS idx_asistencia_fecha_seccion
        ON asistencia(fecha, seccion_id);
                -- FRAN: REGISTRO DIARIO DE CLASES.
        -- Guarda la informacion general de cada clase.

        CREATE TABLE IF NOT EXISTS registro_diario (
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            seccion_id INTEGER NOT NULL
                REFERENCES secciones(id),

            fecha TEXT NOT NULL,

            material_entregado TEXT NOT NULL DEFAULT '',

            contenido_desarrollado TEXT NOT NULL DEFAULT '',

            situaciones_especificas TEXT NOT NULL DEFAULT '',

            UNIQUE(seccion_id, fecha)
        );


        -- FRAN: INCIDENCIAS INDIVIDUALES.
        -- Registra situaciones de cada estudiante.

        CREATE TABLE IF NOT EXISTS incidencias_diarias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            registro_id INTEGER NOT NULL
                REFERENCES registro_diario(id)
                ON DELETE CASCADE,

            estudiante_id INTEGER NOT NULL
                REFERENCES estudiantes(id)
                ON DELETE CASCADE,

            sin_cuaderno INTEGER NOT NULL DEFAULT 0
                CHECK(sin_cuaderno IN (0,1)),

            sin_tarea INTEGER NOT NULL DEFAULT 0
                CHECK(sin_tarea IN (0,1)),

            observaciones TEXT NOT NULL DEFAULT '',

            UNIQUE(registro_id, estudiante_id)
        );


        -- FRAN: Facilitar las consultas por fecha.

        CREATE INDEX IF NOT EXISTS idx_registro_diario
        ON registro_diario(fecha, seccion_id);

        -- FRAN: FIN DE LAS NUEVAS TABLAS.
        ''')
                # ==========================================
        # FRAN: ACTUALIZACION DE ESTUDIANTES
        # Identificacion y fotografia individual.
        # Conserva todos los registros existentes.
        # ==========================================

        columnas = {
            columna['name']
            for columna in db.execute(
                'PRAGMA table_info(estudiantes)'
            ).fetchall()
        }

        # FRAN: Agregar identificacion del estudiante.
        if 'identificacion' not in columnas:
            db.execute("""
                ALTER TABLE estudiantes
                ADD COLUMN identificacion TEXT
                NOT NULL DEFAULT ''
            """)

        # FRAN: Agregar referencia de la fotografia.
        if 'fotografia' not in columnas:
            db.execute("""
                ALTER TABLE estudiantes
                ADD COLUMN fotografia TEXT
                NOT NULL DEFAULT ''
            """)

        # FRAN: FIN DE LA ACTUALIZACION.
        for nombre in ['1-1', '1-2', '2-1', '2-2', '3-1']:
            db.execute('INSERT OR IGNORE INTO secciones(nombre) VALUES (?)', (nombre,))
        db.commit()


if __name__ == '__main__':
    crear_base_datos()
    print('Base de datos preparada sin borrar registros existentes.')

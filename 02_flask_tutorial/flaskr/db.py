# =========================================================================================== #
# Notas:
# - SQLite es una base de datos ligera integrada en Python.
# - La conexión se crea por request y se guarda en `g`.
# - `current_app` permite acceder a la app dentro del application factory.
# - `row_factory` permite acceder a columnas como diccionario.
# - `click` se usa para crear comandos personalizados en la CLI de Flask.
#
# - Ejecutamos el comando para inicializar la base de datos:
#   ```
#   flask --app flaskr init-db
#   ```
# =========================================================================================== #

import sqlite3
from datetime import datetime
import click
from flask import current_app, g


# =========================================================================================== #
# CONEXIÓN A LA BASE DE DATOS
# =========================================================================================== #
def get_db():
    """
    Devuelve una conexión a la base de datos para el request actual.
    Si la conexión no existe aún, se crea y se guarda en `g`.
    """
    if 'db' not in g:
        g.db = sqlite3.connect(
            current_app.config['DATABASE'],
            detect_types=sqlite3.PARSE_DECLTYPES
        )

        # Permite acceder a las columnas por nombre (como un diccionario)
        g.db.row_factory = sqlite3.Row

    return g.db


def close_db(e=None):
    """
    Cierra la conexión al finalizar el request.
    Flask ejecuta esta función automáticamente después de cada respuesta.
    """
    db = g.pop('db', None)

    if db is not None:
        db.close()


# =========================================================================================== #
# INICIALIZACIÓN DE LA BASE DE DATOS
# =========================================================================================== #
def init_db():
    """
    Ejecuta el archivo schema.sql para crear las tablas.
    """
    db = get_db()

    with current_app.open_resource('schema.sql') as f:
        db.executescript(f.read().decode('utf8'))


# Comando de terminal: flask init-db
@click.command('init-db')
def init_db_command():
    """Elimina datos existentes y crea nuevas tablas."""
    init_db()
    click.echo('Initialized the database.')


# Conversión automática de timestamps a datetime
sqlite3.register_converter(
    "timestamp", lambda v: datetime.fromisoformat(v.decode())
)


# =========================================================================================== #
# REGISTRO EN LA APLICACIÓN
# =========================================================================================== #
def init_app(app):
    """
    Registra funciones en la aplicación Flask.
    """
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)

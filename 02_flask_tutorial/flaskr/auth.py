# =========================================================================================== #
# Views:
# - Una "view" es una función que maneja una ruta específica.
# - Cada view debe devolver una respuesta (HTML, redirección, error, etc.).
# - es decir, una vista responde a una request.
#
# Blueprints:
# - Un blueprint es una forma de organizar un grupo de vistas y otros códigos relacionados.
# - Las vistas no se registran directamente en la app, sino en un Blueprint.
#   Luego el Blueprint se registra dentro del create_app().
#   vistas --> Blueprint --> app
#
# - url_for() genera URLs a partir del nombre de la vista (endpoint).
# =========================================================================================== #


import functools
import sqlite3

from flask import (
    Blueprint, flash, g, redirect, render_template, request, session, url_for
)
from werkzeug.security import check_password_hash, generate_password_hash

from flaskr.db import get_db

# Blueprint de autenticación
bp = Blueprint('auth', __name__, url_prefix='/auth')


# =========================================================================================== #
# REGISTRO DE USUARIO
# =========================================================================================== #
@bp.route('/register', methods=('GET', 'POST'))
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        db = get_db()
        error = None

        # Validación de datos
        if not username:
            error = 'Username is required.'
        elif not password:
            error = 'Password is required.'

        # Intentar insertar el nuevo usuario en la base de datos
        if error is None:
            try:
                db.execute(
                    "INSERT INTO user (username, password) VALUES (?, ?)",
                    (username, generate_password_hash(password)),
                )
                db.commit()
            except sqlite3.IntegrityError:
                error = f"User {username} is already registered."
            else:
                return redirect(url_for("auth.login"))

        # Mostrar error si ocurrió alguno
        flash(error)

    return render_template('auth/register.html')


# =========================================================================================== #
# LOGIN
# =========================================================================================== #
@bp.route('/login', methods=('GET', 'POST'))
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        db = get_db()
        error = None

        # Buscar el usuario en la base de datos
        user = db.execute(
            'SELECT * FROM user WHERE username = ?', (username,)
        ).fetchone()

        # Validar credenciales
        if user is None:
            error = 'Incorrect username.'
        elif not check_password_hash(user['password'], password):
            error = 'Incorrect password.'

        # Si no hay errores, iniciar sesión
        if error is None:
            session.clear()
            session['user_id'] = user['id']
            return redirect(url_for('index'))

        # Mostrar error si ocurrió alguno
        flash(error)

    return render_template('auth/login.html')


# =========================================================================================== #
# CARGA DEL USUARIO EN CADA REQUEST
# =========================================================================================== #
@bp.before_app_request
def load_logged_in_user():
    # Obtener el id del usuario de la sesión
    user_id = session.get('user_id')

    # Cargar el usuario desde la base de datos si está logueado
    if user_id is None:
        g.user = None
    else:
        g.user = get_db().execute(
            'SELECT * FROM user WHERE id = ?', (user_id,)
        ).fetchone()


# =========================================================================================== #
# LOGOUT
# =========================================================================================== #
@bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


# =========================================================================================== #
# DECORADOR PARA PROTEGER VISTAS
# =========================================================================================== #
def login_required(view):
    @functools.wraps(view)
    def wrapped_view(**kwargs):
        if g.user is None:
            return redirect(url_for('auth.login'))
        return view(**kwargs)
    return wrapped_view

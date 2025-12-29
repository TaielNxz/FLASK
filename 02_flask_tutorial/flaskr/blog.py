# =========================================================================================== #
# NOTAS:
# - Un Blueprint permite dividir la app en módulos (auth, blog, admin, etc.)
# - Cada blueprint define sus propias rutas y vistas
# - Se registra en la aplicación principal usando app.register_blueprint()
# - El blog será la funcionalidad principal de la app
# - Se trabaja con:
#     - Base de datos (get_db)
#     - Sesiones de usuario (g.user)
#     - Autenticación con login_required
#     - Templates específicos del módulo
# =========================================================================================== #

from flask import Blueprint, render_template, request, redirect, url_for, flash, g
from werkzeug.exceptions import abort

from flaskr.auth import login_required
from flaskr.db import get_db

bp = Blueprint('blog', __name__)

# =========================================================================================== #
# ÍNDICE DEL BLOG
# =========================================================================================== #
@bp.route('/')
def index():
    db = get_db()
    posts = db.execute(
        'SELECT p.id, title, body, created, author_id, username '
        'FROM post p JOIN user u ON p.author_id = u.id '
        'ORDER BY created DESC'
    ).fetchall()
    return render_template('blog/index.html', posts=posts)


# =========================================================================================== #
# CREAR POST
# =========================================================================================== #
@bp.route('/create', methods=('GET', 'POST'))
@login_required
def create():
    if request.method == 'POST':
        title = request.form['title']
        body = request.form['body']

        if not title:
            flash('Title is required.')
        else:
            db = get_db()
            db.execute(
                'INSERT INTO post (title, body, author_id) VALUES (?, ?, ?)',
                (title, body, g.user['id'])
            )
            db.commit()
            return redirect(url_for('blog.index'))

    return render_template('blog/create.html')


# =========================================================================================== #
# OBTENER POST
# =========================================================================================== #
def get_post(id, check_author=True):
    post = get_db().execute(
        'SELECT p.id, title, body, created, author_id, username '
        'FROM post p JOIN user u ON p.author_id = u.id WHERE p.id = ?',
        (id,)
    ).fetchone()

    if post is None:
        abort(404)

    if check_author and post['author_id'] != g.user['id']:
        abort(403)

    return post


# =========================================================================================== #
# ACTUALIZAR POST
# =========================================================================================== #
@bp.route('/<int:id>/update', methods=('GET', 'POST'))
@login_required
def update(id):
    post = get_post(id)

    if request.method == 'POST':
        title = request.form['title']
        body = request.form['body']

        if not title:
            flash('Title is required.')
        else:
            db = get_db()
            db.execute(
                'UPDATE post SET title = ?, body = ? WHERE id = ?',
                (title, body, id)
            )
            db.commit()
            return redirect(url_for('blog.index'))

    return render_template('blog/update.html', post=post)


# =========================================================================================== #
# ELIMINAR POST
# =========================================================================================== #
@bp.route('/<int:id>/delete', methods=('POST',))
@login_required
def delete(id):
    get_post(id)
    db = get_db()
    db.execute('DELETE FROM post WHERE id = ?', (id,))
    db.commit()
    return redirect(url_for('blog.index'))

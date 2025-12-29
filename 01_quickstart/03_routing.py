# =========================================================================================== #
# NOTAS:
# - Reglas de conversión de rutas en Flask:
#   string -> (default) acepta cualquier texto sin barras
#   int    -> acepta enteros positivos
#   float  -> acepta valores de punto flotante positivos
#   path   -> como string pero también acepta barras
#   uuid   -> acepta cadenas UUID
# =========================================================================================== #

from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)

# Ruta con variable rules
@app.route('/user/<username>')
def show_user_profile(username):
    return f'User {escape(username)}'

# Ruta con variable entera
@app.route('/post/<int:post_id>')
def show_post(post_id):
    return f'Post {post_id}'

# Ruta con subruta
@app.route('/path/<path:subpath>')
def show_subpath(subpath):
    # show the subpath after /path/
    return f'Subpath {escape(subpath)}'

# Ruta con redirección → '/' al final
@app.route("/usuarios/")
def usuarios():
    return "Lista de usuarios"
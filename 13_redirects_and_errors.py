# =========================================================================================== #
# NOTAS:
# - Usamos "redirect()" para redireccionar a otra ruta
# - Usamos "abort()" para lanzar errores HTTP (400, 401, 403, 404, 500, etc.)
# - Por dejefectos e muestra una página de error genérica, pero podemos customizarla 
#   usando el decorador "errorhandler()"
# - Al ejecutarse el "render_template()", flask asume que el codigo de error es 200, 
#   por eso en el ejemplo de abajo se indica explicitamente el código 404
# =========================================================================================== #
from flask import Flask, abort, redirect, url_for, render_template

app = Flask(__name__)


# Ejemplo de Redirect
@app.route('/')
def index():
    return redirect(url_for('login'))

# Ejemplo de Abort
@app.route('/login')
def login():
    abort(401)
    this_is_never_executed()

# Decorador para customizar el error de la página
@app.errorhandler(404)
def page_not_found(error):
    return render_template('page_not_found.html'), 404

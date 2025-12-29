# =========================================================================================== #
# NOTAS:
# - Usamos "redirect()" para redireccionar a otra ruta
# - Usamos "abort()" para lanzar errores HTTP (400, 401, 403, 404, 500, etc.)
# - Por dejefectos e muestra una página de error genérica, pero podemos customizarla 
#   usando el decorador "errorhandler()"
# - Al ejecutarse el "render_template()", flask asume que el codigo de error es 200, 
#   por eso en el ejemplo de abajo se indica explicitamente el código 404
# =========================================================================================== #
from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)

@app.route("/hello")
def hello():
    name = request.args.get("name", "Flask")
    return f"Hello, {escape(name)}!"
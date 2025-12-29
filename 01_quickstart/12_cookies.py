# =========================================================================================== #
# NOTAS:
# - Las cookies son datos que el navegador guarda y envía en cada request.
# - En Flask:
#       * Se leen desde: request.cookies
#       * Se escriben usando: response.set_cookie()
#
# - request.cookies es un diccionario con todas las cookies enviadas por el cliente.
# - Usar siempre:
#       request.cookies.get("clave")
#   en vez de:
#       request.cookies["clave"]
#   para evitar KeyError si la cookie no existe.
#
# - Las cookies se configuran SIEMPRE sobre el objeto response.
# - Como Flask normalmente devuelve strings, se debe usar make_response() cuando
#   se quiere modificar la respuesta (por ejemplo, agregar cookies).
#
# - Si necesitas guardar datos importantes del usuario, usa "session" en vez de cookies
#   directamente, ya que Flask agrega seguridad encima de ellas.
# =========================================================================================== #

from flask import Flask, request, make_response, render_template_string

app = Flask(__name__)

# ============================ LEER COOKIE ================================= #

@app.route("/")
def index():
    username = request.cookies.get("username", "Invitado")
    return f"Hola {username}"

# ============================ CREAR COOKIE ================================ #

@app.route("/set/<name>")
def set_cookie(name):
    resp = make_response(f"Cookie creada para {name}")
    resp.set_cookie("username", name)
    return resp

# ============================ BORRAR COOKIE =============================== #

@app.route("/delete")
def delete_cookie():
    resp = make_response("Cookie eliminada")
    resp.set_cookie("username", "", expires=0)
    return resp

# =========================================================================================== #

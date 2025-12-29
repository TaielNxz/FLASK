# =========================================================================================== #
# NOTAS:
# - Todo lo que retorna una vista en Flask es convertido automáticamente en un objeto Response.
#
# - Flask interpreta el valor de retorno según su tipo:
#     * Response      → se devuelve directamente
#     * str           → cuerpo HTML, status 200, mimetype text/html
#     * dict / list   → se convierte en JSON automáticamente (jsonify)
#     * generator     → respuesta en streaming
#     * tuple         → permite personalizar status y headers:
#           (response, status)
#           (response, headers)
#           (response, status, headers)
#
# - Si nada de esto coincide, Flask asume que el retorno es una aplicación WSGI válida.
#
# - Para modificar headers, cookies o el status manualmente,
#   se debe crear el objeto Response usando make_response().
# =========================================================================================== #

from flask import Flask, make_response, render_template_string

app = Flask(__name__)

# ============================ RESPUESTAS BÁSICAS ============================ #

@app.route("/text")
def text_response():
    return "Respuesta simple"

@app.route("/json")
def json_response():
    return {"status": "ok", "value": 42}

@app.route("/custom-status")
def custom_status():
    return "No autorizado", 401

# ============================ RESPONSE CON HEADERS =========================== #

@app.route("/headers")
def with_headers():
    resp = make_response("Respuesta con header personalizado", 200)
    resp.headers["X-App-Version"] = "1.0"
    return resp

# ============================ ERROR HANDLER ================================= #

@app.errorhandler(404)
def not_found(error):
    html = "<h1>404 - Página no encontrada</h1>"
    resp = make_response(render_template_string(html), 404)
    resp.headers["X-Error-Type"] = "NotFound"
    return resp

# =========================================================================================== #

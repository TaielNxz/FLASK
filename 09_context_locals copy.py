# =========================================================================================== #
# NOTAS:
# - En Flask, objetos como "request", "session", "g" y "current_app" parecen globales,
#   pero en realidad son "proxies" a datos que pertenecen a cada request.
# - Cada petición HTTP tiene su propio "contexto". Flask asocia ese contexto al hilo (thread)
#   o sistema de concurrencia que esté manejando la petición.
# - Gracias a esto, múltiples usuarios pueden usar la app al mismo tiempo sin pisarse datos.
#
# - Problema típico: si queremos usar "request" fuera de una petición activa,
#   Flask lanza el error: "Working outside of request context".
#
# - Esto ocurre especialmente durante testing, cuando no hay una request real.
# - La solución es crear un contexto de petición manualmente usando:
#       app.test_request_context()
#   o bien:
#       app.request_context(environ)
#
# - El contexto creado con "with" existe solo dentro del bloque y luego se destruye.
# =========================================================================================== #

from flask import Flask, request

app = Flask(__name__)

# Ruta normal: acá sí existe un contexto de request
@app.route("/hello", methods=["GET", "POST"])
def hello():
    return f"Method: {request.method} | Path: {request.path}"

# ===================== EJEMPLO DE TEST / USO MANUAL DE CONTEXTO ========================#=== #

# Simulamos una petición sin que venga del navegador
with app.test_request_context("/hello", method="POST"):
    # Dentro de este bloque, "request" funciona como si hubiera una petición real
    assert request.path == "/hello"
    assert request.method == "POST"

    print("Request simulada OK:")
    print("Path:", request.path)
    print("Method:", request.method)

# Fuera del bloque, el contexto ya no existe
# Acceder a request acá causaría error

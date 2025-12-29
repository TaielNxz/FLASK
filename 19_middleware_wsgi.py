# =========================================================================================== #
# NOTAS:
# - Un middleware WSGI es una capa intermedia entre el servidor y Flask.
# - Permite modificar requests y responses, agregar seguridad, manejar proxys,
#   compresión, CORS, autenticación, etc.
#
# - Flask expone su aplicación WSGI real en: app.wsgi_app
# - Para enganchar un middleware correctamente se debe envolver app.wsgi_app,
#   NO la variable app directamente.
#
# - Forma correcta:
#       app.wsgi_app = Middleware(app.wsgi_app)
#
# - Esto permite que "app" siga siendo la aplicación Flask y no el middleware,
#   evitando romper rutas, configuraciones y extensiones.
# =========================================================================================== #

from flask import Flask, request
from werkzeug.middleware.proxy_fix import ProxyFix

app = Flask(__name__)

# APLICANDO MIDDLEWARE
# Middleware útil cuando Flask corre detrás de Nginx, Docker, proxies, etc.
app.wsgi_app = ProxyFix(app.wsgi_app)

@app.route("/")
def index():
    # Con ProxyFix Flask puede leer correctamente la IP real del cliente
    return f"Cliente conectado desde: {request.remote_addr}"
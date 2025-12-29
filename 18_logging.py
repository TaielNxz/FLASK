# =========================================================================================== #
# NOTAS:
# - Flask tiene un sistema de logging integrado que permite registrar mensajes de diferentes niveles 
#   -------------------------------------------
#   Nivel     | Uso
#   -------------------------------------------
#   DEBUG	  | Datos técnicos para desarrollo
#   INFO	  | Eventos normales importantes
#   WARNING	  | Algo sospechoso, pero la app sigue
#   ERROR	  | Fallo serio en una operación
#   CRITICAL  | La app está en peligro
#   -------------------------------------------
#
# - Ejemplos:
#   app.logger.debug('A value for debugging')
#   app.logger.warning('A warning occurred (%d apples)', 42)
#   app.logger.error('An error occurred')
# =========================================================================================== #
from flask import Flask, request

app = Flask(__name__)

@app.route("/api/data", methods=["POST"])
def api_data():
    if not request.json:
        app.logger.warning("Request inválido desde %s", request.remote_addr)
        return "Bad Request", 400

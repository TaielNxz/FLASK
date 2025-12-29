# =========================================================================================== #
# NOTAS:
# - Los templates deben estar en una carpeta llamada "templates" en el mismo nivel que este archivo.
#
# - Caso 1: un modulo
#   /application.py
#   /templates
#       /hello.html
#
# - Caso 2: un paquete
#   /application
#      /__init__.py
#      /templates
#         /hello.html
# =========================================================================================== #
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/hello/')
@app.route('/hello/<name>')
def hello(name=None):
    return render_template('hello.html', person=name)
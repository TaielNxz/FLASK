# =========================================================================================== #
# NOTAS:
# - Flask tiene un sistema para mostrar mensajes temporales al usuario llamado "flashing".
# - Estos mensajes se crean en una petición (request) y se eliminan automáticamente después
#   de ser mostrados.
# =========================================================================================== #
from flask import Flask, flash, redirect, url_for

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    if ok:
        flash("Bienvenido")
    else:
        flash("Usuario o contraseña incorrectos")
    return redirect(url_for('index'))

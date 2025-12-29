# =========================================================================================== #
# NOTAS:
# - Por defecto, las rutas en Flask responden solo a solicitudes GET.
# - Para manejar otros métodos HTTP (como POST, PUT, DELETE), se debe especificarlo en el
#   decorador de la ruta usando el parámetro `methods`.
# - Flaks tambien provee decoradores específicos para cada método HTTP, como `@app.post()`,
#   `@app.get()`, etc.
# =========================================================================================== #
from flask import Flask, request

app = Flask(__name__)

# Opcion 1: Usando 'methods' en el decorador
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        return "do_the_login"
    else:
        return "show_the_login_form"

# Opcion 2: Usando decoradores separados
@app.get('/login')
def login_get():
    return "show_the_login_form"

@app.post('/login')
def login_post():
    return "do_the_login"
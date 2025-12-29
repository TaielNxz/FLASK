# =========================================================================================== #
# NOTAS:
# - Es el mecanismo para generar URLs a partir del nombre de una función de ruta, no escribiendo 
#   la URL directamente.
#
# - En vez de hacer esto:
#   ```
#   <a href="/login">Login</a>
#   ```
#
# - Hacemos esto:
#   ```
#   <a href="{{ url_for('login') }}">Login</a>
#   ```
#   Y Flask se encarga del resto.
#
# - Ventajas:
#   1. Es mas descriptivo `url_for('login')` dice claramente “quiero ir al login”
#   2. Si la URL del login cambia, solo hay que cambiarla en un sitio, no hayu que tocar ningún
#      template.
#   3. Maneja caracteres especiales automáticamente (por ejemplo espacios en URLs).
#   4. Evita errores de rutas relativas
#   5. Funciona aunque la app no esté en la raíz del sitio
# =========================================================================================== #
from flask import Flask, url_for

app = Flask(__name__)

@app.route('/')
def index():
    return 'index'

@app.route('/login')
def login():
    return 'login'

@app.route('/user/<username>')
def profile(username):
    return f'{username}\'s profile'

with app.test_request_context():
    print(url_for('index'))                         # /
    print(url_for('login'))                         # /login
    print(url_for('login', next='/'))               # /login?next=/
    print(url_for('profile', username='John Doe'))  # /user/John%20Doe
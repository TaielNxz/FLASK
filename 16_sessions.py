# =========================================================================================== #
# NOTAS:
# - En Flask, existe el objeto 'session' que permite almacenar información específica del usuario
#   entre diferentes solicitudes (requests).
# - El objeto 'session' utiliza cookies para identificar a los usuarios y almacenar datos 
#   en el lado del cliente. 
# - Estos datos son firmados criptográficamente utilizando una secret key. El usuario puede leer 
#   los datos pero no puede modificarlos sin conocer la secret key. 
# - Para crear una secret key, podemos usar el módulo 'secrets' de Python. Por ejemplo:
#   ```
#   python -c 'import secrets; print(secrets.token_hex())'
#   ````
# =========================================================================================== #
from flask import Flask, url_for, session, redirect, request

app = Flask(__name__)

app.secret_key = b'_5#y2L"F4Q8z\n\xec]/'

@app.route('/')
def index():
    if 'username' in session:
        return f'Logged in as {session["username"]}'
    return 'You are not logged in'

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        session['username'] = request.form['username']  # Guarda el nombre dentro de la sesión del usuario.

        return redirect(url_for('index'))
    return '''
        <form method="post">
            <p><input type=text name=username>
            <p><input type=submit value=Login>
        </form>
    '''

@app.route('/logout')
def logout():
    session.pop('username', None)  # Borra ese dato de su sesión.
    return redirect(url_for('index'))

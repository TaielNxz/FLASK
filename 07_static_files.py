# =========================================================================================== #
# NOTAS:
# - Flask sirve archivos estáticos (como CSS, JavaScript, imágenes, etc.) desde una carpeta 
#   llamada `static` por defecto.
# - Los archivos estaticos deben estar en el fileSystem en la carpeta `/static`. 
#
# - Por ejemplo, si tenemos un archivo CSS llamado `style.css`, debe estar en: 
#   `/static/style.css`
#
# - Para referenciar estos archivos en los templates HTML, usamos la función 
#   `url_for('static', filename='style.css')`.
# =========================================================================================== #
from flask import Flask, url_for

app = Flask(__name__)

@app.route('/')
def index():    
    return '''
    <html>
        <head>
            <link rel="stylesheet" type="text/css" href="{}">
        </head>
        <body>
            <h1>Hola, Mundo!</h1>
        </body>
    </html>
    '''.format(url_for('static', filename='style.css'))

@app.route('/image')
def image():
    return '''
    <html>
        <body>
            <h1>Imagen de ejemplo</h1>
            <img src="{}" alt="Ejemplo de imagen">
        </body>
    </html>
    '''.format(url_for('static', filename='example.png'))
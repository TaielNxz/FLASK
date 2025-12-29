# =========================================================================================== #
# NOTAS:
# - El objeto "request" representa la petición HTTP actual.
# - Contiene información enviada por el cliente: método, datos de formulario, parámetros de URL,
#   headers, cookies, archivos, IP, etc.
#
# - request.method -> indica el método HTTP: GET, POST, PUT, DELETE, etc.
# - request.form   -> datos enviados en formularios (POST o PUT).
# - request.args   -> parámetros enviados en la URL (?clave=valor).
#
# - Acceder a una clave inexistente en request.form usando [] produce KeyError y
#   Flask devuelve automáticamente un 400 Bad Request.
# - Para evitar errores y mejorar la UX, se recomienda usar .get() con valor por defecto.
#
# - Los parámetros de la URL también deben accederse con .get() para evitar errores
#   cuando el usuario manipula la URL manualmente.
# =========================================================================================== #

from flask import Flask, request, render_template

app = Flask(__name__)

# ============================= EJEMPLO: FORMULARIO DE LOGIN ================================ #

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if username == "admin" and password == "1234":
            return f"Bienvenido, {username}"
        else:
            error = "Usuario o contraseña inválidos"

    return render_template("login.html", error=error)

# ============================= EJEMPLO: PARÁMETROS EN URL ================================= #

@app.route("/search")
def search():
    keyword = request.args.get("q", "")
    return f"Buscando: {keyword}"

# Ejemplo de URL:
# /search?q=flask

# ========================================================================================= #
# RECORDATORIO:
# - request.form  -> POST / PUT
# - request.args  -> parámetros ?clave=valor
# - Usar .get() evita errores y mejora la experiencia del usuario
# ========================================================================================= #
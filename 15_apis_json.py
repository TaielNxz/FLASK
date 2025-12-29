# =========================================================================================== #
# NOTAS:
# - Si se reotrna un diccionario o una lista, Flask lo convierte automáticamente a JSON
# - Para tipos de datos mas complejos, podemos usar librerias de serialización para convertirlos 
#   a JSON como marshmallow o pydantic
# =========================================================================================== #
from flask import Flask, url_for

app = Flask(__name__)

@app.route("/me")
def me_api():
    user = get_current_user()
    return {
        "username": user.username,
        "theme": user.theme,
        "image": url_for("user_image", filename=user.image),
    }

@app.route("/users")
def users_api():
    users = get_all_users()
    return [user.to_json() for user in users]
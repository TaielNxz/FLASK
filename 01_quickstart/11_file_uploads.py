# =========================================================================================== #
# FILE UPLOADS — NOTAS:
# - Para subir archivos, el formulario HTML DEBE usar:
#       enctype="multipart/form-data"
#   Si no, el navegador NO enviará el archivo.
#
# - Los archivos subidos llegan en: request.files
# - Cada archivo se comporta como un archivo Python normal, pero además tiene:
#       file.save(ruta)
#
# - NUNCA confiar en file.filename directamente (puede ser manipulado).
# - Siempre usar secure_filename() antes de guardar.
#
# - Buenas prácticas:
#   * Validar extensión
#   * Limitar tamaño
#   * Guardar fuera del código fuente
# =========================================================================================== #

from flask import Flask, request, render_template
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "pdf", "txt"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

# ============================= EJEMPLO: SUBIDA DE ARCHIVOS ================================ #

@app.route("/upload", methods=["GET", "POST"])
def upload_file():
    message = ""

    if request.method == "POST":
        if "file" not in request.files:
            message = "No se envió ningún archivo"
        else:
            file = request.files["file"]

            if file.filename == "":
                message = "Nombre de archivo vacío"
            elif not allowed_file(file.filename):
                message = "Tipo de archivo no permitido"
            else:
                filename = secure_filename(file.filename)
                path = os.path.join(UPLOAD_FOLDER, filename)
                file.save(path)
                message = f"Archivo guardado como: {filename}"

    return render_template("upload.html", message=message)

# =========================================================================================== #

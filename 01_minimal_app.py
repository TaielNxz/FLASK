# =========================================================================================== #
# NOTAS:
# - `escape()` sirve para proteger la aplicación de ataques XSS (Cross-Site Scripting).
# - Un ejemplo de XSS: 
#   supongamos que alguien manda un script malicioso como este en un parámetro de URL:
#   
#   <script>alert("CAGASTE")</script>
#   
#   Si la aplicacion lo muestra directamente cómo se ve abajo, el navegador lo va a ejecutar.
#   
#   return f"<p>{mensaje}</p>"
#   
# - Para esto usamos `escape()`. lo que hace es convertir caracteres especiales en su 
#   equivalente seguro en HTML. Por ejemplo, convierte `<` en `&lt;`, `>` en `&gt;`, y `&` en 
#   `&amp;`, etc. 
# - Entonces, en lugar de tomarlo cómo código ejecutable, lo muestra como texto:
#   
#   &lt;script&gt;alert("CAGASTE")&lt;/script&gt;
#        
# =========================================================================================== #
from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)

@app.route("/saludo")
def saludo():
    nombre = request.args.get("nombre", "")
    nombre = escape(nombre)
    return f"<h1>Hola {nombre}</h1>"
# =========================================================================================== #
# NOTAS:
# - En Flask, la barra final / cambia el significado de la URL.
# - Flask usa eso para decidir:
#   cuándo redirigir
#   cuándo devolver 404
#   y cómo mantener URLs únicas (importantísimo para SEO y orden del sistema)
#
# - Caso 1 — Con / al final
#   Esta ruta SI espera barra final.
#   Si escribieramos `/projects` nos daría un `302 Redirect`
#   Cuando ponemos la `/` al final, Flask lo interpreta como una carpeta
#
# - Caso 2 — Sin / al final
#   Esta ruta NO espera barra final.
#   Si escribieramos `/about/` nos daría un `404 Not Found`
#   Cuando no ponemos la `/` al final, Flask lo interpreta como un archivo
#
# - ¿Por qué Flask hace esto?
#   Sin esta regla, esto serían dos páginas distintas:
#   ```
#   /projects
#   /projects/
#   ```
#   Lo cual sería contenido duplicado
#
# - Ejemplo de uso:
#   Hay una convención de como usar esto correctamente.
#   Si el endpoint representa una sección o grupo de cosas -> termina en `/`
#   Si el endpoint representa una página o recurso puntual -> sin `/`
#   ```
#   /blog/        ← colección
#   /blog/post-1  ← recurso
#   ```
# =========================================================================================== #
from flask import Flask

app = Flask(__name__)

@app.route('/projects/')
def projects():
    return 'The project page'

@app.route('/about')
def about():
    return 'The about page'
import os

from flask import Flask


def create_app(test_config=None):
    
    # __name__ es el nombre del módulo actual
    # instance_relative_config=True indica que la configuración se cargará desde la carpeta instance, localizada fuera del paquete "flaskr"
    app = Flask(__name__, instance_relative_config=True, template_folder="templates", static_folder="static")
    
    # Se setea la configuracion predeterminada
    app.config.from_mapping(
        SECRET_KEY='dev',
        DATABASE=os.path.join(app.instance_path, 'flaskr.sqlite'),
    )

    if test_config is None:
        # Sobreescribir la configuracion default con la configuración de config.py si existe
        app.config.from_pyfile('config.py', silent=True)
    else:
        # Sino, cargar la configuración de prueba proporcionada
        app.config.from_mapping(test_config)

    # Asegurarse de que la carpeta instance exista
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # Ruta de ejemplo para verificar que la aplicación funciona
    @app.route('/hello')
    def hello():
        return 'Hello, World!'

    @app.route('/')
    def index():
        return 'Home'

    from . import db
    from . import auth
    db.init_app(app)
    app.register_blueprint(auth.bp)
    
    return app
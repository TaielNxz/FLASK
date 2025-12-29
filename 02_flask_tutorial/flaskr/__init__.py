import os

from flask import Flask


def create_app(test_config=None):
    
    # __name__ es el nombre del módulo actual
    # instance_relative_config=True indica que la configuración se cargará desde la carpeta instance, localizada fuera del paquete "flaskr"
    app = Flask(__name__, instance_relative_config=True)
    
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

    from . import db, auth, blog
    
    # Inicializar la base de datos con la app
    db.init_app(app)
    
    # Registrar los Blueprints
    app.register_blueprint(auth.bp)
    app.register_blueprint(blog.bp)
    
    # Hace que "/" apunte al index del blog
    app.add_url_rule('/', endpoint='index')

    return app
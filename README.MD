
##### https://flask.palletsprojects.com/en/stable/


1 - Crear Entrono Virual
```
python -m venv .venv   
```

2 - Activar Entorno Virutal
```
.venv\Scripts\activate.bat
```

3 - Instalar Flask
```
python -m pip install Flask
```

4 - Crear el requirements.txt
```
python -m pip freeze > requirements.txt
```

5 - Iniciar Servidor de Flask
`flask run` activa el modo debug, por lo que el servidor se recarga automaticamente si hay cambios en el código
```
flask --app nombre_archivo run  <== el nombre_archivo no debe tener .py en el comando
flask --app app run             <== ejemplo para app.py
```
Si el archivo se llama app.py, se puede simplificar de la siguiente manera
```
flask run  
```
Opcionalemente, se puede utilizar `--host=0.0.0.0` para que el servidor sea público
```
flask run --host=0.0.0.0  
```
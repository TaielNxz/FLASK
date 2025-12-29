## Convertir proyecto Flask en paquete instalable

Pasos para convertir una aplicación Flask en un **paquete de Python instalable**, para que pueda ejecutarse, importarse y desplegarse como otra librería cualquiera.

---

#### Importante

> [!WARNING]  
> Todo pip install de este proyecto debe ejecutarse con el entorno virtual activo:
> ```
> (.venv)
> ```
> Nunca hay que instalar fuera del entorno virtual.

#### Estructura base del proyecto

```
02_flask_tutorial/
│
├── flaskr/
│ ├── init.py
│ ├── auth.py
│ ├── blog.py
│ ├── db.py
│ ├── templates/
│ └── static/
│
├── .venv/
└── pyproject.toml
```

---

#### Paso 1 — Crear `pyproject.toml`

En la carpeta raíz del proyecto, crear el archivo: `pyproject.toml` con el siguiente contenido:

```toml
[project]
name = "flaskr"
version = "1.0.0"
description = "Blog app built with Flask."
dependencies = [
    "flask",
]

[build-system]
requires = ["flit_core<4"]
build-backend = "flit_core.buildapi"
```

---

#### Paso 2 — Activar entorno virtual

En PowerShell:
```
.\.venv\Scripts\Activate
```
Confirmar que la consola muestre:
```
(.venv)
```

---

#### Paso 3 — Instalar sistema de build
```
pip install flit_core
```

---

#### Paso 4 — Instalar el proyecto en modo desarrollo
Desde la carpeta raíz (donde está pyproject.toml):
```
pip install -e .
```
Si todo está correcto deberia mostrarse:
```
Successfully installed flaskr-1.0.0
```

---

#### Paso 5 — Verificaciones
```
pip list
```
Debería aparecer:
```
flaskr  1.0.0  <ruta del proyecto>
```
Probar en Python:
```
python
>>> import flaskr
>>> flaskr
```
Si no hay errores = proyecto instalado correctamente

---
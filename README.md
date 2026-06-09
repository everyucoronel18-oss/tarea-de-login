Single-database configuration for Flask.

# Proyecto Flask CRUD

Proyecto desarrollado con Flask usando:

- Flask
- Flask SQLAlchemy
- Flask Migrate
- SQLite

---

# Instalación

Crear entorno virtual:

```bash
python -m venv venv
```

Activar entorno virtual:

```bash
venv\Scripts\activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

---

# Ejecutar proyecto

Configurar Flask:

```bash
set FLASK_APP=run.py
```

Ejecutar aplicación:

```bash
python run.py
```

o:

```bash
flask run
```

---

# Migraciones

Inicializar migraciones:

```bash
flask db init
```

Crear migración:

```bash
flask db migrate -m "primera migracion"
```

Actualizar base de datos:

```bash
flask db upgrade
```

---

# Tecnologías utilizadas

- Python
- Flask
- SQLAlchemy
- SQLite
- Bootstrap

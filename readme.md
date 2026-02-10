# Laboratorio de Django: Gestión de Artistas y Álbumes (API REST)

Este laboratorio está diseñado para aprender y reforzar sus conocimientos de Python y Django mediante la creación de un sistema de gestión musical. Se utiliza Django Rest Framework (DRF) para la generación de una API REST que permite administrar un catálogo de artistas y sus respectivos álbumes.

El proyecto aplica el uso de Modelos en Django, relaciones de clave foránea (ForeignKey), manejo de archivos multimedia para las portadas y seguridad mediante autenticación.

## Datos del estudiante
- **Nombre:** Jennifer Simba
- **Carrera:** Ing. Software 

## Objetivos 
- Aplicar conceptos del Paradigma Orientado a Objetos (POO) mediante Modelos de Django.
- Desarrollar un backend con API REST funcional para operaciones CRUD (Crear, Leer, Actualizar, Borrar).
- Implementar la gestión de archivos Media para el almacenamiento de portadas de álbumes.
- Reforzar el uso de bases de datos relacionales y migraciones.

## Tareas a realizar
1. Generación de Modelos de **Artist** y **Album**.
2. Configuración de relaciones uno a muchos (Un artista tiene muchos álbumes).
3. Generación de migraciones y administración mediante el sitio de Admin de Django.
4. Creación de Serializers y ViewSets para exponer la API.
5. Configuración de `settings.py` para servir archivos de imagen (MEDIA).

## Instalación del ambiente

### Requerimientos
- Python 3.10 o superior
- SQLite (desarrollo) o PostgreSQL

### Windows
Instalación de gestor de ambientes virtuales:
~~~
pip install virtualenv
~~~
Creación del ambiente virtual:
~~~
py -m venv .venv
~~~
Activación del ambiente virtual:
~~~
.venv\Scripts\activate
~~~
Instalación de dependencias:
~~~
pip install -r requirements.txt
~~~

## Comandos útiles

### Iniciar servidor
~~~
python manage.py runserver
~~~
Acceso local: <http://localhost:8000>

### Generar archivos de migración y migrar
~~~
python manage.py makemigrations
python manage.py migrate
~~~

### Crear Súper Usuario (Acceso Admin)
~~~
python manage.py createsuperuser
~~~

### Almacenar dependencias
~~~
pip freeze > requirements.txt
~~~

# Nota
Para la configuración de imágenes, asegúrese de que su `urls.py` incluya:
`static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)`

# Ejemplos de Conexión (settings.py)

### SQLite (Por defecto)
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
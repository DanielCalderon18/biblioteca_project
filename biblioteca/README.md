# Biblioteca Project

Aplicación web desarrollada con Django que permite registrar autores, libros y reseñas.

## Requisitos

- Python 3.x
- Django 6.x

## Instalación y ejecución local

1. Clona el repositorio:
   git clone <url-del-repositorio>
   cd biblioteca_project

2. Instala Django:
   pip install django

3. Aplica las migraciones:
   python manage.py migrate

4. Carga los datos iniciales:
   python manage.py shell
   >>> exec(open('poblar_datos.py').read())

5. Crea un superusuario:
   python manage.py createsuperuser

6. Inicia el servidor:
   python manage.py runserver

7. Abre el navegador en:
   http://127.0.0.1:8000/admin
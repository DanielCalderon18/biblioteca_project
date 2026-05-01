# Análisis del Ejercicio - Introducción a Django

## ¿Qué es el ORM de Django?

El ORM (Object-Relational Mapper) de Django permite interactuar con la base de datos
usando código Python en lugar de SQL. Cada modelo es una clase Python que representa
una tabla en la base de datos, y cada atributo representa una columna.

## Modelos implementados

Se definieron 3 modelos con las siguientes relaciones:

- **Autor**: contiene nombre y nacionalidad.
- **Libro**: se relaciona con Autor mediante una ForeignKey (un autor puede tener
  muchos libros).
- **Resena**: se relaciona con Libro mediante una ForeignKey (un libro puede tener
  muchas reseñas).

## ¿Por qué se usa __str__()?

El método __str__() permite que cada objeto se muestre de forma legible en el panel
de administración. Sin él, Django mostraría algo como "Autor object (1)" en lugar
del nombre real del autor.

## Validadores personalizados

Se implementaron validadores para garantizar la integridad de los datos:

- En **Autor**: valida que el nombre no sea vacío o solo espacios.
- En **Libro**: valida que el resumen tenga al menos 20 caracteres.
- En **Resena**: valida que la calificación esté entre 1 y 5.

## Panel de administración

Se registraron los modelos en admin.py, lo que permite realizar operaciones CRUD
(Crear, Leer, Actualizar, Eliminar) directamente desde el navegador sin necesidad
de escribir código adicional.

## Script de carga de datos

Se creó el archivo poblar_datos.py para automatizar la inserción de datos iniciales
usando el ORM de Django, ejecutándolo desde la shell con:
python manage.py shell
>>> exec(open('poblar_datos.py').read())

## Conclusión

Este ejercicio permitió comprender cómo Django facilita el desarrollo web mediante
su ORM, su panel de administración automático y su sistema de migraciones, reduciendo
significativamente el tiempo de desarrollo comparado con otros enfoques.
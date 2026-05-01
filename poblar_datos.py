from biblioteca.models import Autor, Libro, Resena
from datetime import date

# Crear autores
autor1 = Autor.objects.create(nombre="Gabriel García Márquez", nacionalidad="Colombiana")
autor2 = Autor.objects.create(nombre="Isabel Allende", nacionalidad="Chilena")

# Crear libros
libro1 = Libro.objects.create(
    titulo="Cien años de soledad",
    autor=autor1,
    fecha_publicacion=date(1967, 6, 5),
    resumen="Novela emblemática del realismo mágico latinoamericano."
)
libro2 = Libro.objects.create(
    titulo="El amor en los tiempos del cólera",
    autor=autor1,
    fecha_publicacion=date(1985, 9, 5),
    resumen="Historia de amor que transcurre a lo largo de décadas en el Caribe."
)
libro3 = Libro.objects.create(
    titulo="La casa de los espíritus",
    autor=autor2,
    fecha_publicacion=date(1982, 1, 1),
    resumen="Saga familiar que mezcla realismo mágico con historia política de Chile."
)

# Crear reseñas
Resena.objects.create(libro=libro1, texto="Una obra maestra imprescindible.", calificacion=5)
Resena.objects.create(libro=libro2, texto="Hermosa historia de amor y paciencia.", calificacion=4)
Resena.objects.create(libro=libro3, texto="Poderosa y emotiva novela generacional.", calificacion=5)

print("✅ Datos cargados correctamente.")
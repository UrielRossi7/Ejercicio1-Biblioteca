from modelos import Libro, Miembro
from excepciones import LibroNoDisponible, LibroNoPrestado

class Biblioteca:
    def __init__(self):
        self.lista_libros = []
        self.lista_miembros = []

    def agregar_libro(self, titulo, autor, isbn):
        nuevo = Libro(titulo, autor, isbn)
        self.lista_libros.append(nuevo)
        print(" Libro agregado correctamente ")

    def agregar_miembro(self, nombre, dni):
        nuevo = Miembro(nombre, dni)
        self.lista_miembros.append(nuevo)
        print(" Miembro registrado ")

    def prestar(self, isbn_libro, dni_miembro):
        libro_encontrado = None
        for l in self.lista_libros:
            if l.isbn == isbn_libro:
                libro_encontrado = l
                break
        
        miembro_encontrado = None
        for m in self.lista_miembros:
            if m.dni == dni_miembro:
                miembro_encontrado = m
                break

        if libro_encontrado == None:
            print("El libro no existe en la biblioteca.")
            return
        if miembro_encontrado == None:
            print("El miembro no está registrado.")
            return

        try:
            if libro_encontrado.estado == "prestado":
                raise LibroNoDisponible("Error: Ese libro ya está prestado.")
            
            libro_encontrado.estado = "prestado"
            libro_encontrado.prestado_a = miembro_encontrado.nombre
            miembro_encontrado.libros_en_mano.append(libro_encontrado)
            print(f"Préstamo realizado: El libro {libro_encontrado.titulo} fue prestado a: {miembro_encontrado.nombre}")
            
        except LibroNoDisponible as e:
            print(e)

    def devolver(self, isbn_libro, dni_miembro):
        libro_encontrado = None
        for l in self.lista_libros:
            if l.isbn == isbn_libro:
                libro_encontrado = l
                break
        
        miembro_encontrado = None
        for m in self.lista_miembros:
            if m.dni == dni_miembro:
                m=miembro_encontrado = m
                break

        if libro_encontrado == None or miembro_encontrado == None:
            print("No se encontraron los datos para la devolución.")
            return

        try:
            if libro_encontrado not in miembro_encontrado.libros_en_mano:
                raise LibroNoPrestado("Error: Este miembro no tenía prestado este libro.")
            
            libro_encontrado.estado = "disponible"
            libro_encontrado.prestado_a = None
            miembro_encontrado.libros_en_mano.remove(libro_encontrado)
            print(f"El libro {libro_encontrado.titulo} devuelto por {miembro_encontrado.nombre}")

        except LibroNoPrestado as e:
            print(e)

    def ver_libros(self):
        print(" LISTA DE LIBROS DE LA BIBLIOTECA ")
        for l in self.lista_libros:
            l.mostrar_info()

    def ver_miembros(self):
        print(" LISTA DE MIEMBROS DE LA BIBLIOTECA ")
        for m in self.lista_miembros:
            m.mostrar_info()
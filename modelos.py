class Libro:
    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.estado = "disponible"
        self.prestado_a = None

    def mostrar_info(self):
        print(f"Libro: '{self.titulo}' | Autor: {self.autor} | ISBN: {self.isbn} | Estado: {self.estado}")

class Miembro:
    def __init__(self, nombre, dni):
        self.nombre = nombre
        self.dni = dni
        self.libros_en_mano = []

    def mostrar_info(self):
        titulos = []
        for libro in self.libros_en_mano:
            titulos.append(libro.titulo)
        
        if len(titulos) == 0:
            lista_final = "Ninguno"
        else:
            lista_final = ", ".join(titulos)
        print(f"Miembro: {self.nombre} | DNI: {self.dni} | Libros prestados: [{lista_final}]")
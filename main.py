from biblio import Biblioteca

def menu():
    mi_biblioteca = Biblioteca()
    

    opcion = ""
    while opcion != "7":
        print(" MENU BIBLIOTECA ")
        print("1. Cargar nuevo libro")
        print("2. Cargar nuevo miembro")
        print("3. Pedir prestado un libro")
        print("4. Devolver un libro")
        print("5. Ver todos los libros")
        print("6. Ver todos los miembros")
        print("7. Salir")
        
        opcion = input("Elegí una opción: ")

        if opcion == "1":
            t = input("Titulo: ")
            a = input("Autor: ")
            i = input("ISBN: ")
            mi_biblioteca.agregar_libro(t, a, i)
            
        elif opcion == "2":
            n = input("Nombre: ")
            d = input("DNI: ")
            mi_biblioteca.agregar_miembro(n, d)
            
        elif opcion == "3":
            isbn_L = input("ISBN del libro a prestar: ")
            dni_M = input("DNI del miembro: ")
            mi_biblioteca.prestar(isbn_L, dni_M)
            
        elif opcion == "4":
            isbn_L = input("ISBN del libro a devolver: ")
            dni_M = input("DNI del miembro: ")
            mi_biblioteca.devolver(isbn_L, dni_M)
            
        elif opcion == "5":
            mi_biblioteca.ver_libros()
            
        elif opcion == "6":
            mi_biblioteca.ver_miembros()
            
        elif opcion == "7":
            print("Cerrando programa... ")
        else:
            print("Opción no válida, poné del 1 al 7.")

if __name__ == "__main__":
    menu()
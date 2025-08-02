from bibliotecaV2.clases.Biblioteca import Biblioteca
from bibliotecaV2.clases.Libro import Libro
from bibliotecaV2.clases.Socio import Socio

# =================== Datos de prueba =====================
biblioteca = Biblioteca()

libro1 = Libro("1984", "George Orwell", "123-A")
libro2 = Libro("El Principito", "Antoine de Saint-Exupéry", "456-B")
socio1 = Socio("001", "Ana García", "ana@mail.com")

socio1.registrar()
biblioteca.agregarSocio(socio1)
biblioteca.agregarLibro(libro1)
biblioteca.agregarLibro(libro2)

# =================== Menú interactivo =====================

def mostrarMenu():
    print("\n===== MENÚ BIBLIOTECA =====")
    print("1. Registrar nuevo socio")
    print("2. Listar socios")
    print("3. Agregar nuevo libro")
    print("4. Listar libros disponibles")
    print("5. Prestar un libro")
    print("6. Devolver un libro")
    print("7. Listar préstamos activos")
    print("0. Salir")

def registrarSocio():
    numero = input("Número de socio: ")
    nombre = input("Nombre completo: ")
    email = input("Correo electrónico: ")
    socio = Socio(numero, nombre, email)
    biblioteca.agregarSocio(socio)
    socio.registrar()

def registrarLibro():
    titulo = input("Título del libro: ")
    autor = input("Autor: ")
    isbn = input("ISBN: ")
    libro = Libro(titulo, autor, isbn)
    biblioteca.agregarLibro(libro)
    print(f"Libro '{titulo}' agregado.")

def prestarLibro():
    socio_id = input("Número de socio: ")
    isbn = input("ISBN del libro a prestar: ")
    biblioteca.agregarPrestamo(socio_id, isbn)

def devolverLibro():
    socio_id = input("Número de socio: ")
    isbn = input("ISBN del libro a devolver: ")
    biblioteca.devolverPrestamo(socio_id, isbn)

# =================== Bucle principal =====================
while True:
    mostrarMenu()
    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        registrarSocio()
    elif opcion == "2":
        biblioteca.listarSocios()
    elif opcion == "3":
        registrarLibro()
    elif opcion == "4":
        biblioteca.listarLibros()
    elif opcion == "5":
        prestarLibro()
    elif opcion == "6":
        devolverLibro()
    elif opcion == "7":
        biblioteca.listarPrestamos()
    elif opcion == "0":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción inválida. Intentá de nuevo.")

# def_init_(self,isbn,nombre,autor)
# self.isbn = entero
# self.nombre = texto
# self.autor = nombre edad apellido
# def_str_(self) 
# return f'{self.isbn},{self.nombre},{self.auto}

class Libro:
    def __init__(self, isbn, nombre, autor):
        self.isbn = isbn
        self.nombre = nombre
        self.autor = autor

    def __str__(self):
        return f'ISBN: {self.isbn}, Nombre: {self.nombre}, Autor: {self.autor}'

mi_libro = Libro("978-0321765723", "Think Python", "Allen B. Downey")
otro_libro = Libro("978-1593276034", "Automate the Boring Stuff", "Al Sweigart")
print(mi_libro)
print(otro_libro)
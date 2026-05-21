class Libro:

    def __init__(self, titulo, autor, isbn):

        if not isinstance(titulo, str):
            raise TypeError("El título debe ser texto")

        if not isinstance(autor, str):
            raise TypeError("El autor debe ser texto")

        if isbn == "":
            raise ValueError("El ISBN no puede estar vacío")

        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = True
        self.prestado_a = None

    def prestar(self, miembro):

        if self.disponible:

            self.disponible = False
            self.prestado_a = miembro

        else:
            print("El libro ya está prestado")

    def devolver(self):

        self.disponible = True
        self.prestado_a = None


class Miembro:

    def __init__(self, nombre, dni):

        if not isinstance(nombre, str):
            raise TypeError("El nombre debe ser texto")

        if not dni.isdigit():
            raise ValueError("El DNI debe ser numérico")

        self.nombre = nombre
        self.dni = dni
        self.libros = []

    def tomar_libro(self, libro):

        self.libros.append(libro)

    def devolver_libro(self, libro):

        self.libros.remove(libro)


class Biblioteca:

    def __init__(self):

        self.libros = {}
        self.miembros = {}

    def agregar_libro(self, libro):

        if libro.isbn in self.libros:
            print("Ya existe un libro con ese ISBN")

        else:
            self.libros[libro.isbn] = libro
            print(f"Libro agregado: {libro.titulo}")

    def agregar_miembro(self, miembro):

        self.miembros[miembro.dni] = miembro

    def prestar_libro(self, isbn, dni):

        try:

            libro = self.libros[isbn]
            miembro = self.miembros[dni]

            if libro.disponible:

                libro.prestar(miembro)
                miembro.tomar_libro(libro)

                print("Libro prestado correctamente")

            else:
                print("El libro no está disponible")

        except KeyError:
            print("Libro o miembro inexistente")

    def devolver_libro(self, isbn, dni):

        try:

            libro = self.libros[isbn]
            miembro = self.miembros[dni]

            libro.devolver()
            miembro.devolver_libro(libro)

            print("Libro devuelto correctamente")

        except KeyError:
            print("Error al devolver libro")

    def mostrar_estado(self):

        print("\n========== LIBROS ==========")

        for libro in self.libros.values():

            estado = "Disponible"

            if not libro.disponible:
                estado = f"Prestado a {libro.prestado_a.nombre}"

            print(f"""
Título: {libro.titulo}
Autor: {libro.autor}
ISBN: {libro.isbn}
Estado: {estado}
""")

        print("\n========== MIEMBROS ==========")

        for miembro in self.miembros.values():

            print(f"\nMiembro: {miembro.nombre}")

            if len(miembro.libros) == 0:
                print("No tiene libros prestados")

            else:

                print("Libros prestados:")

                for libro in miembro.libros:
                    print(f"- {libro.titulo}")


biblioteca = Biblioteca()

try:

    # LIBROS
    libro1 = Libro("Harry Potter y la Piedra Filosofal", "Rowling", "111")
    libro2 = Libro("Harry Potter y la Cámara Secreta", "Rowling", "222")
    libro3 = Libro("Harry Potter y el Prisionero de Azkaban", "Rowling", "333")

    # MISMO LIBRO REPETIDO PERO DISTINTO ISBN
    libro4 = Libro("Harry Potter y la Piedra Filosofal", "Rowling", "444")

    # OTRO AUTOR
    libro5 = Libro("Python Básico", "Perez", "555")

    # MIEMBROS
    miembro1 = Miembro("Juan", "12345678")
    miembro2 = Miembro("Ana", "87654321")

    # AGREGAR LIBROS
    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.agregar_libro(libro3)
    biblioteca.agregar_libro(libro4)
    biblioteca.agregar_libro(libro5)

    # AGREGAR MIEMBROS
    biblioteca.agregar_miembro(miembro1)
    biblioteca.agregar_miembro(miembro2)

    # PRÉSTAMOS
    biblioteca.prestar_libro("111", "12345678")
    biblioteca.prestar_libro("222", "87654321")

    # MOSTRAR ESTADO
    biblioteca.mostrar_estado()

    # DEVOLUCIÓN
    biblioteca.devolver_libro("111", "12345678")

    print("\n========== DESPUÉS DE DEVOLVER ==========")

    biblioteca.mostrar_estado()

except Exception as e:
    print("Error general:", e)

print("\n========== PRUEBA DE EXCEPCIONES ==========")

# VALUE ERROR
try:
    error = Miembro("Pedro", "abc")
except ValueError as e:
    print("ValueError:", e)

# TYPE ERROR
try:
    error = Libro(123, "Autor", "999")
except TypeError as e:
    print("TypeError:", e)

# ATTRIBUTE ERROR
try:
    print(libro1.precio)
except AttributeError as e:
    print("AttributeError:", e)

# INDEX ERROR
try:
    lista = [1]
    print(lista[10])
except IndexError as e:
    print("IndexError:", e)

# MODULE NOT FOUND ERROR
try:
    __import__("modulo_falso")
except ModuleNotFoundError as e:
    print("ModuleNotFoundError:", e)
# KEY ERROR
biblioteca.prestar_libro("999", "12345678")
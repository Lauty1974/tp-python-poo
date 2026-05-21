class Estudiante:

    def __init__(self, nombre, apellido, matricula, carrera):

        if not isinstance(nombre, str):
            raise TypeError("Nombre inválido")

        if matricula == "":
            raise ValueError("Matrícula vacía")

        self.nombre = nombre
        self.apellido = apellido
        self.matricula = matricula
        self.carrera = carrera
        self.cursos = []

    def inscribirse(self, curso):

        self.cursos.append(curso)

    def baja_curso(self, curso):

        self.cursos.remove(curso)


class Curso:

    def __init__(self, nombre, codigo, profesor, capacidad):

        if capacidad <= 0:
            raise ValueError("Capacidad inválida")

        self.nombre = nombre
        self.codigo = codigo
        self.profesor = profesor
        self.capacidad = capacidad
        self.estudiantes = []

    def hay_cupo(self):

        return len(self.estudiantes) < self.capacidad


class Facultad:

    def __init__(self):

        self.estudiantes = {}
        self.cursos = {}

    def agregar_estudiante(self, estudiante):

        self.estudiantes[estudiante.matricula] = estudiante

    def agregar_curso(self, curso):

        self.cursos[curso.codigo] = curso

    def inscribir(self, matricula, codigo):

        try:

            estudiante = self.estudiantes[matricula]
            curso = self.cursos[codigo]

            if curso.hay_cupo():

                curso.estudiantes.append(estudiante)
                estudiante.inscribirse(curso)

                print("Inscripción exitosa")

            else:
                print("No hay cupos")

        except KeyError:
            print("Curso o estudiante inexistente")

    def baja(self, matricula, codigo):

        try:

            estudiante = self.estudiantes[matricula]
            curso = self.cursos[codigo]

            curso.estudiantes.remove(estudiante)
            estudiante.baja_curso(curso)

            print("Baja realizada")

        except KeyError:
            print("Error en baja")

    def mostrar_estado(self):

        print("\nCURSOS")

        for curso in self.cursos.values():

            print(f"{curso.nombre} - Cupos disponibles: {curso.capacidad - len(curso.estudiantes)}")

        print("\nESTUDIANTES")

        for estudiante in self.estudiantes.values():

            print(f"{estudiante.nombre}")

            for curso in estudiante.cursos:
                print(f" - {curso.nombre}")


facultad = Facultad()

try:

    estudiante1 = Estudiante("Ana", "Lopez", "100", "Sistemas")

    curso1 = Curso("Python", "PY01", "Gomez", 2)

    facultad.agregar_estudiante(estudiante1)

    facultad.agregar_curso(curso1)

    facultad.inscribir("100", "PY01")

    facultad.mostrar_estado()

    # VALUE ERROR
    # error = Curso("Java", "J01", "Perez", -1)

    # TYPE ERROR
    # error = Estudiante(123, "Perez", "101", "Sistemas")

    # ATTRIBUTE ERROR
    # print(estudiante1.promedio)

    # INDEX ERROR
    # lista = [1]
    # print(lista[10])

    # MODULE NOT FOUND ERROR
    # import modulo_fake

except ValueError as e:
    print("ValueError:", e)

except TypeError as e:
    print("TypeError:", e)

except AttributeError as e:
    print("AttributeError:", e)

except IndexError as e:
    print("IndexError:", e)

except ModuleNotFoundError as e:
    print("ModuleNotFoundError:", e)
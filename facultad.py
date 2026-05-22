class Estudiante:

    def __init__(self, nombre, apellido, matricula, carrera):

        if not isinstance(nombre, str):
            raise TypeError("El nombre debe ser texto")

        if matricula == "":
            raise ValueError("La matrícula no puede estar vacía")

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
            raise ValueError("La capacidad debe ser mayor a 0")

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
        print(f"Estudiante agregado: {estudiante.nombre}")

    def agregar_curso(self, curso):

        self.cursos[curso.codigo] = curso
        print(f"Curso agregado: {curso.nombre}")

    def inscribir(self, matricula, codigo):

        try:

            estudiante = self.estudiantes[matricula]
            curso = self.cursos[codigo]

            if curso.hay_cupo():

                curso.estudiantes.append(estudiante)
                estudiante.inscribirse(curso)

                print("Inscripción realizada correctamente")

            else:
                print("No hay cupos disponibles")

        except KeyError:
            print("Curso o estudiante inexistente")

    def baja(self, matricula, codigo):

        try:

            estudiante = self.estudiantes[matricula]
            curso = self.cursos[codigo]

            curso.estudiantes.remove(estudiante)
            estudiante.baja_curso(curso)

            print("Baja realizada correctamente")

        except KeyError:
            print("Error en la baja")

    def mostrar_estado(self):

        print("\n========== CURSOS ==========")

        for curso in self.cursos.values():

            cupos = curso.capacidad - len(curso.estudiantes)

            print(f"""
Curso: {curso.nombre}
Código: {curso.codigo}
Profesor: {curso.profesor}
Cupos disponibles: {cupos}
""")

        print("\n========== ESTUDIANTES ==========")

        for estudiante in self.estudiantes.values():

            print(f"\nEstudiante: {estudiante.nombre} {estudiante.apellido}")
            print(f"Carrera: {estudiante.carrera}")

            if len(estudiante.cursos) == 0:

                print("No está inscripto en cursos")

            else:

                print("Cursos inscriptos:")

                for curso in estudiante.cursos:
                    print(f"- {curso.nombre}")


facultad = Facultad()

try:

    # ESTUDIANTES
    estudiante1 = Estudiante("Ana", "Lopez", "100", "Sistemas")
    estudiante2 = Estudiante("Juan", "Perez", "101", "Programación")

    # CURSOS
    curso1 = Curso("Python", "PY01", "Gomez", 2)
    curso2 = Curso("Base de Datos", "BD01", "Martinez", 3)

    # AGREGAR ESTUDIANTES
    facultad.agregar_estudiante(estudiante1)
    facultad.agregar_estudiante(estudiante2)

    # AGREGAR CURSOS
    facultad.agregar_curso(curso1)
    facultad.agregar_curso(curso2)

    # INSCRIPCIONES
    facultad.inscribir("100", "PY01")
    facultad.inscribir("101", "BD01")

    # MOSTRAR ESTADO
    facultad.mostrar_estado()

    # BAJA
    facultad.baja("100", "PY01")

    print("\n========== DESPUÉS DE LA BAJA ==========")

    facultad.mostrar_estado()

except Exception as e:
    print("Error general:", e)

print("\n========== PRUEBA DE EXCEPCIONES ==========")

# VALUE ERROR
try:
    error = Curso("Java", "J01", "Perez", -1)
except ValueError as e:
    print("ValueError:", e)

# TYPE ERROR
try:
    error = Estudiante(123, "Perez", "200", "Sistemas")
except TypeError as e:
    print("TypeError:", e)

# ATTRIBUTE ERROR
try:
    print(estudiante1.promedio)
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
facultad.inscribir("999", "PY01")
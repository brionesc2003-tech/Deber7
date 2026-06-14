#Crear una clase llamada Estudiante con los atributos:
#nombre
#materia
#nota

#Agregar un método llamado mostrar_resultado() que:
#muestre el nombre,
#muestre la materia,
#muestre la nota,
#indique si está aprobado o reprobado.
#Luego, en el programa principal, pide los datos al usuario, crea un objeto Estudiante y llama al
#método mostrar_resultado() .
#Usa como criterio:
#aprobado si la nota es mayor o igual a 7,
#reprobado si es menor.

class estudiante:
    def __init__(self, nombre, materia, nota):
        self.nombre = nombre
        self.materia = materia
        self.nota = nota

    def mostrar_resultado(self):
        if nota >= 7:
            print(f'el alumno {self.nombre}, cursando la materia de {self.materia}, ha aprobado con una nota de: {self.nota}')
        else:
            print(f'el alumno {self.nombre}, cursando la materia de {self.materia}, ha reprobado con una nota de: {self.nota}')

nombre = input('Ingrese su nombre: ')
materia = input('Ingrese la materia: ')
nota =  int(input('Ingrese la nota final: '))

alumno = estudiante(nombre, materia, nota)
alumno.mostrar_resultado()

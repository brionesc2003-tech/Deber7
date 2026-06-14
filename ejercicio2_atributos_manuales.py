#Crear una clase llamada Persona .
#Luego crear un objeto y asignarle manualmente los siguientes atributos:
#nombre
#edad
#ciudad
#Después mostrar esos atributos en pantalla.

class persona:
    def __init__(self, nombre, edad, ciudad):
        self.nombre = nombre
        self.edad = edad
        self.ciudad = ciudad

    def resultado(self):
        print(f'Tu nombre es: {self.nombre}') 
        print(f'Tu edad es: {self.edad}')
        print(f'Vives en la ciudad: {self.ciudad}')

person1 = persona('John', 23, 'Guayaquil')
person1.resultado()
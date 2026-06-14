#Crear una clase llamada Persona que use __init__ para recibir:
#nombre
#edad
#ciudad
#Luego crear dos objetos distintos y mostrar el nombre de cada uno.

class persona():
    def __init__(self, nombre, edad, ciudad):
        self.nombre = nombre
        self.edad = edad
        self.ciudad = ciudad
    def respuesta(self):
        return(f'HOLA {self.nombre}, tu edad actual es de {self.edad} y vives en la ciudad de {self.ciudad}.')


persona1 = persona('Pepe', 22, 'Duran')
persona2 = persona('Juan', 23, 'Babahoyo')
print(persona1.respuesta())
print(persona2.respuesta())
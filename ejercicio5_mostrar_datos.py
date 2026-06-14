#Crear una clase llamada Persona con:
#constructor,
#método mostrar_datos() .
#El método debe mostrar todos los atributos de la persona en una sola salida bien formateada.

class persona:
    def __init__(self, nombre, apellido, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad

    def mostrar_datos(self):
        return f'Su nombre completo es: {self.nombre} {self.apellido} y tu edad es: {self.edad}'
    
persona1 = persona('Eliodoro', 'Briones Correa', 38)
print('DATOS PERSONALES')
print(persona1.mostrar_datos())


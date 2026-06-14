#Crear una clase llamada Persona .
#Por ahora la clase puede tener una estructura mínima.
#Después crea un objeto llamado persona1 a partir de esa clase y muéstralo en pantalla.

class persona:
    def __init__(self, nombre):
        self.nombre = nombre

    def persona1(self):
        return f'holaa, tu nombre es: {self.nombre}'
    
person = persona('John')
print(person.persona1())
#Crear una clase llamada Persona con un método llamado saludar() que muestre un saludo en
#pantalla.
#Luego crear un objeto y llamar al método.

class persona:
    def saludar(self):
        return f'HOLA!! BIENVENIDO A LA PRACTICA'
    
pers = persona()
print(pers.saludar())
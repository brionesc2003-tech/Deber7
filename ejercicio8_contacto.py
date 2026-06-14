#Crear una clase llamada Contacto con los atributos:
#nombre
#telefono
#correo
#Agregar un método llamado mostrar_contacto() que muestre toda la información.
#Luego crear al menos dos contactos.

class contacto:
    def __init__(self, nombre, telefono, correo):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo
    
    def mostrar_contacto(self):
        return f' Nombre --> {self.nombre}\n Telefono --> {self.telefono}\n Correo --> {self.correo}'
    
contacto1 = contacto('Samuel', 92349993, 'admin@gmail.com')
contacto2 = contacto('Marcelo', 92343528, 'usuario@gmail.com')
print('Datos del primer contacto:')
print(contacto1.mostrar_contacto())
print('-------------------------------')
print('Datos del segundo contacto:')
print(contacto2.mostrar_contacto())
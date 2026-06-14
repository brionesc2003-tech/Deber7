#Crear un pequeño sistema de contactos usando una clase Contacto .
#Cada contacto debe tener:
#nombre
#telefono
#correo
#El programa debe:
#1. crear varios objetos de tipo Contacto ,
#2. guardarlos en una lista,
#3. mostrar todos los contactos,
#4. permitir actualizar el correo de uno de los contactos usando un método.

class contacto:
    def __init__(self, nombre, telefono, correo):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo

    def mostrar_contacto(self):
        return f'Nombre: {self.nombre}, Telefono: {self.telefono}, Correo: {self.correo}'
    
    def actualizar_contacto(self, nuevo_correo):
        self.correo = nuevo_correo
        return f'Al contacto: {self.nombre} ha sido actualizado su correo a: {self.correo}'
    
contacto1 = contacto('Maria', 988388333, 'mryd233@examp.com')
contacto2 = contacto('Mario', 984566133, 'mrof266@examp.com')
contacto3 = contacto('Jorge', 974737737, 'jogr322@examp.com')
contacto4 = contacto('Frank', 968939069, 'foie000@examp.com')

lista = [contacto1, contacto2, contacto3, contacto4]
print('Lista de contactos: ')
for contacto in lista:
    print(contacto.mostrar_contacto())
    
mensaje = contacto2.actualizar_contacto('marff662@examp.com')
    
print(mensaje)
print('se a actualizado el contacto: ')
print(contacto2.mostrar_contacto())
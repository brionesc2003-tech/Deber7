#Crear varios objetos de una misma clase, por ejemplo Producto o Contacto , y almacenarlos en unalista.
#Luego recorrer esa lista con for y mostrar la información de cada objeto usando un método.

class producto:
    def __init__(self, marca, modelo, color, año, peso):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.año = año
        self.peso = peso
    
    def nombre_producto(self):
        return f'Marca: {self.marca} - Modelo: {self.modelo} - Color: {self.color} - Año {self.año} - peso: {self.peso}.'
    
producto1 = producto('NISSAN', 'FRONTIER', 'NEGRO', 2022, 1.25)
producto2 = producto('HONDA', 'CB1000', 'GRIS', 2022, 0.125)
producto3 = producto('CHEVROLET', 'SILVERADO', 'ROJO', 2020, 1.25)
producto4 = producto('CHEVROLET', 'CAMARO', 'AMARILLO', 2011, 1.25)

lista = [producto1, producto2, producto3, producto4]

for producto in lista:
    print(producto.nombre_producto())
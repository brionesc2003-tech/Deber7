#Crear una clase llamada Producto con los atributos:
#nombre
#precio
#stock
#Agregar un método mostrar_producto() que muestre los datos del producto.
#Luego crear dos objetos producto y mostrar su información.

class producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
    def mostrar_producto(self):
        print(f'nombre = {self.nombre}')
        print(f'Precio = {self.precio}')
        print(f'Stock: {self.stock}')

persona1 = producto('AZUS VIVOOK', 2.999, 6)
persona2 = producto('TV RIVIERA', 5.299, 11)
print('Datos de la laptop')
persona1.mostrar_producto()
print('Datos del televisor')
persona2.mostrar_producto()
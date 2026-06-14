#Usando la clase Producto , agregar un método llamado actualizar_stock(nuevo_stock) .
#El método debe cambiar el valor del stock.
#Después de actualizar el stock, mostrar nuevamente el producto.

class producto:
    def __init__(self, stock_actual):
        self.stock_actual = stock_actual

    def actualizar_stock(self, nuevo_stock):
        self.actualizar_stock = self.stock_actual + nuevo_stock

        if self.stock_actual >= 0:
            self.stock_actual = nuevo_stock
            print(f'El stock actual es de: {self.stock_actual}')
        else: 
            print('El stock no puede quedar en 0')

clase = producto(2000)
clase.actualizar_stock(-5)

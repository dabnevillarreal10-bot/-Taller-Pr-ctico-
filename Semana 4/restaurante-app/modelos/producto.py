
class Producto:

    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Precio:", self.precio)
        print("Categoría:", self.categoria)


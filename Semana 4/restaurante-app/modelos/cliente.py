
class Cliente:

    def __init__(self, nombre, cedula, telefono):
        self.nombre = nombre
        self.cedula = cedula
        self.telefono = telefono

    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Cédula:", self.cedula)
        print("Teléfono:", self.telefono)


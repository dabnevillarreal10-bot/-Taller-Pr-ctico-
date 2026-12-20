
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Crear el restaurante
mi_restaurante = Restaurante("El crustaceo cascarudo")

# Crear productos
producto1 = Producto("Hamburguesa", 3.50, "Comida")
producto2 = Producto("gaseosa", 1.50, "Bebida")
producto3 = Producto("helado", 2.00, "Postre")

# Crear clientes
cliente1 = Cliente("Dabne Villarreal", "0450075395", "0969660990")
cliente2 = Cliente("Brayan Narvaez", "0402003727", "0987654321")

# Agregar productos al restaurante
mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)
mi_restaurante.agregar_producto(producto3)

# Agregar clientes al restaurante
mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)

# Mostrar resultados
print("================================")
print(" RESTAURANTE:", mi_restaurante.nombre)
print("================================")

print("\nPRODUCTOS REGISTRADOS")
mi_restaurante.mostrar_productos()

print("\nCLIENTES REGISTRADOS")
mi_restaurante.mostrar_clientes()

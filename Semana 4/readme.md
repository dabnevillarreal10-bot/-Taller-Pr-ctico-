# Sistema de Gestión de Restaurante (`restaurante_app`)

**Estudiante:** Dabne Villarreal

## Descripción del sistema

Aplicación modular desarrollada en Python que permite administrar el catálogo de productos de un restaurante (`Crustaceo Cascarudo`), controlar su disponibilidad, registrar clientes y generar pedidos calculando el total a pagar.

## Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── producto.py    # Define la clase Producto, valida su precio y controla disponibilidad.
│   └── cliente.py     # Define la clase Cliente con sus datos y actualización de teléfono.
├── servicios/
│   └── restaurante.py # Implementa RestauranteServicio con la lógica de menú, clientes y pedidos.
└── main.py            # Punto de entrada que ejecuta una demostración del flujo completo.
README.md              # Documentación general del repositorio.
```

## Ejecución

Desde la raíz del repositorio, ejecuta:

```bash
python restaurante_app/main.py
```

## Reflexión sobre modularización y separación de responsabilidades

Dividir el software en módulos según su responsabilidad evita mezclar los datos del dominio (`modelos`), las reglas de negocio (`servicios`) y la ejecución principal (`main.py`). Esta organización facilita leer el código, corregir errores sin afectar otras capas y ampliar funciones —como agregar persistencia en archivos o una interfaz gráfica— reutilizando las mismas clases.

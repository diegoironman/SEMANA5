# Importar las clases
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear el restaurante
restaurante = Restaurante("Restaurante Sabor Amazónico")

# Crear productos
producto1 = Producto("Arroz con pollo", "Plato fuerte", 4.50, 20, True)
producto2 = Producto("Jugo natural", "Bebida", 1.75, 30, True)

# Crear clientes
cliente1 = Cliente("Diego Sánchez", "0912345678", 42, True)
cliente2 = Cliente("María López", "0987654321", 30, True)

# Agregar productos
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

# Agregar clientes
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar la información
print("=" * 45)
print(restaurante.nombre)
print("=" * 45)

restaurante.mostrar_productos()
restaurante.mostrar_clientes()
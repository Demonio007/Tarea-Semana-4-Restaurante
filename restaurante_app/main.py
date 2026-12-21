
# Importamos las clases necesarias
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Creamos el restaurante
mi_restaurante = Restaurante("Delicias del Ecuador")

# Creamos productos
producto1 = Producto("Encebollado", 3.50, "Plato principal")
producto2 = Producto("Arroz con pollo", 4.00, "Plato principal")
producto3 = Producto("Jugo de naranja", 1.50, "Bebida")

# Creamos clientes
cliente1 = Cliente("Carlos Pérez", "1712345678", "0991234567")
cliente2 = Cliente("María López", "1723456789", "0987654321")

# Registramos los productos
mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)
mi_restaurante.agregar_producto(producto3)

# Registramos los clientes
mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)

# Mostramos la información
print("================================")
print(" RESTAURANTE DELICIAS DEL ECUADOR")
print("================================")

mi_restaurante.mostrar_productos()
mi_restaurante.mostrar_clientes()

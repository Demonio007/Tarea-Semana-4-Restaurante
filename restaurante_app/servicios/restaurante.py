
# Importamos las clases de los modelos
from modelos.producto import Producto
from modelos.cliente import Cliente


# Clase que administra el restaurante
class Restaurante:

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    # Registrar productos
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Registrar clientes
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Mostrar productos registrados
    def mostrar_productos(self):
        print("\n--- PRODUCTOS DEL RESTAURANTE ---")
        for producto in self.productos:
            print(producto)

    # Mostrar clientes registrados
    def mostrar_clientes(self):
        print("\n--- CLIENTES REGISTRADOS ---")
        for cliente in self.clientes:
            print(cliente)

# Gestiona las operaciones principales del sistema
class Restaurante:
    def __init__(self):
        self.clientes = []
        self.productos = []

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)
    
    def agregar_producto(self, producto):
        self.productos.append(producto)

    def mostrar_clientes(self):
        print("===LISTA DE CLIENTES REGISTRADOS===")
        for cliente in self.clientes:
            print(cliente)

    def mostrar_productos(self):
        print("===MENÚ DE PRODUCTOS DISPONIBLES===")
        for producto in self.productos:
            print(producto)
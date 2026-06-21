# Importación de clases y ejecución del programa principal

from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante

def main():
    print("===EJECUTANDO SISTEMA RESTAURANTE===\n")

# Crear el objeto restaurante
mi_restaurante = Restaurante()

# Creación deobjetos Clientes
cliente1 = Cliente("Sopa de mariscos", "Sofía Martínez", "1203456784")
cliente2 = Cliente("Ceviche de camarón", "Diego Ramírez", "1256789340")
cliente3 = Cliente("Tacos de pescado", "Valentina Gómez", "1204367895")

# Agregar los clientes al restaurante
mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)
mi_restaurante.agregar_cliente(cliente3)

# Creación de un objeto Producto
producto1 = Producto("115", "Tacos de Cangrejo", 9.99, "Deliciosos tacos de cangrejo con salsa especial")

# Agregar el producto al restaurante
mi_restaurante.agregar_producto(producto1)

# Mostrar los resultados requeridos en la actividad 
mi_restaurante.mostrar_clientes()
print() #
mi_restaurante.mostrar_productos()
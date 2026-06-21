class Producto:
    def __init__(self, id_producto, nombre, precio, descripcion):
        self.id_producto = id_producto
        self.nombre = nombre
        self.precio = precio
        self.descripcion = descripcion

    def __str__(self):
        return f"ID: {self.id_producto}, Nombre: {self.nombre}, Precio: {self.precio}, Descripción: {self.descripcion}"
    
   
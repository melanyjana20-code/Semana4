class Cliente:
    def __init__(self, plato_interes,nombre,cedula):
        self.plato_interes = plato_interes
        self.nombre = nombre
        self.cedula = cedula


    def __str__(self):
        return f"Cliente: {self.nombre}, Cédula: {self.cedula}, Plato de Interés: {self.plato_interes}"
    
    


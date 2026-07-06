# Importa la clase Producto para utilizar la herencia.
from modelos.producto import Producto


# Clase hija que representa un platillo del restaurante.
class Platillo(Producto):

    def __init__(self, nombre, precio, disponible, tipo_platillo):
        # Reutiliza el constructor de la clase padre.
        super().__init__(nombre, precio, disponible)

        # Atributo propio de la clase Platillo.
        self.tipo_platillo = tipo_platillo

    # Sobrescribe el método de la clase padre.
    def mostrar_informacion(self):

        disponibilidad = "Disponible" if self.disponible else "No disponible"

        return (
            "----- PLATILLO -----\n"
            f"Nombre: {self.nombre}\n"
            f"Precio: ${self.obtener_precio():.2f}\n"
            f"Estado: {disponibilidad}\n"
            f"Tipo de platillo: {self.tipo_platillo}"
        )
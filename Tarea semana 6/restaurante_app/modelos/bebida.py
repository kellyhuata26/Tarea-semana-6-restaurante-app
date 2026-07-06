# Importa la clase Producto para aplicar la herencia.
from modelos.producto import Producto


# Clase hija que representa una bebida del restaurante.
class Bebida(Producto):

    def __init__(self, nombre, precio, disponible, volumen_ml):
        # Llama al constructor de la clase padre.
        super().__init__(nombre, precio, disponible)

        # Atributo propio de la clase Bebida.
        self.volumen_ml = volumen_ml

    # Sobrescribe el método de la clase padre.
    def mostrar_informacion(self):

        disponibilidad = "Disponible" if self.disponible else "No disponible"

        return (
            "----- BEBIDA -----\n"
            f"Nombre: {self.nombre}\n"
            f"Precio: ${self.obtener_precio():.2f}\n"
            f"Estado: {disponibilidad}\n"
            f"Volumen: {self.volumen_ml} ml"
        )
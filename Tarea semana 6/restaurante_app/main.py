# Importación de las clases del proyecto.
from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante


# Función principal del programa.
def main():

    # Crear el restaurante.
    restaurante = Restaurante()

    # Crear objetos de tipo Platillo.
    platillo1 = Platillo("Seco de pollo", 5.50, True, "Plato fuerte")
    platillo2 = Platillo("Ceviche de camarón", 4.25, True, "Entrada")

    # Crear objetos de tipo Bebida.
    bebida1 = Bebida("Batido de mora", 2.00, True, 350)
    bebida2 = Bebida("Limonada", 1.75, False, 500)

    # Cambiar el precio de un producto utilizando encapsulación.
    bebida1.cambiar_precio(2.25)

    # Agregar los productos al restaurante.
    restaurante.agregar_producto(platillo1)
    restaurante.agregar_producto(platillo2)
    restaurante.agregar_producto(bebida1)
    restaurante.agregar_producto(bebida2)

    # Mostrar todos los productos registrados.
    restaurante.mostrar_productos()


# Punto de inicio del programa.
if __name__ == "__main__":
    main()
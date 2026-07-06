# Clase que administra los productos del restaurante.

class Restaurante:

    def __init__(self):
        # Lista donde se almacenarán los productos.
        self.productos = []

    # Agrega un producto a la lista.
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Muestra la información de todos los productos.
    def mostrar_productos(self):

        print("\n========== MENÚ DEL RESTAURANTE ==========\n")

        if len(self.productos) == 0:
            print("No existen productos registrados.")
        else:
            for producto in self.productos:
                print(producto.mostrar_informacion())
                print("----------------------------------------")
# Sistema de Gestión de Restaurante con Programación Orientada a Objetos

## Estudiante

**Nombre**: Kelly Daniela Tanguila Huatatoca

---

## Descripción del proyecto

Este proyecto consiste en el desarrollo de un sistema de gestión de productos de un restaurante utilizando Programación Orientada a Objetos (POO) en Python.

El sistema permite registrar productos del restaurante mediante una clase principal llamada **Producto** y dos clases derivadas: **Platillo** y **Bebida**. Además, cuenta con una clase **Restaurante**, encargada de administrar la lista de productos y mostrar su información.

Durante el desarrollo se aplicaron los principios fundamentales de la Programación Orientada a Objetos, como herencia, encapsulación y polimorfismo.

---

## Estructura del proyecto

```
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── platillo.py
│   └── bebida.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
└── main.py
```

---

## Relación de herencia

La clase **Producto** es la clase padre del sistema y contiene los atributos comunes de todos los productos del restaurante, como el nombre, el precio y la disponibilidad.

A partir de esta clase se derivan las clases **Platillo** y **Bebida**, las cuales heredan los atributos y métodos de Producto y añaden características específicas.

La relación de herencia utilizada es la siguiente:

```
Producto
├── Platillo
└── Bebida
```

---

## Encapsulación

El atributo **precio** fue protegido mediante encapsulación utilizando el atributo privado `__precio`.

Para acceder y modificar este valor se implementaron los métodos:

- `obtener_precio()`
- `cambiar_precio()`

Además, el método `cambiar_precio()` valida que el nuevo precio sea mayor que cero antes de realizar la modificación.

---

## Polimorfismo

El método `mostrar_informacion()` fue sobrescrito en las clases **Platillo** y **Bebida**.

Cuando el sistema recorre la lista de productos almacenados en la clase Restaurante, ejecuta el mismo método para todos los objetos, pero cada clase muestra su información de acuerdo con sus características.

De esta manera se demuestra el uso del polimorfismo.

---

## Reflexión

El desarrollo de esta actividad permitió comprender la importancia de organizar un proyecto utilizando Programación Orientada a Objetos. La aplicación de principios como la herencia, la encapsulación y el polimorfismo facilita la reutilización del código, mejora su organización y hace que el programa sea más fácil de mantener y ampliar en el futuro.

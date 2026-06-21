SISTEMA DE GESTIÓN DE RESTAURANTE

DESCRIPCIÓN DEL SISTEMA DESARROLLADO:

Este sistema es una aplicación modular básica diseñada bajo el paradigma de Programación Orientada a Objetos en Python, su objetivo principal es administrar de forma centralizada la operación de un restaurante permitiendo el registro estructurado de clientes (almacenando su nombre,cédula y plato de interés) y la gestión del menú de productos disponibles (con identificador, precio y descripción).

EXPLICACIÓN DE LA ESTRUCTURA DEL PROYECTO:

```text
├── modelos/                      - Paquete de entidades puras de datos.
│   ├── cliente.py                - Define la estructura de datos del Cliente.
│   └── producto.py               - Define los atributos de un Producto dentro del menú
│
├── servicios/                    - Paquete encargado de la lógica operativa.
│   └── restaurante.py            - Coordina las listas de clientes y productos.
│
└── main.py                       - Controlador principal y punto de inicio del software.      

REFLEXIÓN SOBRE LA IMPORTANCIA DE MODULARIZAR EL SOFTWARE:
La modularización y la separación de responsabilidades son prácticas esenciales en la ingeniería de software por los siguientes motivos:

- Mantenibilidad: Si se requiere cambiar un atributo del cliente se modifica únicamente su archivo en modelos reduciendo el riesgo de dañar la lógica operativa del restaurante.

- Escabilidad: Permite expandir el sistema (por ejemplo, añadir un módulo de facturazión o bases de datos) reutilizando las clases existentes sin reescribir código.

- Compresión: Facilita que el código sea limpio, legible y estructurado, siguiendo estándares profesionales del desarrollo.

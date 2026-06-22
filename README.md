Sistema de Gestión de Restaurante — POO en Python
Estudiante: Nataly Alexandra Zaquinaula Girón

Materia: Programación Orientada a Objetos

Descripción del sistema
Este proyecto implementa un sistema básico de gestión para un restaurante usando Programación Orientada a Objetos (POO) en Python. El sistema permite registrar productos del menú, registrar clientes, asignarles pedidos y calcular el total a pagar por cada cliente.

Estructura del proyecto
restaurante_app/
├── modelos/
│   ├── producto.py      → Clase Producto (platos, bebidas, postres)
│   └── cliente.py       → Clase Cliente (persona que realiza un pedido)
├── servicios/
│   └── restaurante.py   → Clase Restaurante (gestiona productos y clientes)
└── main.py              → Punto de arranque del programa
README.md

Responsabilidad de cada archivo
•modelos/producto.py: Define la clase Producto con atributos como nombre, categoría, precio y disponibilidad.
•modelos/cliente.py: Define la clase Cliente con atributos como nombre, teléfono, mesa y lista de pedidos.
•servicios/restaurante.py: Define la clase Restaurante que administra el menú y los clientes registrados.
•main.py: Crea los objetos y ejecuta los métodos para demostrar el funcionamiento del sistema.

Reflexión 
Modularizar el software y separar responsabilidades es fundamental porque permite que cada parte del código tenga una función clara y específica. Esto hace que el proyecto sea más fácil de entender, mantener y corregir. Si un archivo tiene un error, solo se revisa esa parte sin afectar al resto del sistema. Además, las importaciones entre archivos permiten reutilizar clases en distintos módulos sin repetir código, lo cual es una práctica esencial en el desarrollo profesional de software.
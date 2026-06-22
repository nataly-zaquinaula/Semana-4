from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

restaurante = Restaurante("El Sabor Amazónico")
print(f"\nSistema iniciado: {restaurante}\n")

p1 = Producto("Caldo de gallina", "Plato principal", 4.50)
p2 = Producto("Tilapia frita", "Plato principal", 6.00)
p3 = Producto("Jugo de naranja", "Bebida", 1.50)
p4 = Producto("Ensalada mixta", "Entrada", 2.00)
p5 = Producto("Flan de caramelo", "Postre", 1.75)

print("--- Registrando productos ---")
restaurante.agregar_producto(p1)
restaurante.agregar_producto(p2)
restaurante.agregar_producto(p3)
restaurante.agregar_producto(p4)
restaurante.agregar_producto(p5)

restaurante.mostrar_menu()

print("\n--- Registrando clientes ---")
c1 = Cliente("Ana López", "0991234567", mesa=1)
c2 = Cliente("Carlos Mora", "0987654321", mesa=2)

restaurante.agregar_cliente(c1)
restaurante.agregar_cliente(c2)

print("\n--- Tomando pedidos ---")
c1.agregar_pedido(p1)
c1.agregar_pedido(p3)
c1.agregar_pedido(p5)

c2.agregar_pedido(p2)
c2.agregar_pedido(p4)
c2.agregar_pedido(p3)

restaurante.mostrar_clientes()

print("=== Sistema de restaurante ejecutado correctamente ===")
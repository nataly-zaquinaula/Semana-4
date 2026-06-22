from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    """Clase principal que administra los productos y clientes del restaurante."""

    def __init__(self, nombre):
        
        self.nombre = nombre        
        self.productos = []         
        self.clientes = []          

    def agregar_producto(self, producto):
        """Registra un nuevo producto en el menú del restaurante."""
        self.productos.append(producto)
        print(f"Producto '{producto.nombre}' agregado al menú.")

    def agregar_cliente(self, cliente):
        """Registra un nuevo cliente en el sistema."""
        self.clientes.append(cliente)
        print(f"Cliente '{cliente.nombre}' registrado en la mesa {cliente.mesa}.")

    def mostrar_menu(self):
        """Muestra todos los productos disponibles en el menú."""
        print(f"\n=== MENÚ DE {self.nombre.upper()} ===")
        if self.productos:
            for producto in self.productos:
                producto.mostrar_info()
        else:
            print("  (El menú está vacío)")

    def mostrar_clientes(self):
        """Muestra todos los clientes y sus pedidos."""
        print(f"\n=== CLIENTES REGISTRADOS EN {self.nombre.upper()} ===")
        if self.clientes:
            for cliente in self.clientes:
                cliente.mostrar_pedido()
                print()
        else:
            print("  (No hay clientes registrados)")

    def __str__(self):
        """Representación en texto del restaurante."""
        return f"Restaurante: {self.nombre} | Productos: {len(self.productos)} | Clientes: {len(self.clientes)}"
class Cliente:
    """Representa a una persona que realiza o consume un pedido en el restaurante."""

    def __init__(self, nombre, telefono, mesa):
        # Atributos del cliente
        self.nombre = nombre        # Nombre del cliente
        self.telefono = telefono    # Número de contacto
        self.mesa = mesa            # Número de mesa asignada
        self.pedidos = []           # Lista de productos que ha pedido

    def agregar_pedido(self, producto):
        """Agrega un producto al pedido del cliente."""
        self.pedidos.append(producto)
        print(f"  '{producto.nombre}' agregado al pedido de {self.nombre}.")

    def calcular_total(self):
        """Calcula el total a pagar por el cliente."""
        total = sum(p.precio for p in self.pedidos)
        return total

    def mostrar_pedido(self):
        """Muestra todos los productos pedidos por el cliente."""
        print(f"  Pedido de {self.nombre} (Mesa {self.mesa}):")
        if self.pedidos:
            for producto in self.pedidos:
                print(f"    - {producto}")
            print(f"  Total a pagar: ${self.calcular_total():.2f}")
        else:
            print("    (Sin pedidos aún)")

    def __str__(self):
        """Representación en texto del cliente."""
        return f"{self.nombre} - Mesa {self.mesa}"
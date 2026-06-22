class Producto:
    """Representa un plato, bebida o producto disponible en el restaurante."""

    def __init__(self, nombre, categoria, precio, disponible=True):
        # Atributos del producto
        self.nombre = nombre          # Nombre del plato o bebida
        self.categoria = categoria    # Ej: "Plato principal", "Bebida", "Postre"
        self.precio = precio          # Precio en dólares
        self.disponible = disponible  # Si está disponible para pedir

    def mostrar_info(self):
        """Muestra la información del producto en consola."""
        estado = "Disponible" if self.disponible else "No disponible"
        print(f"  Producto: {self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio:.2f} | {estado}")

    def cambiar_disponibilidad(self, estado):
        """Cambia si el producto está disponible o no."""
        self.disponible = estado

    def __str__(self):
        """Representación en texto del producto."""
        return f"{self.nombre} (${self.precio:.2f})"
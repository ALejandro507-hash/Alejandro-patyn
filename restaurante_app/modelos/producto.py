class Producto:
    """Clase que representa un producto (plato o bebida) del restaurante."""

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float):
        # Inicializa los atributos principales del producto
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def aplicar_descuento(self, porcentaje: float):
        """Reduce el precio del producto según un porcentaje dado."""
        if 0 < porcentaje <= 100:
            self.precio -= self.precio * (porcentaje / 100)

    def __str__(self) -> str:
        # Retorna una representación legible del producto al imprimirlo
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f}"
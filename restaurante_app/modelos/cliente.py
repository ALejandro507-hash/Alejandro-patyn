class Cliente:
    """Clase que representa a un cliente registrado en el restaurante."""

    def __init__(self, cedula: str, nombre: str, mesa: int):
        # Inicializa los datos básicos del cliente y su mesa asignada
        self.cedula = cedula
        self.nombre = nombre
        self.mesa = mesa

    def cambiar_mesa(self, nueva_mesa: int):
        """Actualiza el número de mesa asignado al cliente."""
        self.mesa = nueva_mesa

    def __str__(self) -> str:
        # Retorna los datos del cliente formateados en texto
        return f"Cliente: {self.nombre} | Cédula: {self.cedula} | Mesa asignada: {self.mesa}"
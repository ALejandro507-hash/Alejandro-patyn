class Restaurante:
    """Clase de servicio que administra el menú de productos y los clientes."""

    def __init__(self, nombre_local: str):
        # Inicializa el nombre del restaurante y las listas de gestión
        self.nombre_local = nombre_local
        self.menu = []
        self.clientes = []

    def agregar_producto(self, producto):
        """Agrega un objeto Producto al menú del restaurante."""
        self.menu.append(producto)

    def registrar_cliente(self, cliente):
        """Agrega un objeto Cliente a la lista de atención."""
        self.clientes.append(cliente)

    def mostrar_menu(self):
        """Imprime en consola todos los productos disponibles."""
        print(f"\n--- MENÚ DE {self.nombre_local.upper()} ---")
        if not self.menu:
            print("No hay productos registrados.")
        else:
            for prod in self.menu:
                # Se invoca automáticamente el método __str__() de Producto
                print(f"  • {prod}")

    def mostrar_clientes(self):
        """Imprime en consola todos los clientes registrados."""
        print(f"\n--- CLIENTES EN {self.nombre_local.upper()} ---")
        if not self.clientes:
            print("No hay clientes registrados.")
        else:
            for cli in self.clientes:
                # Se invoca automáticamente el método __str__() de Cliente
                print(f"  • {cli}")
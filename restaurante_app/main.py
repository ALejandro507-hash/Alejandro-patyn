# Importación de clases desde sus respectivos módulos
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # 1. Crear la instancia principal del servicio Restaurante
    mi_restaurante = Restaurante("Sabores del Sur")

    # 2. Instanciar objetos de tipo Producto
    plato_1 = Producto("P01", "Seco de Pollo", "Plato Fuerte", 4.50)
    plato_2 = Producto("P02", "Ceviche de Camarón", "Entrada", 6.00)
    bebida_1 = Producto("B01", "Jugo de Mora Natural", "Bebida", 1.50)

    # Aplicar un método de negocio a un producto
    plato_2.aplicar_descuento(10)  # Aplica 10% de descuento

    # 3. Agregar los productos al servicio del restaurante
    mi_restaurante.agregar_producto(plato_1)
    mi_restaurante.agregar_producto(plato_2)
    mi_restaurante.agregar_producto(bebida_1)

    # 4. Instanciar objetos de tipo Cliente
    cliente_1 = Cliente("1723456312", "Alejandro Carrasco", 4)
    cliente_2 = Cliente("0987654321", "Cristina Lopez", 7)

    # Cambiar de mesa a un cliente para probar su método
    cliente_1.cambiar_mesa(2)

    # 5. Registrar los clientes en el restaurante
    mi_restaurante.registrar_cliente(cliente_1)
    mi_restaurante.registrar_cliente(cliente_2)

    # 6. Mostrar la información organizada en consola
    mi_restaurante.mostrar_menu()
    mi_restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()
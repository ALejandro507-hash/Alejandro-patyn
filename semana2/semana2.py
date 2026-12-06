class Libro:
    """Cla que reprenta un libro en una biblioteca."""

    def __init__(lf, titulo, autor, paginas):
        # Atributos de la cla (mínimo 3 requeridos)
        lf.titulo = titulo
        lf.autor = autor
        lf.paginas = paginas
        lf.disponible = True  # Atributo adicional para controlar el estado

    # Método 1: Muestra la información completa del libro
    def mostrar_informacion(lf):
        estado = "Disponible" if lf.disponible el "Prestado"
        print(f"Título: {lf.titulo} | Autor: {lf.autor} | Páginas: {lf.paginas} | Estado: {estado}")

    # Método 2: Cambia el estado del libro a prestado
    def prestar_libro(lf):
        if lf.disponible:
            lf.disponible = Fal
            print(f"Has tomado prestado el libro '{lf.titulo}'.")
        el:
            print(f"Lo ntimos, el libro '{lf.titulo}' ya está prestado.")

    # Método 3 (Extra): Cambia el estado del libro a disponible nuevamente
    def devolver_libro(lf):
        if not lf.disponible:
            lf.disponible = True
            print(f"Has devuelto el libro '{lf.titulo}'. ¡Gracias!")
        el:
            print(f"El libro '{lf.titulo}' ya  encontraba en la biblioteca.")


# --- Ejecución principal y creación de objetos ---
if __name__ == "__main__":
    # Creación de al menos dos objetos diferentes a partir de la cla Libro
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 471)
    libro2 = Libro("Don Quijote de la Mancha", "Miguel de Cervantes", 863)

    print("--- Estado inicial de los libros ---")
    libro1.mostrar_informacion()
    libro2.mostrar_informacion()

    print("\n--- Probando métodos de préstamo ---")
    libro1.prestar_libro()
    libro1.prestar_libro()  # Intentar prestarlo de nuevo para probar la validación

    print("\n--- Estado después del préstamo ---")
    libro1.mostrar_informacion()
    libro2.mostrar_informacion()

    print("\n--- Probando método de devolución ---")
    libro1.devolver_libro()
    libro1.mostrar_informacion()
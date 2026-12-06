class Libro:
    """Clase que representa un libro en una biblioteca."""

    def __init__(self, titulo, autor, paginas):
        # Atributos de la clase (mínimo 3 requeridos)
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.disponible = True  # Atributo adicional para controlar el estado

    # Método 1: Muestra la información completa del libro
    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "Prestado"
        print(f"Título: {self.titulo} | Autor: {self.autor} | Páginas: {self.paginas} | Estado: {estado}")

    # Método 2: Cambia el estado del libro a prestado
    def prestar_libro(self):
        if self.disponible:
            self.disponible = False
            print(f"Has tomado prestado el libro '{self.titulo}'.")
        else:
            print(f"Lo sentimos, el libro '{self.titulo}' ya está prestado.")

    # Método 3 (Extra): Cambia el estado del libro a disponible nuevamente
    def devolver_libro(self):
        if not self.disponible:
            self.disponible = True
            print(f"Has devuelto el libro '{self.titulo}'. ¡Gracias!")
        else:
            print(f"El libro '{self.titulo}' ya se encontraba en la biblioteca.")


# --- Ejecución principal y creación de objetos ---
if __name__ == "__main__":
    # Creación de al menos dos objetos diferentes a partir de la clase Libro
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
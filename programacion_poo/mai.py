# Archivo: programacion_poo/main.py
# Enfoque: Instanciación de objetos y llamada a sus métodos

from mascota import Mascota

def main():
    print("=== SISTEMA DE GESTIÓN DE MASCOTAS (POO) ===")

    # Creación de al menos dos objetos (instancias) de la clase Mascota
    mascota_1 = Mascota("Max", "Perro", 4)
    mascota_2 = Mascota("Luna", "Gato", 2)

    # Ejecución de los métodos definidos para cada objeto
    mascota_1.mostrar_informacion()
    mascota_1.hacer_sonido()

    mascota_2.mostrar_informacion()
    mascota_2.hacer_sonido()

# Punto de entrada del programa
if __name__ == "__main__":
    main()
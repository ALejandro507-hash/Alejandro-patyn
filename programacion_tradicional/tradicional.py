# Archivo: programacion_tradicional/tradicional.py
# Enfoque: Programación Tradicional (uso exclusivo de funciones y variables)

def registrar_mascota():
    """Solicita por teclado los datos básicos de una mascota y los retorna."""
    print("\n--- Registro de Mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato, Ave): ")
    edad = int(input("Ingrese la edad en años: "))
    
    # Se retornan los valores en una tupla sin utilizar clases ni objetos
    return nombre, especie, edad

def mostrar_informacion(nombre, especie, edad):
    """Muestra en pantalla de forma organizada los datos de la mascota."""
    print("\n--- Información Registrada ---")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} año(s)")
    print("-" * 30)

def main():
    """Función principal que coordina el flujo del programa."""
    print("=== SISTEMA DE GESTIÓN DE MASCOTAS (TRADICIONAL) ===")
    
    # Llamada a la función para capturar datos
    nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
    
    # Llamada a la función para imprimir resultados
    mostrar_informacion(nombre_mascota, especie_mascota, edad_mascota)

# Punto de entrada del programa
if __name__ == "__main__":
    main()
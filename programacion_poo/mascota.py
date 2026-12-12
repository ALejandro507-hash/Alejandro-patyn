# Archivo: programacion_poo/mascota.py
# Enfoque: Programación Orientada a Objetos (Abstracción mediante clase)

class Mascota:
    """Clase que representa una mascota con sus atributos y comportamientos."""

    def __init__(self, nombre, especie, edad):
        """Constructor que inicializa los atributos del objeto."""
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Método para imprimir los datos organizados de la mascota."""
        print("\n--- Información de la Mascota ---")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} año(s)")

    def hacer_sonido(self):
        """Método que simula el sonido característico según la especie."""
        especie_lower = self.especie.lower()
        
        if especie_lower == "perro":
            sonido = "¡Guau, guau!"
        elif especie_lower == "gato":
            sonido = "¡Miau!"
        elif especie_lower == "ave" or especie_lower == "pájaro":
            sonido = "¡Pío, pío!"
        else:
            sonido = "(Emite un sonido característico)"
            
        print(f"Sonido  : {self.nombre} dice {sonido}")
        print("-" * 33)
# Crear una matriz 5x5 llena de ceros
matriz_ceros = [[0 for _ in range(5)] for _ in range(5)]

# Crear una matriz 5x5 con números secuenciales del 1 al 25
matriz = [
    [1,  2,  3,  4,  5],
    [6,  7,  8,  9,  10],
    [11, 12, 13, 14, 15],
    [16, 17, 18, 19, 20],
    [21, 22, 23, 24, 25]
]

# Imprimir la matriz de forma legible
print("--- Matriz 5x5 ---")
for fila in matriz:
    print(fila)

# Acceder a un elemento específico: matriz[fila][columna]
# Ejemplo: Fila 0, Columna 4 (recordando que el índice empieza en 0)
elemento = matriz[0][4]  # Retorna 14
print(f"\nElemento en fila 0, columna 4: {elemento}")

print()
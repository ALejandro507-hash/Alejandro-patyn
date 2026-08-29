
# Crear una matriz 5x5 con números secuenciales del 1 al 25
matriz = [
    [1,  2,  3,  4,  5],
    [6,  7,  8,  9,  10],
    [11, 12, 13, 14, 15],
    [16, 17, 18, 19, 20],
    [21, 22, 23, 24, 25]
]
#matriz
# voy a pasar a lista 
lista = []
for fila in matriz:
    for columna in fila:
        lista.append(columna)
print( matriz)
print(lista)
# menor a mayor
for pf in range(len(lista)):
    for pc in range(pf + 1, len (lista)):
        if lista[pf] > lista[pc]:
            aux = lista[pf]
            lista[pf] = lista [pc]
            lista[pc] = aux
print(matriz)
print(lista)

altura = int(input("Altura de la mitad: "))

for fila in range(1, altura + 1):
    print(" " * (altura - fila) + "*" * (2 * fila - 1))

# La fila del medio ya está puesta: se empieza una por debajo
for fila in range(altura - 1, 0, -1):
    print(" " * (altura - fila) + "*" * (2 * fila - 1))

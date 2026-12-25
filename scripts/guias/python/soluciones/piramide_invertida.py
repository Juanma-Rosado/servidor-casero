altura = int(input("Altura: "))

for fila in range(altura, 0, -1):
    print(" " * (altura - fila) + "*" * (2 * fila - 1))

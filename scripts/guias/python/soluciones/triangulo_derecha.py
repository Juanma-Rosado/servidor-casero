altura = int(input("Altura: "))

for fila in range(1, altura + 1):
    print(" " * (altura - fila) + "*" * fila)

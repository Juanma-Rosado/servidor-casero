altura = int(input("Altura: "))

for fila in range(1, altura + 1):
    espacios = altura - fila
    asteriscos = 2 * fila - 1
    print(" " * espacios + "*" * asteriscos)

altura = int(input("Altura: "))

for fila in range(1, altura + 1):
    print(" " * (altura - fila) + "*" * (2 * fila - 1))

# El tronco: dos filas de un asterisco, debajo de la punta
for fila in range(2):
    print(" " * (altura - 1) + "*")

altura = int(input("Altura: "))

for fila in range(1, altura + 1):
    for i in range(altura - fila):
        print(" ", end="")
    for i in range(2 * fila - 1):
        print("*", end="")
    # Al acabar la fila se salta a la siguiente línea
    print()

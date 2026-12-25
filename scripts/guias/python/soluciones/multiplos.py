numero = int(input("Múltiplos de: "))
limite = int(input("Hasta: "))

for i in range(numero, limite + 1, numero):
    # La coma va delante de todos menos del primero
    if i > numero:
        print(", ", end="")
    print(i, end="")

print()

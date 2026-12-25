lado = int(input("Lado: "))

for fila in range(1, lado + 1):
    if fila == 1 or fila == lado:
        print("*" * lado)
    else:
        print("*" + " " * (lado - 2) + "*")

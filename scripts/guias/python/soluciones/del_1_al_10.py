numero = int(input("Número del 1 al 10: "))

while numero < 1 or numero > 10:
    print("Ese no vale")
    numero = int(input("Número del 1 al 10: "))

print(f"Has elegido el {numero}")

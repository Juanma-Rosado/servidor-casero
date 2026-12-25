import random

secreto = random.randint(1, 100)
numero = 0
intentos = 0

while numero != secreto:
    numero = int(input("Número: "))
    intentos += 1
    if numero < secreto:
        print("Es más grande")
    elif numero > secreto:
        print("Es más pequeño")

print(f"Has acertado en {intentos} intentos")

numero = int(input("Número: "))
al_reves = 0

while numero > 0:
    cifra = numero % 10
    al_reves = al_reves * 10 + cifra
    numero = numero // 10

print(f"Al revés es {al_reves}")

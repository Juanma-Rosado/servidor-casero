frase = input("Frase: ")
veces = {}

for palabra in frase.lower().split():
    if palabra in veces:
        veces[palabra] += 1
    else:
        veces[palabra] = 1

for palabra, cantidad in veces.items():
    print(f"{palabra}: {cantidad}")

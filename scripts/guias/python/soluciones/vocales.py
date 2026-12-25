texto = input("Texto: ")
vocales = 0

for letra in texto.lower():
    if letra in "aeiouáéíóúü":
        vocales += 1

print(f"Tiene {vocales} vocales")

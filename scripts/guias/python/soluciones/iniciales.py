nombre = input("Nombre completo: ")
iniciales = ""

for palabra in nombre.split():
    iniciales += palabra[0].upper() + "."

print(iniciales)

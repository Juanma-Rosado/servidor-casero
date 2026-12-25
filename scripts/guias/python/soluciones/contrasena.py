def fallos(contrasena):
    lista = []
    if len(contrasena) < 8:
        lista.append("tiene menos de 8 letras")
    if contrasena.lower() == contrasena:
        lista.append("no tiene mayúsculas")

    tiene_numero = False
    for letra in contrasena:
        if letra.isdigit():
            tiene_numero = True
    if not tiene_numero:
        lista.append("no tiene números")
    return lista


contrasena = input("Contraseña: ")
while fallos(contrasena) != []:
    print("No vale: " + ", ".join(fallos(contrasena)))
    contrasena = input("Contraseña: ")

print("Contraseña cambiada")

PIN = "4826"
MAX_INTENTOS = 3

intentos = 0
acertado = False

while intentos < MAX_INTENTOS and not acertado:
    intentos += 1
    if input("PIN: ") == PIN:
        acertado = True
    else:
        print(f"No es ese. Intentos que quedan: {MAX_INTENTOS - intentos}")

if acertado:
    print("Móvil desbloqueado")
else:
    print("Móvil bloqueado")

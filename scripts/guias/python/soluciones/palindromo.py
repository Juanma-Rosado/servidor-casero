def quitar_tildes(texto):
    con_tilde = "áéíóúü"
    sin_tilde = "aeiouu"
    for i in range(len(con_tilde)):
        texto = texto.replace(con_tilde[i], sin_tilde[i])
    return texto


def es_palindromo(texto):
    limpio = ""
    for letra in quitar_tildes(texto.lower()):
        # Fuera los espacios y los signos
        if letra.isalpha():
            limpio += letra
    return limpio == limpio[::-1]


texto = input("Frase: ")

if es_palindromo(texto):
    print("Se lee igual del derecho que del revés")
else:
    print("No es un palíndromo")

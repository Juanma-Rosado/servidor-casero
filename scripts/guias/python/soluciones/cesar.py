ABECEDARIO = "abcdefghijklmnñopqrstuvwxyz"


def cifrar(texto, salto):
    resultado = ""
    for letra in texto.lower():
        if letra in ABECEDARIO:
            posicion = (ABECEDARIO.index(letra) + salto) % len(ABECEDARIO)
            resultado += ABECEDARIO[posicion]
        else:
            # Los espacios y los signos se quedan igual
            resultado += letra
    return resultado


secreto = cifrar("Mañana hay examen", 3)
print(secreto)
print(cifrar(secreto, -3))

def sin_repetidos(lista):
    nueva = []
    for elemento in lista:
        if elemento not in nueva:
            nueva.append(elemento)
    return nueva


print(sin_repetidos([3, 5, 3, 8, 5, 5, 1]))

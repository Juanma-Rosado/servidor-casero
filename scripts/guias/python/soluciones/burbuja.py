def ordenar(lista):
    ultima = len(lista) - 1
    for pasada in range(ultima):
        for i in range(ultima - pasada):
            if lista[i] > lista[i + 1]:
                # Se cambian de sitio
                lista[i], lista[i + 1] = lista[i + 1], lista[i]


numeros = [5, 2, 8, 1]
ordenar(numeros)
print(numeros)

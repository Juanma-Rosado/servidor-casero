def media(notas):
    return sum(notas) / len(notas)


def boletin(clase):
    for nombre, notas in clase.items():
        if media(notas) >= 5:
            resultado = "aprueba"
        else:
            resultado = "suspende"
        print(f"{nombre:6} {media(notas):5.2f} {resultado}")


def suspendidos(clase):
    nombres = []
    for nombre, notas in clase.items():
        if media(notas) < 5:
            nombres.append(nombre)
    return nombres


clase = {
    "Ana": [7, 8.5, 6],
    "Hugo": [3, 5.5, 4],
    "Lola": [9, 10, 8.5],
}

boletin(clase)
print("Tienen que recuperar:", ", ".join(suspendidos(clase)))

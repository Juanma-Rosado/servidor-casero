def poner_nota(notas, nombre, nota):
    if nota < 0 or nota > 10:
        raise ValueError("La nota tiene que estar entre 0 y 10")
    notas[nombre] = nota


notas = {}

try:
    poner_nota(notas, "Ana", 7)
    poner_nota(notas, "Hugo", 15)
except ValueError as error:
    print(error)

print(notas)

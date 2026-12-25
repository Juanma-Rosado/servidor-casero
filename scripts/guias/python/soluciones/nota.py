nota = float(input("Nota: "))

if nota < 0 or nota > 10:
    print("Esa nota no existe")
elif nota < 5:
    print("Suspenso")
elif nota < 6:
    print("Suficiente")
elif nota < 7:
    print("Bien")
elif nota < 9:
    print("Notable")
else:
    print("Sobresaliente")

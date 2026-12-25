cuantas = int(input("¿Cuántas notas? "))
suma = 0

for i in range(1, cuantas + 1):
    nota = float(input(f"Nota {i}: "))
    suma += nota

if cuantas > 0:
    print(f"La media es {suma / cuantas:.2f}")
else:
    print("Sin notas no hay media")

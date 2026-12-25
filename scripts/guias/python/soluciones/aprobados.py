notas = [4.5, 7, 9.2, 3, 5]
aprobados = []
suspensos = []

for nota in notas:
    if nota >= 5:
        aprobados.append(nota)
    else:
        suspensos.append(nota)

print(f"{len(aprobados)} aprobados: {aprobados}")
print(f"{len(suspensos)} suspensos: {suspensos}")

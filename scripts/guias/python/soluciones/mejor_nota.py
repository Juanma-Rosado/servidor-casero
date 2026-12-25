notas = {"Ana": 7.5, "Hugo": 4, "Lola": 9.1, "Iván": 9.1}

mejor = max(notas.values())
print(f"La nota más alta es un {mejor}")

for nombre, nota in notas.items():
    if nota == mejor:
        print(f"- {nombre}")

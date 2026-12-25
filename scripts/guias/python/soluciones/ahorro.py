precio = float(input("¿Cuánto cuesta? "))
ahorro_mensual = float(input("¿Cuánto ahorras al mes? "))

ahorrado = 0
meses = 0

while ahorrado < precio:
    ahorrado += ahorro_mensual
    meses += 1

print(f"Lo tienes en {meses} meses y te sobran {ahorrado - precio:.2f} €")

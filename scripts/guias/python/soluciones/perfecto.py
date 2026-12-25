numero = int(input("Número: "))
suma = 0

# Ningún divisor pasa de la mitad, sin contar el propio número
for i in range(1, numero // 2 + 1):
    if numero % i == 0:
        suma += i

if numero > 0 and suma == numero:
    print(f"{numero} es perfecto")
else:
    print(f"{numero} no es perfecto: sus divisores suman {suma}")

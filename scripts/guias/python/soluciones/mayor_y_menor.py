def mayor_y_menor(numeros):
    mayor = numeros[0]
    menor = numeros[0]
    for numero in numeros:
        if numero > mayor:
            mayor = numero
        if numero < menor:
            menor = numero
    return mayor, menor


mayor, menor = mayor_y_menor([7, 12, 3, 9])
print(f"Mayor: {mayor}. Menor: {menor}")

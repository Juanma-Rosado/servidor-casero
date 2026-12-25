try:
    numero1 = int(input("Dividendo: "))
    numero2 = int(input("Divisor: "))
    resultado = numero1 / numero2
except ValueError:
    print("Eso no es un número entero")
except ZeroDivisionError:
    print("No se puede dividir entre 0")
else:
    print(f"El resultado es {resultado}")
finally:
    print("Fin del programa")

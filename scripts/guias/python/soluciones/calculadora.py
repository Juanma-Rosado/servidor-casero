numero1 = float(input("Primer número: "))
operacion = input("Operación (+, -, *, /): ")
numero2 = float(input("Segundo número: "))

match operacion:
    case "+":
        print(numero1 + numero2)
    case "-":
        print(numero1 - numero2)
    case "*":
        print(numero1 * numero2)
    case "/":
        if numero2 == 0:
            print("No se puede dividir entre 0")
        else:
            print(numero1 / numero2)
    case _:
        print("Esa operación no la conozco")

numero = int(input("Factorial de: "))
factorial = 1

for i in range(2, numero + 1):
    factorial *= i

print(f"{numero}! = {factorial}")

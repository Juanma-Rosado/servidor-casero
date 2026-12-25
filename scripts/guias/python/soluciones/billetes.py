cantidad = int(input("Cantidad en euros: "))

billetes_50 = cantidad // 50
resto = cantidad % 50

billetes_20 = resto // 20
resto = resto % 20

billetes_10 = resto // 10
resto = resto % 10

print("Billetes de 50:", billetes_50)
print("Billetes de 20:", billetes_20)
print("Billetes de 10:", billetes_10)
print("Monedas de 1:", resto)

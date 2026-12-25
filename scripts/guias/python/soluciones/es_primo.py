def es_primo(numero):
    if numero < 2:
        return False
    for i in range(2, numero):
        if numero % i == 0:
            return False
    return True


for numero in range(1, 51):
    if es_primo(numero):
        print(numero, end=" ")

print()

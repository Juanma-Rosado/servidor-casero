def precio_final(precio, descuento=0):
    return precio - precio * descuento / 100


print(precio_final(60))
print(precio_final(60, 25))

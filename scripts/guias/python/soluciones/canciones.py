class Cancion:
    def __init__(self, titulo, segundos):
        self.titulo = titulo
        self.segundos = segundos

    def duracion(self):
        return f"{self.segundos // 60}:{self.segundos % 60:02}"


lista = [Cancion("Uno", 185), Cancion("Dos", 242), Cancion("Tres", 63)]

total = 0
for cancion in lista:
    print(f"{cancion.titulo} ({cancion.duracion()})")
    total += cancion.segundos

print(f"En total, {total // 60} min y {total % 60} s")

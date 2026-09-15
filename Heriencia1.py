class usuario:
    def __init__(self, nombre, correo):
        self.nombre= nombre
        self.correo= correo

usuario1= usuario("Ana", "ana@example.com")
usuario2= usuario("Carlos", "carlos@example.com")

usuario1.nombre= "Ana"
usuario2.nombre= "Carlos"

print(usuario1)
print(usuario2)


class producto:
    def __init__(self, nombre, precio):
        self.nombre= nombre
        self.precio= precio

producto1= producto("Arroz", 2500)
producto2= producto("Frijoles", 3000)

print(producto1.nombre)
print(producto1.precio)
print(producto2.nombre)
print(producto2.precio)
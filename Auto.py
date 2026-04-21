class Auto:
    def __init__(self, marca, modelo, ruedas):
        self.marca = marca
        self.modelo = modelo
        self.ruedas = ruedas


# probar lo que hicimos
mi_auto = Auto("Toyota", "Rojo", 4)
print(f"Marca: {mi_auto.marca}")
print(f"Modelo: {mi_auto.modelo}")
print(f"Ruedas: {mi_auto.ruedas}")

Mi_auto2 = Auto("Honda", "Azul", 4)
print(f"Marca: {Mi_auto2.marca}")
print(f"Modelo: {Mi_auto2.modelo}")
print(f"Ruedas: {Mi_auto2.ruedas}")

mi_auto3 = Auto ("Nikki","Morado",4)
print(f"Marca:{mi_auto3.marca}")
print(f"modelo:{mi_auto3.modelo}")
print(f"Ruedas:{mi_auto3.ruedas}")

mi_auto4 = Auto ("Ford","Negro",4)
print(f"Marca:{mi_auto4.marca}")    
print(f"Modelo:{mi_auto4.modelo}")
print(f"Ruedas:{mi_auto4.ruedas}")


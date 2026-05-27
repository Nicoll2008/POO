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

class Moto:
    def __init__(self, marca, modelo, ruedas):
        self.marca = marca
        self.modelo = modelo
        self.ruedas = ruedas

mi_moto1 = Moto ("XTZ","Verde",2)
print(f"Marca:{mi_moto1.marca}")    
print(f"Modelo:{mi_moto1.modelo}")
print(f"Ruedas:{mi_moto1.ruedas}")

mi_moto2 = Moto ("TYT","Azul",2)
print(f"Marca:{mi_moto2.marca}")    
print(f"Modelo:{mi_moto2.modelo}")
print(f"Ruedas:{mi_moto2.ruedas}")

mi_moto3 = Moto ("NIKKI","Rosa",2)
print(f"Marca:{mi_moto3.marca}")    
print(f"Modelo:{mi_moto3.modelo}")
print(f"Ruedas:{mi_moto3.ruedas}")

mi_moto4 = Moto ("Vale","Naranja",2)
print(f"Marca:{mi_moto4.marca}")    
print(f"Modelo:{mi_moto4.modelo}")
print(f"Ruedas:{mi_moto4.ruedas}")

class galletas:
    def __init__(self, Sabor, Tamaño, Cantidad):
        self.Sabor = Sabor
        self.Tamaño = Tamaño
        self.Cantidad = Cantidad

    mi_galleta1= galletas ("Chocolate","Grande",10)
    print(f"sabor: {mi_galleta1.Sabor}")
    print(f"Tamaño: {mi_galleta1.Tamaño}")
    print(f"Cantidad: {mi_galleta1.Cantidad}")

    mi_galleta2= galletas ("Fresa","Grande",10)
    print(f"sabor: {mi_galleta2.Sabor}")
    print(f"Tamaño: {mi_galleta2.Tamaño}")
    print(f"Cantidad: {mi_galleta2.Cantidad}")

    mi_galleta3= galletas ("Nutella","Mediana",10)
    print(f"sabor: {mi_galleta3.Sabor}")
    print(f"Tamaño: {mi_galleta3.Tamaño}")
    print(f"Cantidad: {mi_galleta3.Cantidad}")

    mi_galleta4= galletas ("Limón","Grande",10)
    print(f"sabor: {mi_galleta4.Sabor}")
    print(f"Tamaño: {mi_galleta4.Tamaño}")
    print(f"Cantidad: {mi_galleta4.Cantidad}")
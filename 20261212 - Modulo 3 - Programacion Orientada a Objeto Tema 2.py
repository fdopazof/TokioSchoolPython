# __init__ sin parámetros: todos los objetos parten igual (constantes por defecto)
class Coche():
    def __init__(self, marca="Desconocido", modelo="Generico",km=0):
        self.marca = marca
        self.modelo = modelo
        self.km = km
        print("Coche creado")

    def conducir(self, distancia):
        self.km += distancia
        return self.km

    def descripcion(self):
        return f"{self.marca} {self.modelo} ({self.km} km)"

c1 = Coche()
c2 = Coche()

print(c1.descripcion())
print(c2.descripcion())

mi_coche = Coche(marca="Toyota", modelo="Corolla", km=12000)
print(mi_coche.descripcion())
print("Km tras conducir 150:", mi_coche.conducir(150))
print(mi_coche.descripcion())
print(mi_coche.marca)
otro_coche = Coche(marca="Ferrari", modelo="F4", km=5000)
print(otro_coche.descripcion())
class Coche():
    def __init__(self):
        self.marca = "desconocida"
        self.modelo = "Generico"
        self.km = 0
        print("Coche creado")
        
    def conducir(self, distancia):
        self.km += distancia
        return self.km
    
    def descripcion(self):
        return f"{self.marca} {self.modelo} ({self.marca} km)"
    
print("\nObjeto c1")
c1 = Coche()
print(c1.marca)
print(c1.modelo)
print(c1.km)
print("\nObjeto c2")
c2 = Coche()
print(c2.marca)
print(c2.modelo)
print(c2.km)
c2.km = 50
print(c2.km)

        
        
    
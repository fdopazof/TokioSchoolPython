class Alumno:
    centro = "Titan Academy" #atributo de clase compartido
    
    def __init__(self, nombre: str,nota: float = 0.0) ->none:
        self.nombre = nombre
        self.nota=nota = nota
        
a1 = Alumno(nombre="Ana", nota=7.5)
a2 = Alumno(nombre="Luis", nota=9.0)

print(a1.centro,a2.centro)

Alumno.centro = "Titan 9001 School"
print(a1.centro,a2.centro)

# ---------------------------------------------------- mostrar informacion en modo diccionario
print("# ---------------------------------------------------- mostrar informacion en modo diccionario")

print("a1: ",a1.__dict__)
print("a2: ",a2.__dict__)

print("a1: ",a1.centro)
print("a1: ",a1.nombre)
print("a1: ",a1.nota)

# ---------------------------------------------------- 
print("# ---------------------------------------------------- Python permite acceder a variables publicas dentro dentro de la clase")
print("# ---------------------------------------------------- Cosas extrañas de Python")

print("\n")
class prueba():
    nombre = "Pepe"
    def x(self):
        nombre = "Anabel"
        print(nombre)

p=prueba()
print(p.nombre)

# ---------------------------------------------------- 
print("# ---------------------------------------------------- Como se debe hacer")
class Prueba1():
    def x(self):
        nombre = "Ana"
        return nombre

p = Prueba1()
print(p.x())


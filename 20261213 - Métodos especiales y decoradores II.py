class SensorTemperatura:
    def __init__(self):
        self._celsius = 20.0
    def leer(self):
        return self._celsius
    def calibrar(self, delta):
        self._celsius += float(delta)
        
        
s = SensorTemperatura()
print("Lectura:",s.leer())
s.calibrar(1.5)
print("Lectura",s.leer())
print("\n")

#------------------------------------------------------------------------------------------
#------------------------------ Getters y Setter ---> metodo para obtener la informacion y 
#------------------------------ se crean por cada una de las variables de la clase
#------------------------------------------------------------------------------------------

class Persona:
    def __init__(self, nombre, edad):
        self._nombre = nombre
        self._edad = edad
        print("Persona creada",self._nombre,self._edad)
        
# Decoradores son unas instrucciones que se ponen justo
# encima del nombre de la funcion y van precedidas por
# una @( arroba ), la @ indica que a continuacion va a
# ir un decorador que es como unas instrucciones extras para la tarea que tiene que hacer
# @property le indica a Python es que tiene que devolver una variable

    @property                                                         #------------------------------ Decoradores
    def nombre(self):
        print("Estoy en el getter de nombre")
        return self._nombre
    
    @nombre.setter                                                     #------------------------------ Decoradores
    def nombre(self, value):
        print("Estoy en el setter de nombre")
        if not isinstance(value, str) or not value.strip():            #------------------------------ Añadido por Gemini
            raise ValueError("El nombre debe ser un texto no vacío")   #------------------------------ Añadido por Gemini
        self._nombre = value
    
    @property                                                         #------------------------------ Decoradores
    def edad(self):
        print("Estoy en el getter de edad")
        return self._edad
    
    @edad.setter                                                     #------------------------------ Decoradores
    def edad(self, value):
        print("Estoy en el setter de edad")
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("La edad debe ser un número entero")
        if value < 0:
            raise ValueError("La edad no puede ser negativa")
        self._edad = value
        
p = Persona(nombre="Sara", edad=30)
print("""p = Persona(nombre="Sara", edad=30)""")    
print(f"{p.nombre} tiene {p.edad} años") # getter
print("p.edad = 31")
p.edad = 31                              # setter
print(f"{p.nombre} tiene {p.edad} años") # getter
    
# Chequeando el fallo
try:
    p.edad = -5
except ValueError as e:
    print("Error:",e)
    
class Persona:
    """Representa a una persona con nombre y edad validados."""

    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("El nombre debe ser un texto no vacío")
        self._nombre = value

    @property
    def edad(self):
        return self._edad

    @edad.setter
    def edad(self, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("La edad debe ser un número entero")
        if value < 0:
            raise ValueError("La edad no puede ser negativa")
        self._edad = value

    def __str__(self):
        return f"{self._nombre} tiene {self._edad} años"

    def __repr__(self):
        return f"Persona(nombre={self._nombre!r}, edad={self._edad!r})"


if __name__ == "__main__":
    p = Persona(nombre="Sara", edad=30)
    print(p)

    p.edad = 31
    print(p)

    try:
        p.edad = -5
    except ValueError as e:
        print("Error:", e)
    
    
    
    
    
    
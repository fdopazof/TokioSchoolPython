import math
### primeros pasos
msg="Hello, World"
### declaracion de variables 
space_odyssey = 2001
phrase="Good night & Good Luck"
result = 10*30
a=5
b=a
### manejo de funciones intrisecas de Python
print(msg)
print(space_odyssey)
print(type(phrase))
print(type(True))
print(type(result))
print(id(a))
print(id(b))
nombre = input("¿Cómo te llamas? ")
print("Hola,", nombre)

edad = int(input("¿Cuántos años tienes? "))
print("El año que viene tendrás", edad + 1)
precios = [19.99,5.5,42.00,12.75]
mas_barato = min(precios)
print("El precio mas bajo es:",mas_barato)
### Ordenar listas sin modificar el original
numeros = [40, 10, 85, 23]
ordenados = sorted(numeros)
print("Ordenados:", ordenados)      # Resultado: [10, 23, 40, 85]
print("De mayor a menor:", sorted(numeros, reverse=True))  # [85, 40, 23, 10]
#### Recorrer una lista sabiendo la posición
tareas = ["Estudiar Python", "Hacer ejercicios", "Descansar"]
for indice, tarea in enumerate(tareas, start=1):
    print(f"{indice}. {tarea}")
#### Pycheck Circle area
def run(radius: float) -> float:
    area = math.pi * (radius**2)
    return area
radio = float(input("Radio del circulo? "))
print("El circulo tiene un perimetro de:", run(radio))
      

    
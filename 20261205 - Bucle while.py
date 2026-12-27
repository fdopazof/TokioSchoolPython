contador = 1

while contador <=5:
    print("Contador vale:", contador)
    contador = contador + 1
    
print("Fin del bucle")

for numero in [1, 2, 3, 4, 5]:
    print("Numero:", numero)
print("Fin del bucle for")

nombres = ["Cristian", "Eva", "Sara"]
for n in nombres:
    print("Nombre:",n.upper())
print("Fin del bucle for")

# usar enumerate() con for
frutas=["Manzana","Pera", "Platano", "Kiwi"]
for indice, fruta in enumerate(frutas, start=1):
    print ("indice", indice, "Frutas -->> ", fruta)
print(" ")
for indice, fruta in enumerate(frutas):
    print ("indice", indice+1, "Frutas -->> ", fruta)
    
# usar range(inicio, fin, salto) con for
for i in range(1,10,2):
    print("Iteracion ...",i+1)
    
x=5
for i in range(1,6):
    print("Iteracion:",i)
    x*=x
    print("Indice:", i, "Valor X:", x)
print("Valor final de X:", x)
    

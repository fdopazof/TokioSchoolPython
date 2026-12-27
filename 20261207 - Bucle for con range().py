frutas = ["manzana","pera","platano","kiwi"]

for indice, fruta in enumerate(frutas):
    print(indice,fruta)

print("")

for indice, fruta in enumerate(frutas):
    print(indice+1,fruta)

print("")

for indice, fruta in enumerate(frutas, start=173):
    print(indice+1,fruta)

print("\nContar de 1 en 1")
for i in range(1,6):
    print("Iteracion:",i)
    
print("\nContar de 5 en 5")
for i in range(0,31,5):
    print("Iteracion:",i)

    
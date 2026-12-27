frutas = ["manzana","pera","platano","kiwi"]

for indice, fruta in enumerate(frutas):
    print(indice,fruta)

print("")

for indice, fruta in enumerate(frutas):
    print(indice+1,fruta)

print("")

for indice, fruta in enumerate(frutas, start=173):
    print(indice+1,fruta)

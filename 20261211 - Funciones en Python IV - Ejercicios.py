def cuantos_numeros():
    texto = input("Introduce la cantidad de valores a consultar:")
    numero = int(texto)
    return numero

def leer_numero(indice):
    texto = input("Introduce el numero "+str(indice)+":  ")
    numero = float(texto)
    return numero

def leer_varios_numeros(cuantos):
    numeros = []
    indice = 1
    for i in range(cuantos):
        indice = i+1
        n = leer_numero(indice)
        numeros.append(n)
    print("Se han leido estos numeros",numeros)
    return numeros

def calcular_media(numeros):
    return sum(numeros) / len(numeros)

def main():
    print("Vamos a leer varios numeros y a calcular su media.\n")
    
    cantidad_de_numeros = cuantos_numeros()
    print("Se van a pedir ",cantidad_de_numeros," numeros")        
    numeros = leer_varios_numeros(cantidad_de_numeros)
    print("\nHas introducido:",numeros)
    
    media = calcular_media(numeros)
    print("La media de los numeros es:", media)
    

main()


def cuantos_numeros() ->int:
    while True:
        try:
            numero = int(input("Introduce la cantidad de valores a consultar:"))
            if numero >= 1:
                return numero
            print("Introduce un número entero mayor que 1.")
        except Exception as e:
            print("ExceptionValueError Capturada:",e)
            print("Entrada no válida. Introduce un número entero.")
        

def leer_numero(indice:int) -> float:
    while True:
        texto = input(f"Introduce el numero {indice}:").strip().replace(",",".")
        texto = texto.strip()
        texto = texto.replace(",",".")
        try:
            numero = float(texto)
            return numero
        except ValueError:
            print("Entrada no válida. Introduce un número decimal o entero.")
            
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
    print(f"Se van a pedir {cantidad_de_numeros} numeros")
    numeros = leer_varios_numeros(cantidad_de_numeros)
    print("\nHas introducido:",numeros)
    
    media = calcular_media(numeros)
    print("La media de los numeros es:", media)
    

main()


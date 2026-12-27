#Utilizando funciones con Python
#------------------------------ Declaracion de Funciones con Python ------------------------------
def saludar():
    print("Hola desde la funcion saludar")
    
def saludar_persona(nombre):
    print("Hola", nombre)
    
def presentar(nombre, edad):
    print("Me llamo", nombre, "y tengo", edad, "años")
    
def sumar(a,b):
    resultado = a + b
    return resultado

#------------------------------Funcion de retorno multiple ------------------------------
#------------------------------Funcion de calcular estadisticas------------------------------
#------------------------------pasandole una lista en Python------------------------------
#lista_numeros = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
#minimo, maximo, media = calcular_estadisticas(lista_numeros)
#print("Minimo", minimo)
#print("Maximo", maximo)
#print("Media", media)

def calcular_estadisticas(numeros):
    minimo = min(numeros)
    maximo = max(numeros)
    media = sum(numeros) / len(numeros)
    return minimo, maximo, media


#------------------------------Programa con Funciones en Python------------------------------
#------------------------estructuras de programa con funciones en python------------------------------
def obtener_temperaturas():
    temperaturas = [18,21,19,22]
    #print("--- Obtener temperaturas")
    return temperaturas

def calcular_media(temperaturas):
    #print("--- Calcular media")
    return sum(temperaturas) / len(temperaturas)

def mostrar_resultado(media):
    #print("--- mostrar_resultado")
    print("La temperatura media es:", media)
    
def main():
    datos=obtener_temperaturas()
    media = calcular_media(datos)
    mostrar_resultado(media)
    

print("Inicio del programa")

saludar_persona("Cristian")
saludar_persona("Laura")
print("\n------------------------------","Funciones con Python","------------------------------")
presentar("Pedro", 30)
print("\n------------------------------","Funciones con Python","------------------------------")
#------------------------------ puedo enviar los parametros directo a las variables ------------------------------")
presentar(edad=999, nombre="artropodo")
presentar(nombre="artropodo",edad=999)
print("Final del programa")    
print("\n------------------------------","Funciones con Python","------------------------------")
resultado = sumar(3,5)
print("El resultado es",resultado)
print("El resultado es",sumar(3,5))
#------------------------------ puedo enviar una lista de parametros a una funcion ------------------------------")
print("\n------------------------------","Funciones con una lista como parametros","------------------------------")
lista_numeros = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
minimo, maximo, media = calcular_estadisticas(lista_numeros)
print("Minimo", minimo)
print("Maximo", maximo)
print("Media", media)

print("\n------------------------------","Estructuras de programas con funciones","------------------------------")
#------------------------------Programa con Funciones en Python------------------------------
#------------------------estructuras de programa con funciones en python------------------------------
if __name__ == "__main__":
    main()


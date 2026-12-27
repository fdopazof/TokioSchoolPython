persona = {"nombre":"Cristian", "edad":30,"pais":"España"}
#persona es el diccionario

print("\n==============================","#Recorrer solo las claves","==============================")
for clave in persona.keys():
    print("Clave:", clave)
    
print("\n==============================","#Recorrer solo los Valores","==============================")
for clave in persona.values():
    print("Clave:", clave)
    
print("\n==============================","Recorrer claves y valores a la vez","==============================")
for clave, valor in persona.items():
    print(clave, "--->", valor)
    
print("\n==============================","Como buscar un nombre en una lista","==============================")
paises=["España", "Portugal","Francia","Italia"]
buscado="Alemania"
encontrado=False        # evaluamos con una variable booleana
                        # para mostrar resultados
                        # esta variable se utiliza de bandera
for pais in paises:
    if pais == buscado:
        encontrado = True
        break           # Break es en minusculas
if encontrado:          # utilizamos la bandera para mostrar el resultado
    print("Se ha encontrado el pais:", buscado)
else:
    print("NO se ha encontrado el pais:", buscado)

print("\n==============================","Como buscar una condicion en una lista de diccionarios","==============================")
paises=[{"nombre":"España", "poblacion_millones":47},
        {"nombre":"Portugal", "poblacion_millones":10},
        {"nombre":"Francia", "poblacion_millones":67},
        {"nombre":"Italia", "poblacion_millones":0.08},
        {"nombre":"ecuador", "poblacion_millones":18},
        {"nombre":"egipto", "poblacion_millones":48}]
poblacion_minima = 10
for pais in paises: # Recorriendo la lista de diccionarios con un bucle for 
    if pais["poblacion_millones"]>= poblacion_minima:
        print(pais["nombre"], "tiene mas de ", poblacion_minima, "millones de habitantes","--->", pais["nombre"], "tiene mas de ", pais["poblacion_millones"],"millones de habitantes")

print("\n==============================","Añadimos otra condicion al bucle for:","==============================")
print("==============================","utilizamos lower(), startswith() y title()","==============================")
for pais in paises: # Recorriendo la lista de diccionarios con un bucle for 
    if pais["poblacion_millones"]>= poblacion_minima and pais["nombre"].lower().startswith("e"):
        print(pais["nombre"].title(), "tiene mas de ", poblacion_minima, "millones de habitantes","--->", pais["nombre"], "tiene mas de ", pais["poblacion_millones"],"millones de habitantes")

print("\n==============================","Ejemplo de bucles sin break, con variable de control(bandera)","==============================")
numeros =[3, 6, 7, 12, 5, 9, 20]    #Diccionario ... tiene 7 elementos
                                    #y con len() obtengo cuantos elementos tiene el vector
objetivo = 12
no_encontrado = True
i = 0                               # la variable i funciona como variable de control

while i < len(numeros) and no_encontrado:
    if numeros[i] == objetivo:
        print(" Numero encontrado:!", numeros[i])
        encontrado = False
    i = i + 1        				# i = i + 1 se puede abreviar con i+=1

    

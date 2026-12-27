paises = ["España","Portugal","Francia","Italia"]
buscado="Francia"

encontrado = False

for pais in paises:
    if pais == buscado:
        encontrado = True
        break
        
if encontrado:
    print("Se ha encontrado el pais:", buscado)
else:
    print("No se ha encontrado el pais:", buscado) 

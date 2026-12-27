def raiz_cuadrada(n):
    if not isinstance(n, (int, float)):
        raise TypeError("n debe ser int o float")
    if n < 0:
        raise ValueError("n debe ser >= 0")
    return n ** 0.5

def parsear_entero_o_none(texto):
    try:
        return int(texto)
    except(TypeError, ValueError) as e:
        print ("tipo no valido",e)
    return None
    
#---------------------------------- main() -------------------------------------

try:
    print(raiz_cuadrada(-9))
except (TypeError, ValueError) as e:
    print(e)
    print(type(e))
    print("""--------------------------------------------------print(e.args)""")
    print(e.args)
    print("Error al calcular la raíz cuadrada:", e)
    
    
print("--------------------------- Como capturar varios tipos de excepciones -------------------------------------")
print(parsear_entero_o_none("123"))
print(parsear_entero_o_none("12.3"))
print(parsear_entero_o_none("none"))

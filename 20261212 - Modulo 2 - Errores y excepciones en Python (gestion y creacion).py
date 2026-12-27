#def raiz_cuadrada(n):
#    if not isinstance(n, (int, float)):
#        raise TypeError("n debe ser int o float")
#    if n < 0:
#        raise ValueError("n debe ser >= 0")
#    return n ** 0.5
#
#
#try:
#    print(raiz_cuadrada(-9))
#except (TypeError, ValueError) as e:
#    print("Error al calcular la raíz cuadrada:", e)
#
#print(raiz_cuadrada(9))

def raiz_cuadrada(n: int | float) -> float:
    """Calcula la raíz cuadrada de un número real no negativo."""
    if isinstance(n, bool) or not isinstance(n, (int, float)):
        raise TypeError("n debe ser int o float (no booleano)")
    if n < 0:
        raise ValueError("n debe ser >= 0")
    return n ** 0.5


def evaluar_casos(valores: list) -> None:
    """Evalúa una lista de valores y gestiona las excepciones esperadas."""
    for valor in valores:
        try:
            resultado = raiz_cuadrada(valor)
            print(f"raiz_cuadrada({valor!r}) = {resultado}")
        except (TypeError, ValueError) as e:
            print(f"Error con {valor!r}: {e}")


def main() -> None:
    """Punto de entrada principal del programa."""
    casos_de_prueba = [-9, "9", True, 9, 2.25]
    evaluar_casos(casos_de_prueba)


if __name__ == "__main__":
    main()
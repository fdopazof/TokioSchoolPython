def cuantos_numeros() -> int:
    while True:
        try:
            cantidad = int(input("Introduce la cantidad de valores a consultar: "))
            if cantidad >= 0:
                return cantidad
            print("Introduce un número entero igual o mayor que 0.")
        except ValueError:
            print("Entrada no válida. Introduce un número entero.")


def leer_numero(indice: int) -> float:
    while True:
        entrada = input(f"Introduce el numero {indice}: ").strip().replace(",", ".")
        try:
            return float(entrada)
        except ValueError:
            print("Entrada no válida. Introduce un número válido.")


def leer_varios_numeros(cuantos: int) -> list[float]:
    return [leer_numero(indice) for indice in range(1, cuantos + 1)]


def calcular_media(numeros: list[float]) -> float | None:
    if not numeros:
        return None
    return sum(numeros) / len(numeros)


def main() -> None:
    print("Vamos a leer varios numeros y a calcular su media.\n")

    cantidad_de_numeros = cuantos_numeros()
    print(f"Se van a pedir {cantidad_de_numeros} numeros")

    numeros = leer_varios_numeros(cantidad_de_numeros)
    print("\nHas introducido:", numeros)

    media = calcular_media(numeros)
    if media is None:
        print("No se puede calcular la media porque no se introdujeron números.")
    else:
        print(f"La media de los numeros es: {media:.2f}")


if __name__ == "__main__":
    main()
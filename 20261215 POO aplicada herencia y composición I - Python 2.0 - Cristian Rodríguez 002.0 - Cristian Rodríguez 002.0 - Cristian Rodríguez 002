class Viaje:
    def __init__(self, origen, destino, precio):
        self.origen = origen
        self.destino = destino
        self.precio = float(precio)

    def __repr__(self):
        return (
            f"Viaje(origen={self.origen!r}, "  # !r para ver internamente los tipos de dato
            f"destino={self.destino!r}, "
            f"precio={self.precio!r})"
        )

    def __str__(self):
        return f"{self.origen} -> {self.destino} -> ({self.precio:.2f}€)"

v = Viaje(origen="Madrid", destino="Barcelona", precio=39.9)  # Esto ejecuta el __init__
print("print(v):", v)  # Esto ejecuta el __str__, si no existe, se ejecuta el __repr__
print("repr(v):", repr(v))  # Esto ejecuta el __repr__, si no existe, se ejecuta el __str__ y si no existe, se muestra la dirección de memoria
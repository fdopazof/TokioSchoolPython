#ejercicio 1: Estrategias para eliminar signos de puntuacion

import string #traer al programa un modulo de python
# PUNTUACION = ".,!$%&/()=?!" forma basica
PUNTUACION = set('''.,"!"·$%&/()=?¿@#~€¬''')
print('string.punctuation')
print(string.punctuation)

texto = input("introduce un texto:")
texto_limpio = ""
for car in texto:
    if car not in PUNTUACION:
        texto_limpio += car #concatenacion -> texto_limpio = texto_limpio + car
print(texto_limpio)


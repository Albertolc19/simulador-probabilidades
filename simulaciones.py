import random


def lanzarMonedas(cantidad):
    caras = 0
    cruces = 0

    for i in range(cantidad):
        resultado = random.randint(0, 1)

        if resultado == 0:
            caras += 1
        else:
            cruces += 1

    return caras, cruces


def lanzarDados(cantidad):
    resultados = [0, 0, 0, 0, 0, 0]

    for i in range(cantidad):
        numero = random.randint(1, 6)
        resultados[numero - 1] += 1

    return resultados


def simularProbabilidad(cantidad, probabilidad):
    exitos = 0
    fallos = 0

    for i in range(cantidad):
        numero = random.random()

        if numero < probabilidad / 100:
            exitos += 1
        else:
            fallos += 1

    return exitos, fallos
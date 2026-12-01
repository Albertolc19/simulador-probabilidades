from simulaciones import lanzarMonedas, lanzarDados, simularProbabilidad
from graficas import mostrarGrafica


def mostrarMenu():
    print("\n--- SIMULADOR DE PROBABILIDADES ---")
    print("1. Lanzamiento de monedas")
    print("2. Lanzamiento de dados")
    print("3. Probabilidad personalizada")
    print("4. Salir")


while True:
    mostrarMenu()

    opcion = input("Selecciona una opción: ")

    if opcion == "4":
        print("Cerrando programa...")
        break

    if opcion not in ["1", "2", "3"]:
        print("Opción incorrecta")
        continue

    try:
        cantidad = int(input("Cantidad de experimentos: "))

        if cantidad <= 0:
            print("La cantidad debe ser mayor que 0")
            continue

        if opcion == "1":
            caras, cruces = lanzarMonedas(cantidad)

            etiquetas = ["Cara", "Cruz"]
            resultados = [caras, cruces]
            teoricas = [50, 50]

        elif opcion == "2":
            resultados = lanzarDados(cantidad)

            etiquetas = ["1", "2", "3", "4", "5", "6"]
            teoricas = [100 / 6] * 6

        elif opcion == "3":
            probabilidad = float(input("Introduce la probabilidad (%): "))

            if not 0 <= probabilidad <= 100:
                print("Introduce una probabilidad entre 0 y 100")
                continue

            exitos, fallos = simularProbabilidad(cantidad, probabilidad)

            etiquetas = ["Éxito", "Fallo"]
            resultados = [exitos, fallos]
            teoricas = [probabilidad, 100 - probabilidad]

        for i in range(len(resultados)):
            porcentaje = resultados[i] / cantidad * 100

            print("\nResultado:", etiquetas[i])
            print("Cantidad:", resultados[i])
            print("Experimental:", round(porcentaje, 2), "%")
            print("Teórica:", round(teoricas[i], 2), "%")

        mostrarGrafica(etiquetas, resultados, teoricas, cantidad)

    except ValueError:
        print("Debes introducir un número válido")
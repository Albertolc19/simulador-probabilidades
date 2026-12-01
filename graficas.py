def mostrarGrafica(etiquetas, resultados, teoricas, cantidad):

    print("\n--- GRÁFICA DE RESULTADOS ---")

    for i in range(len(resultados)):

        porcentaje = resultados[i] / cantidad * 100

        barra = "#" * int(porcentaje / 2)

        print(etiquetas[i], "|", barra, round(porcentaje, 2), "%")
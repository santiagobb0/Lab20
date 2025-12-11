def normalizar(lista, modo):
    if not isinstance(lista, list) or len(lista) == 0:
        raise ValueError("La lista debe ser llenada con al menos un número")
    if modo not in ("minmax", "zscore", "unit"):
        raise ValueError("Modo inválido-- Use: 'minmax', 'zscore' o 'unit'")
    datos = lista[:]
    if modo == "minmax":
        minimo = min(datos)
        maximo = max(datos)
        rango = maximo - minimo

        if rango == 0:
            return [0.0 for _ in datos]  

        return [(x - minimo) / rango for x in datos]
    elif modo == "zscore":
        media = sum(datos) / len(datos)
        var = sum((x - media) ** 2 for x in datos) / len(datos)
        sd = var ** 0.5

        if sd == 0:
            return [0.0 for _ in datos]

        return [(x - media) / sd for x in datos]

    elif modo == "unit":
        norma = sum(x**2 for x in datos) ** 0.5

        if norma == 0:
            return [0.0 for _ in datos]

        return [x / norma for x in datos]

print("=== NORMA VECTOR===")

valores = [10, 20, 30]

while True:
    print("\nLista original:", valores)
    print("Modos disponibles: entre 0 y 1 | estandarizar | vector unitario")

    modo = input("Ingrese modo de normalización: ").lower()

    try:
        resultado = normalizar(valores, modo)
        print("\nResultado:", resultado)
    except Exception as e:
        print("Error:", e)

    if input("\n Desea repetir proceso?(s/n): ").lower() != "s":
        print("Programa finalizado")
        break
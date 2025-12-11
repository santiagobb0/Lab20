def pedir_entero_mayor_igual_3():
    while True:
        entrada = input("Ingrese un número N (≥ 3): ")
        if entrada.isdigit(): 
            n = int(entrada)
            if n >= 3:
                return n
            else:
                print("Error: N debe ser mayor o igual a 3\n")
        else:
            print("Ingrese solo números enteros\n")

def generar_espiral(n):
    matriz = [[0] * n for _ in range(n)]
    num = 1
    left, right = 0, n - 1
    top, bottom = 0, n - 1
    while left <= right and top <= bottom:
        for col in range(left, right + 1):
            matriz[top][col] = num
            num += 1
        top += 1
        for row in range(top, bottom + 1):
            matriz[row][right] = num
            num += 1
        right -= 1
        if top <= bottom:
            for col in range(right, left - 1, -1):
                matriz[bottom][col] = num
                num += 1
            bottom -= 1
        if left <= right:
            for row in range(bottom, top - 1, -1):
                matriz[row][left] = num
                num += 1
            left += 1
    return matriz

def imprimir_matriz(m):
    for fila in m:
        print(" ".join(f"{num:3}" for num in fila))

print("=== MATRIZ NxN ===")

while True:
    N = pedir_entero_mayor_igual_3()
    matriz = generar_espiral(N)

    print("\n--- MATRIZ CREADA---")
    imprimir_matriz(matriz)
    print()
    repetir = input("¿Crear matriz? (s/n): ").lower()
    if repetir != "s":
        print("Cierre")
        break
def calcular_impuesto(ingreso_anual):
    tramos = [
        (0, 20000, 0.00),
        (20000, 50000, 0.10),
        (50000, 100000, 0.20),
        (100000, float('inf'), 0.30)
    ]
    impuesto_total = 0
    impuestos_por_tramo = []
    for limite_inferior, limite_superior, tasa in tramos:
        if ingreso_anual > limite_inferior:
            monto_gravado = min(ingreso_anual, limite_superior) - limite_inferior
            impuesto = monto_gravado * tasa
            impuestos_por_tramo.append((limite_inferior, limite_superior, tasa, impuesto))
            impuesto_total += impuesto
    return impuesto_total, impuestos_por_tramo

while True:
    print("\n=== CALCULADORA DE IMPUESTOS===")
    
    ingreso_mensual = float(input("Ingrese su ingreso mensual: S/"))
    ingreso_anual = ingreso_mensual * 14 
    print(f"\nIngreso anual calculado: S/ {ingreso_anual:,.2f}")
    impuesto_total, detalles = calcular_impuesto(ingreso_anual)
    print("\n--- IMPUESTO POR TRAMO ---")
    for li, ls, tasa, imp in detalles:
        ls_text = f"{ls}" if ls != float('inf') else "más"
        print(f"Tramo [{li} - {ls_text}]: tasa {tasa*100:.0f}% ----- impuesto: S/ {imp:,.2f}")
    print("\n--- RESULTADOS TOTALES ---")
    print(f"Total de impuestos: S/ {impuesto_total:,.2f}")
    tasa_efectiva = (impuesto_total / ingreso_anual) * 100
    print(f"Tasa efectiva real: {tasa_efectiva:.2f}%")
    opcion = input("\n¿Calcular nuevamente? (s/n): ").lower()
    if opcion != 's':
        break
print("\nFin")
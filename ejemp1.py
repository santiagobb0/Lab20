print("=== CALCULAR SALARIO NETO ===")
salario_base = float(input("Salario base: "))
horas_extras = float(input("Horas extras trabajadas: "))
pago_hora_extra = float(input("Pago por hora extra: "))
bono = float(input("Bono adicional: "))
afp = float(input("Descuento AFP en %: "))
salud = float(input("Descuento Salud en %: "))

salario_bruto = salario_base + (horas_extras * pago_hora_extra) + bono
descuentos = (salario_base * afp / 100) + (salario_base * salud / 100)
salario_neto = salario_bruto - descuentos

print("\n---MONTOS---")
print(f"Salario bruto: {salario_bruto:.2f}")
print(f"Descuentos totales: {descuentos:.2f}")
print(f"Salario neto: {salario_neto:.2f}")
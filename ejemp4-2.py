import numpy as np

def normalizar_np(lista, modo):
    datos = np.array(lista, dtype=float)
    if modo == "minmax":
        minimo = datos.min()
        maximo = datos.max()
        rango = maximo - minimo
        if rango == 0:
            return np.zeros_like(datos)
        return (datos - minimo) / rango
    elif modo == "zscore":
        media = datos.mean()
        sd = datos.std()
        if sd == 0:
            return np.zeros_like(datos)
        return (datos - media) / sd
    elif modo == "unit":
        norma = np.linalg.norm(datos)
        if norma == 0:
            return np.zeros_like(datos)
        return datos / norma

    else:
        raise ValueError("Modo inválido-- Use: 'minmax', 'zscore' o 'unit'")

# Prueba
valores = [10, 20, 30]
print("Original:", valores)
print("entre 0 y 1: ", normalizar_np(valores, "minmax"))
print("estandarizar: ", normalizar_np(valores, "zscore"))
print("vector unitario: ", normalizar_np(valores, "unit"))
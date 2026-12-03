inventario = [
    ["A001", "Mouse", 5, 10],
    ["A002", "Teclado", 20, 8],
    ["A003", "Monitor", 3, 3],
    ["A004", "Cable HDMI", 15, 12],
    ["A005", "Memoria USB", 1, 6],
]

def reabastecer(matriz):
    pendientes = []
    for fila in matriz:
        codigo, nombre, actual, minimo = fila
        if actual <= minimo:
            pendientes.append([codigo, nombre, actual, minimo, minimo - actual])
    return pendientes

resultado = reabastecer(inventario)

if resultado:
    print("Artículos a reabastecer:")
    for c, n, a, m, faltan in resultado:
        print(f"{c} | {n} | Stock: {a} | Mínimo: {m} | Faltan: {faltan}")
else:
    print("No hay artículos por reabastecer.")

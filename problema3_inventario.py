# ============================================================
# PROBLEMA 3 - AUDITORÍA DE INVENTARIO
# Curso: Fundamentos de Programación - Código: 213022
# Universidad Nacional Abierta y a Distancia - UNAD
# Estudiante: Diego Castaño
# ============================================================

# -------------------------------------------------------
# MATRIZ DE INVENTARIO
# Formato de cada fila: [Código, Nombre, Stock Actual, Stock Mínimo Requerido]
# -------------------------------------------------------
inventario = [
    ["A001", "Papel Bond Resma",      15,  20],
    ["A002", "Tóner Impresora",        3,  10],
    ["A003", "Carpetas Archivadoras",  8,   5],
    ["A004", "Bolígrafos Caja x12",    2,  15],
    ["A005", "Grapadora Metálica",     6,   6],
    ["A006", "Resaltadores x6",        1,   8],
]

# -------------------------------------------------------
# MÓDULO (FUNCIÓN): calcular_cantidad_a_pedir
# Recibe el stock actual y el stock mínimo de un artículo.
# Retorna la cantidad que se debe pedir:
#   - Si stock actual < stock mínimo → pedir la diferencia
#   - Si stock actual >= stock mínimo → pedir 0 (no necesita reabastecimiento)
# -------------------------------------------------------
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    else:
        cantidad_a_pedir = 0
    return cantidad_a_pedir

# -------------------------------------------------------
# PROGRAMA PRINCIPAL
# Recorre la matriz, llama a la función por cada artículo
# y muestra el informe de pedidos
# -------------------------------------------------------
print("=" * 55)
print("       INFORME DE AUDITORÍA DE INVENTARIO")
print("=" * 55)
print(f"{'Artículo':<25} {'Stock Actual':>12} {'Stock Mín':>9} {'A Pedir':>9}")
print("-" * 55)

for fila in inventario:
    codigo       = fila[0]
    nombre       = fila[1]
    stock_actual = fila[2]
    stock_minimo = fila[3]

    # Llamada a la función
    cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

    # Mostrar resultado de cada artículo
    print(f"{nombre:<25} {stock_actual:>12} {stock_minimo:>9} {cantidad:>9}")

print("=" * 55)

# -------------------------------------------------------
# LISTA DE PEDIDOS: solo los artículos que necesitan reabastecimiento
# -------------------------------------------------------
print("\n>>> LISTA DE PEDIDOS (artículos a reabastecer):\n")

hay_pedidos = False
for fila in inventario:
    nombre       = fila[1]
    stock_actual = fila[2]
    stock_minimo = fila[3]

    cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

    if cantidad > 0:
        print(f"  - {nombre}: pedir {cantidad} unidades")
        hay_pedidos = True

if not hay_pedidos:
    print("  No hay artículos que necesiten reabastecimiento.")

print()

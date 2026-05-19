# ============================================================
#  Auditoría de Inventario — Fase 5 Fundamentos de Programación
#  Nombre: Mauro Fernando Lopez Mosquera
#  Grupo:  213022_198
# ============================================================

# --- 1. MATRIZ DE INVENTARIO ---
# Columnas: [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    ["A001", "Lapiceros",        10, 25],
    ["A002", "Resmas de papel",   50, 30],
    ["A003", "Carpetas",          5,  20],
    ["A004", "Marcadores",        18, 18],
    ["A005", "Tijeras",           3,  15],
    ["A006", "Grapadoras",        8,   5],
]

# --- 2. MÓDULO (FUNCIÓN) ---
# Determina la cantidad exacta a pedir para un artículo
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual  # Diferencia a reponer
    else:
        return 0                            # Stock suficiente

# --- 3. LÓGICA PRINCIPAL Y SALIDA ---
print("=" * 45)
print("     REPORTE DE PEDIDOS — AUDITORÍA")
print("=" * 45)
print(f"{'Artículo':<20} {'Cant. a pedir':>13}")
print("-" * 45)

for articulo in inventario:
    codigo       = articulo[0]
    nombre       = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    if cantidad > 0:
        estado = "⚠ PEDIR"
    else:
        estado = "✓ OK"

    print(f"[{codigo}] {nombre:<18} {cantidad:>5} uds   {estado}")

print("=" * 45)
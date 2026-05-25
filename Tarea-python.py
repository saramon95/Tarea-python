# ==========================================
# 1. FUNCIÓN (MÓDULO) DE LÓGICA DE NEGOCIO
# ==========================================
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo.
    - Si el stock actual es menor al mínimo, pide la diferencia.
    - Si es suficiente, pide cero.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# ==========================================
# 2. ESTRUCTURA DE DATOS (MATRIZ)
# ==========================================
# Formato: [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]
inventario = [
    ["ART01", "Cemento Gris (Bulto)", 15, 50],
    ["ART02", "Varilla Corrugada 1/2", 60, 40],
    ["ART03", "Tubo PVC 1/2 pulgada", 8, 25],
    ["ART04", "Bloque de Arcilla", 200, 200],
    ["ART05", "Pintura Blanca (Galón)", 3, 12]
]


# ==========================================
# 3. PROCESAMIENTO Y SALIDA DE DATOS
# ==========================================
print("==================================================")
print("          INFORME DE PEDIDOS Y REABASTECIMIENTO    ")
print("==================================================")
print(f"{'ARTÍCULO':<25} | {'CANTIDAD A PEDIR':<15}")
print("-" * 45)

# Recorremos la matriz fila por fila
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    
    # Llamamos al módulo para calcular la cantidad necesaria
    cantidad_pendiente = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
    
    # Mostramos en la lista solo los que necesitan reabastecimiento (opcional, pero ideal para un reporte)
    # Si prefieres mostrar todos, incluso los que están en 0, puedes quitar el "if"
    if cantidad_pendiente > 0:
        print(f"{nombre:<25} | {cantidad_pendiente:<15}")

print("==================================================")
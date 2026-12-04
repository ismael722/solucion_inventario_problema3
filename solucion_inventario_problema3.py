# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA
# Problema 3: Control de inventario y reabastecimiento
# Estudiante: Ismael Barraza

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Calcula cuantas unidades se deben solicitar.
    Si el stock actual es menor al minimo, devuelve la diferencia.
    En caso contrario, devuelve cero.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_reporte(inventario):
    """Muestra el nombre de cada articulo y la cantidad que se debe pedir."""
    print("\nREPORTE DE REABASTECIMIENTO")
    print("-" * 52)
    print(f"{'Articulo':<22}{'Stock actual':>14}{'Cantidad a pedir':>16}")
    print("-" * 52)

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print(f"{nombre:<22}{stock_actual:>14}{cantidad:>16}")

        if cantidad > 0:
            print(f"  -> Solicitar {cantidad} unidad(es) del codigo {codigo}.")
        else:
            print(f"  -> No necesita reabastecimiento (codigo {codigo}).")


def main():
    # Matriz: [codigo, nombre, stock actual, stock minimo requerido]
    inventario = [
        ["A001", "laptop gamer", 8, 15],
        ["A002", "impresora", 20, 10],
        ["A003", "audifonos", 3, 8],
        ["A004", "memorias USB", 12, 12],
        ["A005", "camara web", 4, 10]
    ]

    mostrar_reporte(inventario)


if __name__ == "__main__":
    main()

# ==============================================================================
# Curso: Fundamentos de Programación (213022) - UNAD
# Fase 5 - Evaluación Final POA
# Estudiante: Cindy Ortiz
# Problema 2: Gestión del menú en un restaurante
# ==============================================================================

def inicializar_menu():
    """
    Crea y retorna la matriz inicial del menú del restaurante con 8 productos
    de diferentes categorías.
    Formato por fila: [Nombre del producto, Categoría, Precio base]
    """
    menu = [
        ["Bandeja Paisa", "Platos Fuertes", 32000],
        ["Ajiaco Santafereño", "Platos Fuertes", 26000],
        ["Pasta Carbonara", "Platos Fuertes", 24000],
        ["Empanadas Criollas (x3)", "Entradas", 9000],
        ["Patacones con Hogao", "Entradas", 12000],
        ["Jugo Natural en Agua", "Bebidas", 7000],
        ["Limonada de Coco", "Bebidas", 11000],
        ["Cheesecake de Maracuyá", "Postres", 14000]
    ]
    return menu


def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto aplicando un 15% de descuento
    si pertenece a la categoría objetivo y su precio base supera el umbral.
    En caso contrario, mantiene el precio base sin cambios.
    """
    porcentaje_descuento = 0.15

    pertenece_categoria = categoria.strip().lower() == categoria_objetivo.strip().lower()
    supera_umbral = precio_base > umbral_precio

    if pertenece_categoria and supera_umbral:
        descuento = precio_base * porcentaje_descuento
        precio_final = precio_base - descuento
        return precio_final
    else:
        return float(precio_base)


def mostrar_reporte_menu(menu, categoria_objetivo, umbral_precio):
    """
    Recorre la matriz del menú, calcula el precio final de cada producto
    y muestra un informe detallado en consola.
    """
    print("=" * 72)
    print("       REPORTE DE PROMOCIONES - MENÚ DEL RESTAURANTE")
    print("=" * 72)
    print("Condiciones de la promoción (15% DTO):")
    print(f"  * Categoría objetivo : {categoria_objetivo}")
    print(f"  * Precio base mayor a: ${umbral_precio:,.0f}")
    print("-" * 72)
    print(f"{'PRODUCTO':<28} | {'PRECIO BASE':>14} | {'PRECIO FINAL':>14} | {'ESTADO'}")
    print("-" * 72)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            precio_base, categoria, categoria_objetivo, umbral_precio
        )

        estado = "15% DCTO" if precio_final < precio_base else "Precio normal"
        print(f"{nombre:<28} | ${precio_base:>13,.0f} | ${precio_final:>13,.0f} | {estado}")

    print("=" * 72)


def main():
    # 1. Inicializar matriz con los productos del menú
    menu_restaurante = inicializar_menu()

    # 2. Definir criterios de la promoción
    categoria_promocion = "Platos Fuertes"
    umbral_minimo = 25000

    # 3. Generar y mostrar salida requerida
    mostrar_reporte_menu(menu_restaurante, categoria_promocion, umbral_minimo)


if __name__ == "__main__":
    main()
    
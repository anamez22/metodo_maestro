def merge_sort(arr):
    """
    Implementación del algoritmo Merge Sort
    Args:
        arr: Lista de elementos a ordenar
    Returns:
        Lista ordenada
    """
    # Caso base: arreglo con 0 o 1 elemento ya está ordenado
    if len(arr) <= 1:
        return arr
    
    print(f"Dividiendo: {arr}")
    
    # Paso 1: DIVIDIR - encontrar el punto medio
    mid = len(arr) // 2
    
    # Dividir el arreglo en dos mitades
    left_half = arr[:mid]
    right_half = arr[mid:]
    
    print(f"  Mitad izquierda: {left_half}")
    print(f"  Mitad derecha: {right_half}")
    print()
    
    # Paso 2: CONQUISTAR - ordenar recursivamente las mitades
    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)
    
    # Paso 3: COMBINAR - unir las mitades ordenadas
    merged = merge(left_sorted, right_sorted)
    print(f"Combinando: {left_sorted} y {right_sorted} → {merged}")
    
    return merged


def merge(left, right):
    """
    Combina dos listas ordenadas en una sola lista ordenada
    Args:
        left: Lista ordenada izquierda
        right: Lista ordenada derecha
    Returns:
        Lista combinada y ordenada
    """
    result = []
    i = j = 0  # Índices para recorrer left y right
    
    # Comparar elementos de ambas listas y agregar el menor
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    # Agregar elementos restantes de left (si los hay)
    while i < len(left):
        result.append(left[i])
        i += 1
    
    # Agregar elementos restantes de right (si los hay)
    while j < len(right):
        result.append(right[j])
        j += 1
    
    return result


# Versión optimizada con menos impresión para pruebas grandes
def merge_sort_optimized(arr):
    """
    Versión optimizada de Merge Sort sin prints intermedios
    """
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]
    
    left_sorted = merge_sort_optimized(left_half)
    right_sorted = merge_sort_optimized(right_half)
    
    return merge(left_sorted, right_sorted)


def demostrar_merge_sort():
    """
    Función para demostrar el funcionamiento de Merge Sort
    """
    print("=== DEMOSTRACIÓN MERGE SORT ===\n")
    
    # Caso de prueba
    arr = [38, 27, 43, 3, 9, 82, 10]
    print(f"Arreglo original: {arr}")
    print("\nProceso de división y combinación:\n")
    
    sorted_arr = merge_sort(arr.copy())
    
    print(f"\nResultado final: {sorted_arr}")
    
    # Verificación
    print(f"\n¿Está correctamente ordenado? {sorted_arr == sorted(arr)}")


def analizar_complejidad():
    """
    Análisis detallado de la complejidad computacional usando el Método Maestro
    """
    print("\n" + "="*50)
    print("ANÁLISIS DE COMPLEJIDAD - MÉTODO MAESTRO")
    print("="*50)
    
    print("\nEcuación de recurrencia para Merge Sort:")
    print("T(n) = 2T(n/2) + O(n)")
    print("\nDonde:")
    print("• a = 2 (número de subproblemas)")
    print("• b = 2 (factor de división)") 
    print("• f(n) = O(n) (costo de combinar)\n")
    
    print("Paso 1: Calcular n^(log_b a)")
    print("log_b a = log₂ 2 = 1")
    print("n^(log_b a) = n¹ = n\n")
    
    print("Paso 2: Comparar f(n) con n^(log_b a)")
    print("f(n) = O(n)")
    print("n^(log_b a) = n")
    print("∴ f(n) = Θ(n^(log_b a))\n")
    
    print("Paso 3: Aplicar el caso correspondiente")
    print("CASO 2 del Método Maestro: cuando f(n) = Θ(n^(log_b a))")
    print("Solución: T(n) = Θ(n^(log_b a) × log n)\n")
    
    print("RESULTADO FINAL:")
    print("T(n) = Θ(n × log n)\n")
    
    print("Verificación con árbol de recursión:")
    print("• Cada nivel realiza trabajo O(n)")
    print("• Hay log₂n niveles")
    print("• Total: O(n) × O(log n) = O(n log n)")


def prueba_rendimiento():
    """
    Prueba de rendimiento con diferentes tamaños de entrada
    """
    import random
    import time
    
    print("\n" + "="*50)
    print("PRUEBA DE RENDIMIENTO")
    print("="*50)
    
    tamanos = [100, 1000, 5000]
    
    for tamano in tamanos:
        # Generar arreglo aleatorio
        arr = [random.randint(1, 1000) for _ in range(tamano)]
        
        # Medir tiempo de ejecución
        inicio = time.time()
        merge_sort_optimized(arr)
        fin = time.time()
        
        tiempo = fin - inicio
        print(f"Tamaño {tamano}: {tiempo:.4f} segundos")


# Ejemplo de uso y pruebas
if __name__ == "__main__":
    # Demostración del algoritmo
    demostrar_merge_sort()
    
    # Análisis de complejidad
    analizar_complejidad()
    
    # Prueba de rendimiento
    prueba_rendimiento()
    
    # Ejemplos adicionales
    print("\n" + "="*50)
    print("EJEMPLOS ADICIONALES")
    print("="*50)
    
    ejemplos = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 2, 4, 6, 1, 3],
        [1],
        [3, 3, 3, 3],
        [5, 4, 3, 2, 1]
    ]
    
    for i, arr in enumerate(ejemplos, 1):
        original = arr.copy()
        resultado = merge_sort_optimized(arr)
        print(f"Ejemplo {i}: {original} → {resultado}")
        
        

def quicksort(arr, low=0, high=None, partition_func=None):
    """
    Implementación de Quick Sort in-place
    Args:
        arr: Arreglo a ordenar
        low: Índice inicial
        high: Índice final
    """
    if high is None:
        high = len(arr) - 1
    
    if low < high:
        # Seleccionar la función de partición (si no se pasó, usar la global 'particionar')
        pfunc = partition_func if partition_func is not None else globals().get('particionar')
        if pfunc is None:
            raise RuntimeError("No se encontró función de partición 'particionar'.")

        # Particionar el arreglo y obtener el índice del pivote
        pi = pfunc(arr, low, high)

        # Ordenar recursivamente los elementos antes y después del pivote
        quicksort(arr, low, pi - 1, partition_func=pfunc)
        quicksort(arr, pi + 1, high, partition_func=pfunc)

def particionar(arr, low, high):
    """
    Función de partición usando el último elemento como pivote
    Args:
        arr: Arreglo a particionar
        low: Índice inicial
        high: Índice final
    Returns:
        Índice de la posición final del pivote
    """
    pivote = arr[high]  # Seleccionar el último elemento como pivote
    i = low - 1  # Índice del elemento más pequeño
    
    print(f"Particionando: {arr[low:high+1]} con pivote {pivote}")
    
    for j in range(low, high):
        # Si el elemento actual es menor o igual al pivote
        if arr[j] <= pivote:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]  # Intercambiar
            print(f"  Intercambio: {arr[j]} ↔ {arr[i]} → {arr}")
    
    # Colocar el pivote en la posición correcta
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    print(f"  Pivote en posición: {i + 1} → {arr}")
    return i + 1

def quicksort_simple(arr):
    """
    Versión simple de Quick Sort (menos eficiente en memoria pero más legible)
    Args:
        arr: Arreglo a ordenar
    Returns:
        Arreglo ordenado
    """
    if len(arr) <= 1:
        return arr
    
    pivote = arr[len(arr) // 2]
    izquierda = [x for x in arr if x < pivote]
    medio = [x for x in arr if x == pivote]
    derecha = [x for x in arr if x > pivote]
    
    return quicksort_simple(izquierda) + medio + quicksort_simple(derecha)

def demostrar_quicksort():
    """
    Demostración paso a paso del algoritmo Quick Sort
    """
    print("=== DEMOSTRACIÓN QUICK SORT ===\n")
    
    # Caso de prueba
    arr = [10, 7, 8, 9, 1, 5]
    print(f"Arreglo original: {arr}")
    print("\nProceso de ordenamiento:\n")
    
    arr_copia = arr.copy()
    quicksort(arr_copia)
    
    print(f"\nArreglo ordenado: {arr_copia}")
    
    # Verificación
    print(f"\n¿Correctamente ordenado? {arr_copia == sorted(arr)}")

def analizar_complejidad():
    """
    Análisis detallado de complejidad usando el Método Maestro
    """
    print("\n" + "="*60)
    print("ANÁLISIS DE COMPLEJIDAD - MÉTODO MAESTRO")
    print("="*60)
    
    print("\nECUACIÓN DE RECURRENCIA PARA QUICK SORT:")
    print("Caso Promedio: T(n) = 2T(n/2) + O(n)")
    print("Peor Caso: T(n) = T(n-1) + O(n)")
    
    print("\n" + "-"*40)
    print("ANÁLISIS DEL CASO PROMEDIO")
    print("-"*40)
    
    print("\nParámetros:")
    print("• a = 2 (número de subproblemas)")
    print("• b = 2 (factor de división)")
    print("• f(n) = O(n) (costo del particionamiento)\n")
    
    print("Paso 1: Calcular n^(log_b a)")
    print("log_b a = log₂ 2 = 1")
    print("n^(log_b a) = n¹ = n\n")
    
    print("Paso 2: Comparar f(n) con n^(log_b a)")
    print("f(n) = O(n)")
    print("n^(log_b a) = n")
    print("∴ f(n) = Θ(n^(log_b a))\n")
    
    print("Paso 3: Aplicar Caso 2 del Método Maestro")
    print("T(n) = Θ(n^(log_b a) × log n)")
    print("T(n) = Θ(n × log n)\n")
    
    print("RESULTADO CASO PROMEDIO: O(n log n)")
    
    print("\n" + "-"*40)
    print("ANÁLISIS DEL PEOR CASO")
    print("-"*40)
    print("\nCuando el pivote es siempre el elemento mínimo o máximo:")
    print("T(n) = T(n-1) + O(n)")
    print("Solución por expansión:")
    print("T(n) = T(n-1) + O(n)")
    print("     = T(n-2) + O(n-1) + O(n)")
    print("     = ...")
    print("     = O(1) + O(2) + ... + O(n)")
    print("     = O(n²)\n")
    
    print("RESULTADO PEOR CASO: O(n²)")

def prueba_rendimiento():
    """
    Pruebas de rendimiento con diferentes casos
    """
    import random
    import time
    
    print("\n" + "="*60)
    print("PRUEBAS DE RENDIMIENTO")
    print("="*60)
    
    # Diferentes casos de prueba
    casos = {
        "Aleatorio": [random.randint(1, 1000) for _ in range(100)],
        "Ordenado": list(range(100)),
        "Invertido": list(range(100, 0, -1)),
        "Repetidos": [random.choice([1, 2, 3]) for _ in range(100)]
    }
    
    for nombre, arr in casos.items():
        print(f"\nCaso: {nombre}")
        print(f"Muestra: {arr[:10]}..." if len(arr) > 10 else f"Array: {arr}")
        
        # Medir tiempo versión in-place
        arr_copia = arr.copy()
        inicio = time.time()
        quicksort(arr_copia)
        tiempo = time.time() - inicio
        
        print(f"Tiempo: {tiempo:.6f} segundos")
        print(f"Ordenado: {arr_copia == sorted(arr)}")

def comparar_particiones():
    """
    Comparación de diferentes estrategias de selección de pivote
    """
    print("\n" + "="*60)
    print("ESTRATEGIAS DE SELECCIÓN DE PIVOTE")
    print("="*60)
    
    def particionar_primero(arr, low, high):
        """Usar primer elemento como pivote"""
        pivote = arr[low]
        i = low + 1
        for j in range(low + 1, high + 1):
            if arr[j] <= pivote:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
        arr[low], arr[i - 1] = arr[i - 1], arr[low]
        return i - 1
    
    def particionar_medio(arr, low, high):
        """Usar elemento medio como pivote"""
        medio = (low + high) // 2
        # mover el elemento medio a la posición 'high' como pivote
        arr[medio], arr[high] = arr[high], arr[medio]

        # ejecutar la lógica de particionado inline para evitar llamadas recursivas
        pivote = arr[high]
        i = low - 1
        print(f"Particionando (medio): {arr[low:high+1]} con pivote {pivote}")
        for j in range(low, high):
            if arr[j] <= pivote:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                print(f"  Intercambio: {arr[j]} ↔ {arr[i]} → {arr}")
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        print(f"  Pivote en posición: {i + 1} → {arr}")
        return i + 1
    
    def particionar_aleatorio(arr, low, high):
        """Usar elemento aleatorio como pivote"""
        import random
        aleatorio = random.randint(low, high)
        arr[aleatorio], arr[high] = arr[high], arr[aleatorio]
        return particionar(arr, low, high)
    
    estrategias = {
        "Último elemento": particionar,
        "Primer elemento": particionar_primero,
        "Elemento medio": particionar_medio,
        "Elemento aleatorio": particionar_aleatorio
    }
    
    # Probar con arreglo ordenado (peor caso para algunas estrategias)
    arr_ordenado = list(range(10, 0, -1))
    
    for nombre, funcion in estrategias.items():
        arr = arr_ordenado.copy()
        print(f"\nEstrategia: {nombre}")
        print(f"Antes: {arr}")

        # Llamar a quicksort pasando la función de partición como argumento
        quicksort(arr, partition_func=funcion)
        print(f"Después: {arr}")

def casos_especiales():
    """
    Casos especiales y consideraciones importantes
    """
    print("\n" + "="*60)
    print("CASOS ESPECIALES Y CONSIDERACIONES")
    print("="*60)
    
    casos = [
        ("Arreglo vacío", []),
        ("Un elemento", [42]),
        ("Dos elementos", [2, 1]),
        ("Elementos iguales", [5, 5, 5, 5]),
        ("Ya ordenado", [1, 2, 3, 4, 5])
    ]
    
    for descripcion, arr in casos:
        print(f"\n{descripcion}: {arr}")
        resultado = quicksort_simple(arr)
        print(f"Ordenado: {resultado}")

# Ejecutar demostraciones y análisis
if __name__ == "__main__":
    # Demostración del algoritmo
    demostrar_quicksort()
    
    # Análisis de complejidad
    analizar_complejidad()
    
    # Pruebas de rendimiento
    prueba_rendimiento()
    
    # Comparación de estrategias de pivote
    comparar_particiones()
    
    # Casos especiales
    casos_especiales()
    
    print("\n" + "="*60)
    print("RESUMEN EJECUTIVO - QUICK SORT")
    print("="*60)
    print("""
• ESTRATEGIA: Divide y vencerás con particionamiento
• COMPLEJIDAD:
  - Caso promedio: O(n log n)
  - Mejor caso: O(n log n)  
  - Peor caso: O(n²) (pivote siempre mínimo/máximo)
  - Espacio: O(log n) para la pila de recursión

• VENTAJAS:
  - Muy rápido en práctica (constantes pequeñas)
  - Ordenamiento in-place
  - Cache-friendly en implementaciones optimizadas

• DESVENTAJAS:
  - No estable (puede cambiar orden de elementos iguales)
  - Peor caso O(n²) sin estrategias de pivote adecuadas

• OPTIMIZACIONES:
  - Pivote aleatorio o mediana de tres
  - Insertion Sort para subarreglos pequeños
  - Iterativo para evitar desbordamiento de pila
    """)
    
   


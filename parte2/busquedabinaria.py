def busqueda_binaria(arr, objetivo):
    """
    Implementación iterativa de Búsqueda Binaria
    Args:
        arr: Arreglo ordenado de elementos
        objetivo: Elemento a buscar
    Returns:
        Índice del elemento si se encuentra, -1 si no existe
    """
    izquierda, derecha = 0, len(arr) - 1
    
    print(f"Buscando {objetivo} en {arr}")
    
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        print(f"  Rango [{izquierda}, {derecha}], Medio: {medio}, Valor: {arr[medio]}")
        
        if arr[medio] == objetivo:
            print(f"  ¡Encontrado en índice {medio}!")
            return medio
        elif arr[medio] < objetivo:
            print(f"  {arr[medio]} < {objetivo}, buscar en mitad derecha")
            izquierda = medio + 1
        else:
            print(f"  {arr[medio]} > {objetivo}, buscar en mitad izquierda")
            derecha = medio - 1
    
    print(f"  {objetivo} no encontrado en el arreglo")
    return -1


def busqueda_binaria_recursiva(arr, objetivo, izquierda=0, derecha=None):
    """
    Implementación recursiva de Búsqueda Binaria
    Args:
        arr: Arreglo ordenado
        objetivo: Elemento a buscar
        izquierda: Límite izquierdo del subarreglo
        derecha: Límite derecho del subarreglo
    Returns:
        Índice del elemento si se encuentra, -1 si no existe
    """
    if derecha is None:
        derecha = len(arr) - 1
    
    # Caso base: elemento no encontrado
    if izquierda > derecha:
        return -1
    
    medio = (izquierda + derecha) // 2
    
    # Elemento encontrado
    if arr[medio] == objetivo:
        return medio
    # Buscar en la mitad derecha
    elif arr[medio] < objetivo:
        return busqueda_binaria_recursiva(arr, objetivo, medio + 1, derecha)
    # Buscar en la mitad izquierda
    else:
        return busqueda_binaria_recursiva(arr, objetivo, izquierda, medio - 1)


def demostrar_busqueda_binaria():
    """
    Demostración del funcionamiento de Búsqueda Binaria
    """
    print("=== DEMOSTRACIÓN BÚSQUEDA BINARIA ===\n")
    
    # Arreglo ordenado para pruebas
    arr = [2, 5, 8, 12, 16, 23, 38, 45, 56, 72, 91]
    objetivos = [23, 2, 91, 50, 16]
    
    print(f"Arreglo ordenado: {arr}\n")
    
    for objetivo in objetivos:
        print(f"--- Buscando {objetivo} ---")
        resultado = busqueda_binaria(arr.copy(), objetivo)
        print(f"Resultado: Índice {resultado}\n")


def analizar_complejidad():
    """
    Análisis detallado de complejidad usando el Método Maestro
    """
    print("\n" + "="*60)
    print("ANÁLISIS DE COMPLEJIDAD - MÉTODO MAESTRO")
    print("="*60)
    
    print("\nPara la versión RECURSIVA:")
    print("T(n) = T(n/2) + O(1)")
    
    print("\nPaso 1: Identificar parámetros")
    print("• a = 1 (número de subproblemas)")
    print("• b = 2 (factor de división)")
    print("• f(n) = O(1) (costo de las operaciones en cada llamada)\n")
    
    print("Paso 2: Calcular n^(log_b a)")
    print("log_b a = log₂ 1 = 0")
    print("n^(log_b a) = n⁰ = 1\n")
    
    print("Paso 3: Comparar f(n) con n^(log_b a)")
    print("f(n) = O(1)")
    print("n^(log_b a) = 1")
    print("∴ f(n) = Θ(n^(log_b a))\n")
    
    print("Paso 4: Aplicar Caso 2 del Método Maestro")
    print("Cuando f(n) = Θ(n^(log_b a))")
    print("Solución: T(n) = Θ(n^(log_b a) × log n)")
    print("T(n) = Θ(1 × log n) = Θ(log n)\n")
    
    print("RESULTADO FINAL:")
    print("Complejidad temporal: O(log n)")
    print("Complejidad espacial (recursiva): O(log n)")
    print("Complejidad espacial (iterativa): O(1)\n")
    
    print("Verificación con árbol de recursión:")
    print("• Cada llamada reduce el problema a la mitad")
    print("• Número máximo de llamadas: log₂n")
    print("• Trabajo por llamada: O(1)")
    print("• Total: O(1) × O(log n) = O(log n)")


def comparar_metodos_busqueda():
    """
    Comparación de eficiencia entre Búsqueda Binaria y Búsqueda Lineal
    """
    import time
    import random
    
    print("\n" + "="*60)
    print("COMPARACIÓN DE MÉTODOS DE BÚSQUEDA")
    print("="*60)
    
    # Generar arreglo grande ordenado
    tamaño = 1000000
    arr = sorted(random.sample(range(tamaño * 10), tamaño))
    
    # Seleccionar objetivos de búsqueda
    objetivos = [arr[0], arr[tamaño//2], arr[-1], tamaño * 20]
    
    print(f"Arreglo de {tamaño:,} elementos ordenados\n")
    
    # Búsqueda Lineal
    def busqueda_lineal(arr, objetivo):
        for i in range(len(arr)):
            if arr[i] == objetivo:
                return i
        return -1
    
    print("Búsqueda Lineal vs Búsqueda Binaria:")
    print("-" * 50)
    
    for objetivo in objetivos:
        print(f"\nBuscando {objetivo}:")
        
        # Medir tiempo búsqueda lineal
        inicio = time.time()
        resultado_lineal = busqueda_lineal(arr, objetivo)
        tiempo_lineal = time.time() - inicio
        
        # Medir tiempo búsqueda binaria
        inicio = time.time()
        resultado_binaria = busqueda_binaria_optimizada(arr, objetivo)
        tiempo_binaria = time.time() - inicio
        
        print(f"  Lineal:   {tiempo_lineal:.6f}s - Índice {resultado_lineal}")
        print(f"  Binaria:  {tiempo_binaria:.6f}s - Índice {resultado_binaria}")
        print(f"  Mejora:   {tiempo_lineal/tiempo_binaria:.1f}x más rápido")


def busqueda_binaria_optimizada(arr, objetivo):
    """
    Versión optimizada sin prints para pruebas de rendimiento
    """
    izquierda, derecha = 0, len(arr) - 1
    
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        
        if arr[medio] == objetivo:
            return medio
        elif arr[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    
    return -1


def casos_especiales():
    """
    Casos especiales y consideraciones importantes
    """
    print("\n" + "="*60)
    print("CASOS ESPECIALES Y CONSIDERACIONES")
    print("="*60)
    
    print("\n1. Arreglo vacío:")
    arr_vacio = []
    resultado = busqueda_binaria(arr_vacio, 5)
    print(f"   Buscar 5 en []: {resultado}")
    
    print("\n2. Un solo elemento:")
    arr_unico = [42]
    resultado = busqueda_binaria(arr_unico, 42)
    print(f"   Buscar 42 en [42]: {resultado}")
    
    print("\n3. Elementos duplicados:")
    arr_duplicado = [1, 2, 2, 2, 3, 4, 5]
    resultado = busqueda_binaria(arr_duplicado, 2)
    print(f"   Buscar 2 en [1, 2, 2, 2, 3, 4, 5]: {resultado}")
    print("   Nota: Puede devolver cualquier ocurrencia del elemento duplicado")
    
    print("\n4. Límites del arreglo:")
    arr_limites = [10, 20, 30, 40, 50]
    print(f"   Primer elemento: {busqueda_binaria(arr_limites, 10)}")
    print(f"   Último elemento: {busqueda_binaria(arr_limites, 50)}")
    print(f"   No existe: {busqueda_binaria(arr_limites, 25)}")


# Ejecutar demostraciones y análisis
if __name__ == "__main__":
    # Demostración del algoritmo
    demostrar_busqueda_binaria()
    
    # Análisis de complejidad
    analizar_complejidad()
    
    # Casos especiales
    casos_especiales()
    
    # Comparación de métodos (comentado para evitar ejecución larga)
    # comparar_metodos_busqueda()
    
    print("\n" + "="*60)
    print("RESUMEN EJECUTIVO")
    print("="*60)
    print("""
• CONDICIONES: Arreglo debe estar previamente ordenado
• COMPLEJIDAD: O(log n) temporal, O(1) espacial (iterativa)
• VENTAJAS: 
  - Extremadamente eficiente para arreglos grandes
  - Tiempo de ejecución predecible
  - Implementación simple
• LIMITACIONES:
  - Requiere arreglo ordenado
  - No óptimo para arreglos pequeños
  - Overhead de mantenimiento del orden
• APLICACIONES:
  - Bases de datos indexadas
  - Sistemas de archivos
  - Tablas de símbolos en compiladores
  - Algoritmos de divide y vencerás
    """)
    
    
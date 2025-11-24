class BuscadorPersonas:
    def __init__(self, registros):
        self.registros = registros  # 1,000 registros de personas
    
    def busqueda_recursiva(self, condicion, inicio=0, fin=None):
        """
        Algoritmo recursivo que divide los registros en dos mitades iguales
        """
        if fin is None:
            fin = len(self.registros) - 1
        
        # Caso base: subconjunto vacío o de un elemento
        if inicio > fin:
            return []
        if inicio == fin:
            return [self.registros[inicio]] if condicion(self.registros[inicio]) else []
        
        # DIVIDIR: Partición en dos mitades iguales
        medio = (inicio + fin) // 2
        
        # CONQUISTAR: Búsqueda recursiva en ambas mitades
        resultados_izquierda = self.busqueda_recursiva(condicion, inicio, medio)
        resultados_derecha = self.busqueda_recursiva(condicion, medio + 1, fin)
        
        # COMBINAR: Unión de resultados - O(n)
        return resultados_izquierda + resultados_derecha
    
    # CONDICIONES ESPECÍFICAS DE BÚSQUEDA
    def comienza_con_letra(self, letra):
        """Búsqueda por letra inicial del nombre"""
        def condicion(persona):
            return persona.nombre.upper().startswith(letra.upper())
        return condicion
    
    def nacido_antes_de(self, fecha_limite):
        """Búsqueda por fecha de nacimiento"""
        def condicion(persona):
            return persona.fecha_nacimiento < fecha_limite
        return condicion
    
    def edad_entre(self, edad_min, edad_max):
        """Búsqueda por rango de edad"""
        def condicion(persona):
            return edad_min <= persona.edad <= edad_max
        return condicion
class Persona:
    def __init__(self, id, nombre, fecha_nacimiento, edad):
        self.id = id
        self.nombre = nombre
        self.fecha_nacimiento = fecha_nacimiento
        self.edad = edad
    
    def __repr__(self):
        return f"Persona({self.id}, '{self.nombre}', {self.edad} años)"
    
if __name__ == "__main__":
    import random
    from datetime import datetime, timedelta

    # Generar datos de prueba
    nombres = ["Ana", "Luis", "Carlos", "Marta", "Alberto", "Sofía", "Andrés", "Lucía", "Pedro", "Alicia"]
    registros = []
    for i in range(1000):
        nombre = random.choice(nombres) + f" {random.choice(['García', 'Pérez', 'López', 'Martínez'])}"
        fecha_nacimiento = datetime.now() - timedelta(days=random.randint(18*365, 70*365))
        edad = (datetime.now() - fecha_nacimiento).days // 365
        registros.append(Persona(i, nombre, fecha_nacimiento.date(), edad))
    
    buscador = BuscadorPersonas(registros)
    
    # Ejemplo de búsqueda: Nombres que comienzan con 'A'
    resultados_letra = buscador.busqueda_recursiva(buscador.comienza_con_letra('A'))
    print(f"Personas cuyos nombres comienzan con 'A': {resultados_letra}\n")
    
    # Ejemplo de búsqueda: Nacidos antes del 1 de enero de 1980
    resultados_fecha = buscador.busqueda_recursiva(buscador.nacido_antes_de(datetime(1980, 1, 1).date()))
    print(f"Personas nacidas antes del 1 de enero de 1980: {resultados_fecha}\n")
    
    # Ejemplo de búsqueda: Edad entre 30 y 40 años
    resultados_edad = buscador.busqueda_recursiva(buscador.edad_entre(30, 40))
    print(f"Personas con edad entre 30 y 40 años: {resultados_edad}\n")         


"""1. Diseño de Algoritmo
¿Cuál sería el tiempo de ejecución de este algoritmo, dependiendo de cómo se realice la búsqueda en la base de datos? 
Tiempo de ejecución:
Cada comparación: O(1) - operación constante
Total: Θ(n log n) = Θ(1000 × 10) = Θ(10,000) operaciones
Tiempo estimado: < 1 milisegundo en hardware moderno"""

""""2. Formulación de la Recurrencia
 T(n) = 2T(n/2) + O(n)"""
 
 
"""3 Aplicación del Método Maestro
Impacto de la Complejidad en el Rendimiento del Algoritmo
Análisis para Diferentes Tamaños de la Tabla Personas
Comportamiento Actual con 1,000 Registros
Complejidad: Θ(n log n) = Θ(1,000 × 10) = Θ(10,000 operaciones)

Rendimiento: Excelente
Tiempo de ejecución: < 1 milisegundo
Eficiencia: Óptima para aplicaciones en tiempo real
Recursos: Uso mínimo de CPU y memoria

Comparación crítica:
•	nlog⁡ba=n1=nnlogba=n1=n
•	f(n)=O(n)=Θ(nlog⁡ba)f(n)=O(n)=Θ(nlogba)
•	Caso 2 del Método Maestro aplica
La complejidad Θ(n log n) garantiza un balance óptimo entre eficiencia y flexibilidad para el algoritmo de búsqueda.

"""
from typing import List, Tuple

def ingresar_calificaciones() -> Tuple[List[str], List[float]]:
    """
    Capa Input: Solicita al usuario el ingreso iterativo de materias y calificaciones.
    Valida estrictamente que las notas sean numéricas y estén en el rango de 0 a 10.
    """
    materias: List[str] = []
    calificaciones: List[float] = []
    
    while True:
        materia: str = input("\nIngrese el nombre de la materia: ").strip()
        if not materia:
            print("Error: El nombre de la materia no puede estar vacío.")
            continue
            
        while True:
            try:
                nota: float = float(input(f"Ingrese la calificación para '{materia}' (0-10): "))
                if 0.0 <= nota <= 10.0:
                    break
                else:
                    print("Error: La calificación debe estar entre 0 y 10.")
            except ValueError:
                print("Error de tipo: Por favor, ingrese un número decimal válido (ej. 8.5).")
        
        materias.append(materia)
        calificaciones.append(nota)
        
        continuar: str = input("¿Desea ingresar otra materia? (s/n): ").strip().lower()
        if continuar != 's':
            break
            
    return materias, calificaciones

def calcular_promedio(calificaciones: List[float]) -> float:
    """Capa Process: Calcula la media aritmética del arreglo."""
    return sum(calificaciones) / len(calificaciones)

def determinar_estado(calificaciones: List[float], umbral: float = 5.0) -> Tuple[List[int], List[int]]:
    """Capa Process: Segmenta los índices basados en la regla de negocio del umbral."""
    indices_aprobados: List[int] = []
    indices_reprobados: List[int] = []
    
    for i, nota in enumerate(calificaciones):
        if nota >= umbral:
            indices_aprobados.append(i)
        else:
            indices_reprobados.append(i)
            
    return indices_aprobados, indices_reprobados

def encontrar_extremos(calificaciones: List[float]) -> Tuple[int, int]:
    """Capa Process: Localiza posicionalmente los valores atípicos (máximo y mínimo)."""
    indice_mas_alta: int = calificaciones.index(max(calificaciones))
    indice_mas_baja: int = calificaciones.index(min(calificaciones))
    return indice_mas_alta, indice_mas_baja

def main() -> None:
    """Capa Output: Orquestador central del flujo del programa."""
    print("="*55)
    print(" SISTEMA DE CALIFICACIONES ESCOLARES (Entorno Local) ")
    print("="*55)
    
    materias, calificaciones = ingresar_calificaciones()
    
    if len(materias) == 0:
        print("\nAlerta: No se registraron materias. Finalizando ejecución.")
        return
        
    promedio: float = calcular_promedio(calificaciones)
    idx_aprobadas, idx_reprobadas = determinar_estado(calificaciones)
    idx_max, idx_min = encontrar_extremos(calificaciones)
    
    print("\n" + "="*55)
    print("                    RESUMEN FINAL                    ")
    print("="*55)
    
    print("\n[DESGLOSE DE MATERIAS]")
    for i in range(len(materias)):
        print(f"  - {materias[i]:<25}: {calificaciones[i]:.2f}")
        
    print(f"\n[MÉTRICAS GLOBALES]")
    print(f"  > Promedio General: {promedio:.2f}")
    
    nombres_aprobadas: List[str] = [materias[i] for i in idx_aprobadas]
    nombres_reprobadas: List[str] = [materias[i] for i in idx_reprobadas]
    
    print(f"  > Materias Aprobadas ({len(nombres_aprobadas)}): {', '.join(nombres_aprobadas) if nombres_aprobadas else 'Ninguna'}")
    print(f"  > Materias Reprobadas ({len(nombres_reprobadas)}): {', '.join(nombres_reprobadas) if nombres_reprobadas else 'Ninguna'}")
    
    print(f"\n[RENDIMIENTO EXTREMO]")
    print(f"  > Mejor calificación : {materias[idx_max]} ({calificaciones[idx_max]:.2f})")
    print(f"  > Peor calificación  : {materias[idx_min]} ({calificaciones[idx_min]:.2f})")
    
    print("\n" + "="*55)

if __name__ == "__main__":
    main()
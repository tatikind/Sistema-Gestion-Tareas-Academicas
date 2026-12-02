"""
Sistema de Gestión y Seguimiento de Tareas Académicas
Prototipo demostrativo de paradigmas funcional, lógico y multiparadigma.
Requiere Python 3.10 o superior. No necesita librerías externas.
"""
from dataclasses import dataclass
from datetime import date, datetime
from typing import Iterable

ESTADOS = {"pendiente", "en progreso", "completada"}

@dataclass
class Tarea:
    titulo: str
    curso: str
    fecha_limite: date
    estado: str = "pendiente"

    def __post_init__(self):
        if not self.titulo.strip() or not self.curso.strip():
            raise ValueError("El título y el curso son obligatorios.")
        if self.estado not in ESTADOS:
            raise ValueError(f"Estado inválido. Use: {', '.join(sorted(ESTADOS))}")

# PARADIGMA FUNCIONAL: funciones puras que no alteran la tarea recibida.
def dias_restantes(tarea: Tarea, hoy: date) -> int:
    return (tarea.fecha_limite - hoy).days

def prioridad(tarea: Tarea, hoy: date) -> str:
    if tarea.estado == "completada":
        return "sin prioridad"
    dias = dias_restantes(tarea, hoy)
    if dias < 0 or dias <= 2:
        return "alta"
    if dias <= 7:
        return "media"
    return "baja"

def filtrar_por_estado(tareas: Iterable[Tarea], estado: str) -> list[Tarea]:
    return [t for t in tareas if t.estado == estado]

def ordenar_por_fecha(tareas: Iterable[Tarea]) -> list[Tarea]:
    return sorted(tareas, key=lambda t: t.fecha_limite)

def resumen(tareas: Iterable[Tarea]) -> dict[str, int]:
    items = list(tareas)
    return {estado: sum(t.estado == estado for t in items) for estado in sorted(ESTADOS)}

# PARADIGMA LÓGICO: hechos + reglas declarativas expresadas como predicados.
def esta_vencida(tarea: Tarea, hoy: date) -> bool:
    return tarea.estado != "completada" and dias_restantes(tarea, hoy) < 0

def requiere_atencion(tarea: Tarea, hoy: date) -> bool:
    return tarea.estado != "completada" and dias_restantes(tarea, hoy) <= 2

def inferir_alertas(tareas: Iterable[Tarea], hoy: date) -> list[str]:
    conclusiones = []
    for tarea in tareas:
        if esta_vencida(tarea, hoy):
            conclusiones.append(f"VENCIDA: {tarea.titulo} ({tarea.curso})")
        elif requiere_atencion(tarea, hoy):
            conclusiones.append(f"PRÓXIMA: {tarea.titulo} ({tarea.curso})")
    return conclusiones

# PARADIGMA MULTIPARADIGMA: clase que coordina datos, funciones y reglas.
class GestorTareas:
    def __init__(self):
        self.tareas: list[Tarea] = []

    def agregar(self, tarea: Tarea) -> None:
        self.tareas.append(tarea)

    def cambiar_estado(self, indice: int, nuevo_estado: str) -> None:
        if nuevo_estado not in ESTADOS:
            raise ValueError("Estado no reconocido.")
        self.tareas[indice].estado = nuevo_estado

    def mostrar_reporte(self, hoy: date) -> None:
        print("\n=== REPORTE DE TAREAS ===")
        for tarea in ordenar_por_fecha(self.tareas):
            print(f"- {tarea.titulo} | {tarea.curso} | {tarea.fecha_limite} "
                  f"| {tarea.estado} | prioridad: {prioridad(tarea, hoy)}")
        print("\nResumen:", resumen(self.tareas))
        alertas = inferir_alertas(self.tareas, hoy)
        print("\nAlertas:")
        print("\n".join(alertas) if alertas else "No hay alertas.")

def cargar_datos_demo() -> GestorTareas:
    gestor = GestorTareas()
    gestor.agregar(Tarea("Informe de laboratorio", "Programación", date(2026, 12, 4)))
    gestor.agregar(Tarea("Exposición grupal", "Comunicación", date(2026, 12, 8), "en progreso"))
    gestor.agregar(Tarea("Práctica calificada", "Matemática", date(2026, 12, 1)))
    gestor.agregar(Tarea("Lectura semanal", "Ética", date(2026, 12, 15), "completada"))
    return gestor

def main():
    gestor = cargar_datos_demo()
    hoy = date.today()
    gestor.mostrar_reporte(hoy)

if __name__ == "__main__":
    main()

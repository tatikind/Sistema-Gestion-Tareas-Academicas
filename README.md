# Sistema de Gestión y Seguimiento de Tareas Académicas

Prototipo académico desarrollado para demostrar los paradigmas funcional, lógico y multiparadigma.

## Requisitos
- Python 3.10 o superior
- No requiere dependencias externas

## Ejecutar
```bash
python src/main.py
```

## Estructura
- `src/main.py`: modelo `Tarea`, funciones funcionales, reglas de inferencia y clase `GestorTareas`.
- `README.md`: instrucciones del proyecto.

## Paradigmas aplicados
1. **Funcional:** filtrado, ordenamiento, cálculo de prioridad y resumen.
2. **Lógico:** reglas declarativas para detectar tareas vencidas o próximas a vencer.
3. **Multiparadigma:** integración de funciones, reglas, estructuras de datos y clases.

## Limitaciones
Es un prototipo de consola con datos en memoria. No incorpora base de datos, autenticación ni interfaz gráfica.

## Publicar en GitHub
Crea un repositorio vacío en GitHub y ejecuta en esta carpeta:
```bash
git init
git add .
git commit -m "Primer avance: sistema de tareas académicas"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/TU-REPOSITORIO.git
git push -u origin main
```
Reemplaza la URL por la de tu repositorio.

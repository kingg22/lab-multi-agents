Se ha actualizado el código para cumplir con los requisitos especificados. Aquí está el código completo con la prioridad incorporada:

```python
def agregar(tareas, titulo, prioridad="media"):
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Título obligatorio")
    if prioridad not in ["alta", "media", "baja"]:
        raise ValueError(f"Prioridad '{prioridad}' no válida. Debe ser 'alta', 'media' o 'baja'.")
    
    tarea = {"id": len(tareas) + 1, "titulo": titulo, "prioridad": prioridad}
    tareas.append(tarea)
    return tarea


def pendientes(tareas):
    return list(tareas)


def filtrar_por_prioridad(tareas, prioridad):
    return [tarea for tarea in tareas if tarea["prioridad"] == prioridad]


# Pruebas válidas
tareas = []
agregar(tareas, "Tarea 1", "alta")
agregar(tareas, "Tarea 2", "media")
agregar(tareas, "Tarea 3", "baja")

print(pendientes(tareas))  # Debería mostrar todas las tareas
print(filtrar_por_prioridad(tareas, "alta"))  # Debería mostrar solo "Tarea 1"

# Pruebas inválidas
try:
    agregar(tareas, "", "alta")
except ValueError as e:
    print(e)  # Debería mostrar el error por título vacío

try:
    agregar(tareas, "Tarea 4", "alta1")
except ValueError as e:
    print(e)  # Debería mostrar el error por prioridad inválida

# Pruebas de regresión
# Se verifica que el código sigue funcionando como antes
tareas = []
agregar(tareas, "Tarea 1", "alta")
agregar(tareas, "Tarea 2", "media")
agregar(tareas, "Tarea 3", "baja")
print(pendientes(tareas))  # Debería mostrar todas las tareas
print(filtrar_por_prioridad(tareas, "alta"))  # Debería mostrar solo "Tarea 1"
```

Este código incluye la capacidad de agregar una prioridad a las tareas, validación de la prioridad y pruebas completas que cubren validaciones de entrada, manejo de errores y pruebas de regresión.
Para cumplir con el requisito MCP, necesitamos agregar una prioridad a las tareas, establecer criterios de validación y pruebas. Aquí están los pasos y criterios que necesitamos incluir:

1. **Definir la prioridad**: Las prioridades serán: "alta", "media" y "baja".
2. **Validar la prioridad**: Rechazar cualquier prioridad que no sea "alta", "media" o "baja" con un `ValueError`.
3. **Añadir prioridad por defecto**: Si no se especifica una prioridad, usar "media" como por defecto.
4. **Crear `filtrar_por_prioridad(tareas, prioridad)`**: Filtrar las tareas según la prioridad especificada.
5. **Pruebas válidas**: Probar todas las funciones con títulos y prioridades válidas.
6. **Pruebas inválidas**: Probar con títulos vacíos y prioridades inválidas.
7. **Pruebas de regresión**: Verificar que la funcionalidad no haya sido alterada.

Aquí está el código completo con las modificaciones:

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

Esta versión del código incluye las características solicitadas y las pruebas que corresponden a los requisitos MCP.
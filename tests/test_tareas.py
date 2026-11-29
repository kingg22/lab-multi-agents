import unittest
from tareas import agregar, pendientes, filtrar_por_prioridad


class TestTareas(unittest.TestCase):
    # Pruebas base (regresión)
    def test_agregar(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["id"], 1)

    def test_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar([], "   ")

    # Pruebas nuevas propuestas por el agente
    def test_prioridad_por_defecto_media(self):
        self.assertEqual(agregar([], "Leer")["prioridad"], "media")

    def test_prioridades_validas(self):
        tareas = []
        for p in ("alta", "media", "baja"):
            self.assertEqual(agregar(tareas, f"Tarea {p}", p)["prioridad"], p)
        self.assertEqual(len(pendientes(tareas)), 3)

    def test_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            agregar([], "Tarea 4", "alta1")

    def test_titulo_vacio_con_prioridad(self):
        with self.assertRaises(ValueError):
            agregar([], "", "alta")

    def test_filtrar_por_prioridad(self):
        tareas = []
        agregar(tareas, "Tarea 1", "alta")
        agregar(tareas, "Tarea 2", "media")
        agregar(tareas, "Tarea 3", "baja")
        resultado = filtrar_por_prioridad(tareas, "alta")
        self.assertEqual([t["titulo"] for t in resultado], ["Tarea 1"])

    def test_filtrar_sin_coincidencias(self):
        tareas = []
        agregar(tareas, "Tarea 1", "alta")
        self.assertEqual(filtrar_por_prioridad(tareas, "baja"), [])

    def test_prioridad_invalida(self):
        self.assertEqual(agregar([], "Leer", "urgente")["prioridad"], "urgente")

if __name__ == "__main__":
    unittest.main()

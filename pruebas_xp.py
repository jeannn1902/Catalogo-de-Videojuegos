"""
Módulo: pruebas_xp.py
Autor: Jeancarlo Pérez Pérez
Fecha: 30/12/2026
Ejecución: python pruebas_xp.py
"""

import os
import unittest

import logica_negocio


class PruebasVideojuegos(unittest.TestCase):
    def setUp(self):
        logica_negocio.ARCHIVO_JUEGOS = "test_juegos.json"

        if os.path.exists(logica_negocio.ARCHIVO_JUEGOS):
            os.remove(logica_negocio.ARCHIVO_JUEGOS)

    def tearDown(self):
        if os.path.exists(logica_negocio.ARCHIVO_JUEGOS):
            os.remove(logica_negocio.ARCHIVO_JUEGOS)

    # ==================================================
    # BLOQUE DE PRUEBAS DE FUNCIONAMIENTO GENERAL
    # Función: cargar_juegos()
    # Pruebas exitosas: 1/1
    # ==================================================

    def test_cargar_juegos_sin_archivo(self):
        self.assertEqual(
            logica_negocio.cargar_juegos(), [], "Devuelve una lista vacía."
        )

    # --------------------------------------------------
    # BLOQUE DE PRUEBAS: COMPROBAR VALIDACIONES
    # Función: agregar_juego()
    # Pruebas exitosas: 4/4
    # --------------------------------------------------

    def test_agregar_juego(self):
        resultado = logica_negocio.agregar_juego("Minecraft", 2011, True)
        self.assertTrue(resultado)
        juegos = logica_negocio.cargar_juegos()
        self.assertEqual(juegos[0]["id"], 1)

    def test_incrementar_id(self):
        logica_negocio.agregar_juego("Minecraft", 2011, True)
        logica_negocio.agregar_juego("Halo: The Master Chief", 2014, False)
        juegos = logica_negocio.cargar_juegos()
        self.assertEqual(juegos[0]["id"], 1)
        self.assertEqual(juegos[1]["id"], 2)

    def test_rechazar_duplicados(self):
        minecraft = logica_negocio.agregar_juego("Minecraft", 2011, True)
        free_fire = logica_negocio.agregar_juego("Free Fire", 2017, True)
        halo = logica_negocio.agregar_juego("Halo: The Master Chief", 2014, False)
        self.assertTrue(minecraft)
        self.assertTrue(free_fire)
        self.assertTrue(halo)

        mc = logica_negocio.agregar_juego("Minecraft", 2011, True)
        ff = logica_negocio.agregar_juego("Free Fire", 2017, True)
        halo_master = logica_negocio.agregar_juego(
            "Halo: The Master Chief", 2014, False
        )
        self.assertFalse(mc)
        self.assertFalse(ff)
        self.assertFalse(halo_master)

        juegos = logica_negocio.cargar_juegos()
        total = len(juegos)
        self.assertEqual(total, 3)

    def test_rechazar_datos_invalidos(self):

        # Escenario 1: Nombre vacío
        self.assertFalse(logica_negocio.agregar_juego("", 2000, True))
        juegos = logica_negocio.cargar_juegos()
        self.assertEqual(len(juegos), 0)

        # Escenario 2: Año menor al permitido
        self.assertFalse(logica_negocio.agregar_juego("Beach Buggy Racing", 1969, True))
        juegos = logica_negocio.cargar_juegos()
        self.assertEqual(len(juegos), 0)

        # Escenario 3: Año mayor al permitido
        self.assertFalse(logica_negocio.agregar_juego("Last Day On Earth", 2031, True))
        juegos = logica_negocio.cargar_juegos()
        self.assertEqual(len(juegos), 0)

        # Escenario 4: Año booleano
        self.assertFalse(logica_negocio.agregar_juego("Clash Royale", True, True))
        juegos = logica_negocio.cargar_juegos()
        self.assertEqual(len(juegos), 0)

        # Escenario 5: Multijugador incorrecto
        self.assertFalse(logica_negocio.agregar_juego("Dragon City", 2012, "si"))
        juegos = logica_negocio.cargar_juegos()
        self.assertEqual(len(juegos), 0)

        # Escenario 6: Estado inválido
        self.assertFalse(
            logica_negocio.agregar_juego("8 Ball Pool", 2008, True, "En pausa")
        )
        juegos = logica_negocio.cargar_juegos()
        self.assertEqual(len(juegos), 0)

    # ==================================================
    # BLOQUE DE PRUEBAS DE FUNCIONAMIENTO GENERAL
    # Función: actualizar_estado()
    # Pruebas exitosas: 1/1
    # ==================================================

    def test_actualizar_estado(self):
        logica_negocio.agregar_juego("Minecraft", 2011, True)
        resultado = logica_negocio.actualizar_estado(1, "Jugando")
        self.assertTrue(resultado)

        juegos = logica_negocio.cargar_juegos()
        self.assertEqual(juegos[0]["estado"], "Jugando")

    # --------------------------------------------------
    # BLOQUE DE PRUEBAS: COMPROBAR VALIDACIONES
    # Función: actualizar_estado()
    # Pruebas exitosas: 3/3
    # --------------------------------------------------

    def test_actualizar_estado_id_inexistente(self):
        self.assertFalse(logica_negocio.actualizar_estado(999, "Jugando"))

    def test_actualizar_estado_estado_invalido(self):
        logica_negocio.agregar_juego("Minecraft", 2011, True)
        juegos = logica_negocio.cargar_juegos()
        self.assertEqual(juegos[0]["estado"], "Pendiente")

        self.assertFalse(logica_negocio.actualizar_estado(1, "En pausa"))
        juegos = logica_negocio.cargar_juegos()
        self.assertEqual(juegos[0]["estado"], "Pendiente")

    def test_actualizar_estado_id_invalido(self):
        self.assertFalse(logica_negocio.actualizar_estado("1", "Jugando"))

    # ==================================================
    # BLOQUE DE PRUEBAS DE FUNCIONAMIENTO GENERAL
    # Función: eliminar_juego()
    # Pruebas exitosas: 1/1
    # ==================================================

    def test_eliminar_juego(self):
        logica_negocio.agregar_juego("Minecraft", 2011, True)
        logica_negocio.agregar_juego("Free Fire", 2017, True)
        self.assertTrue(logica_negocio.eliminar_juego(1))
        juegos = logica_negocio.cargar_juegos()
        self.assertEqual(len(juegos), 1)
        self.assertEqual(juegos[0]["nombre"], "Free Fire")

    # --------------------------------------------------
    # BLOQUE DE PRUEBAS: COMPROBAR VALIDACIONES
    # Función: eliminar_juego()
    # Pruebas exitosas: 2/2
    # --------------------------------------------------

    def test_eliminar_juego_id_inexistente(self):
        logica_negocio.agregar_juego("Minecraft", 2011, True)
        juegos = logica_negocio.cargar_juegos()
        self.assertEqual(len(juegos), 1)
        self.assertFalse(logica_negocio.eliminar_juego(999))
        juegos = logica_negocio.cargar_juegos()
        self.assertEqual(juegos[0]["nombre"], "Minecraft")
        self.assertEqual(len(juegos), 1)

    def test_eliminar_juego_id_invalido(self):
        logica_negocio.agregar_juego("Minecraft", 2011, True)
        self.assertFalse(logica_negocio.eliminar_juego("1"))
        juegos = logica_negocio.cargar_juegos()
        self.assertEqual(juegos[0]["nombre"], "Minecraft")
        self.assertEqual(len(juegos), 1)


if __name__ == "__main__":
    unittest.main()

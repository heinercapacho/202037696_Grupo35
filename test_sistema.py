
# PRUEBAS AUTOMATICAS DEL SISTEMA

import unittest

from mapa_bme680 import buscar_registro


class TestMapaBME680(unittest.TestCase):
    """Valida la consulta de registros del sensor."""

    def test_busqueda_por_direccion(self):
        direccion, registro = buscar_registro("0x60")

        self.assertEqual(direccion, "0x60")
        self.assertIsNotNone(registro)

    def test_busqueda_por_nombre(self):
        direccion, registro = buscar_registro(
            "Configuracion_Filtro"
        )

        self.assertEqual(direccion, "0x60")
        self.assertIsNotNone(registro)

    def test_registro_inexistente(self):
        direccion, registro = buscar_registro("0x99")

        self.assertIsNone(direccion)
        self.assertIsNone(registro)


if __name__ == "__main__":
    unittest.main()

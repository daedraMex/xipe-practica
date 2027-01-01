import unittest

from practica.texto import saludar


class SaludarTest(unittest.TestCase):
    def test_saluda_por_nombre(self):
        self.assertEqual(saludar("Erika"), "Hola, Erika!")

    def test_quita_espacios(self):
        self.assertEqual(saludar("  Timmy "), "Hola, Timmy!")


if __name__ == "__main__":
    unittest.main()

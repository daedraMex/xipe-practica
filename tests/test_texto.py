import unittest

from practica.texto import contar_vocales, saludar


class SaludarTest(unittest.TestCase):
    def test_saluda_por_nombre(self):
        self.assertEqual(saludar("Erika"), "Hola, Erika!")

    def test_quita_espacios(self):
        self.assertEqual(saludar("  Timmy "), "Hola, Timmy!")


class ContarVocalesTest(unittest.TestCase):
    def test_minusculas(self):
        self.assertEqual(contar_vocales("hola mundo"), 4)

    def test_mayusculas(self):
        self.assertEqual(contar_vocales("HOLA MUNDO"), 4)

    def test_acentos(self):
        self.assertEqual(contar_vocales("canción"), 3)

    def test_dieresis(self):
        self.assertEqual(contar_vocales("pingüino"), 4)

    def test_y_no_cuenta(self):
        self.assertEqual(contar_vocales("ay yey"), 2)

    def test_texto_vacio(self):
        self.assertEqual(contar_vocales(""), 0)

    def test_sin_vocales(self):
        self.assertEqual(contar_vocales("xyz"), 0)


if __name__ == "__main__":
    unittest.main()

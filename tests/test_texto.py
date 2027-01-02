import unittest

from practica.texto import contar_vocales, quitar_acentos, saludar, titulo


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


class QuitarAcentosTest(unittest.TestCase):
    def test_quita_acentos_y_dieresis(self):
        self.assertEqual(quitar_acentos("canción pingüino"), "cancion pinguino")

    def test_mayusculas(self):
        self.assertEqual(quitar_acentos("ÁÉÍÓÚÜ"), "AEIOUU")

    def test_conserva_ene(self):
        self.assertEqual(quitar_acentos("mañana ESPAÑA"), "mañana ESPAÑA")

    def test_texto_vacio(self):
        self.assertEqual(quitar_acentos(""), "")


class TituloTest(unittest.TestCase):
    def test_palabras(self):
        self.assertEqual(titulo("hola mundo"), "Hola Mundo")

    def test_acentos_y_ene(self):
        self.assertEqual(titulo("ñandú rápido"), "Ñandú Rápido")

    def test_minusculas_el_resto(self):
        self.assertEqual(titulo("HOLA muNDO"), "Hola Mundo")

    def test_conserva_espacios_dobles(self):
        self.assertEqual(titulo("hola  mundo"), "Hola  Mundo")

    def test_texto_vacio(self):
        self.assertEqual(titulo(""), "")


if __name__ == "__main__":
    unittest.main()

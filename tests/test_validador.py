import unittest
from src.validador_de_datos import ValidadorDeDatos

class TestValidador(unittest.TestCase):

    def test_contrasena_corta(self):
        val = ValidadorDeDatos()
        self.assertFalse(val.validar_contrasena("abc"))

if __name__ == '__main__':
    unittest.main()

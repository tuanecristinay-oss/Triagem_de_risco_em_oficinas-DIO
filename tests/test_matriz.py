import unittest

from matriz import carregar, classificar


class Matriz(unittest.TestCase):
    def test_nove_combinacoes(self):
        niveis = [
            ["baixa", "baixa", "média"],
            ["baixa", "média", "alta"],
            ["média", "alta", "alta"],
        ]
        for i, linha in enumerate(niveis, start=1):
            for p, nivel in enumerate(linha, start=1):
                with self.subTest(impacto=i, probabilidade=p):
                    self.assertEqual(classificar(i, p), (i * p, nivel))

    def test_aguarda_contexto(self):
        for i, p in [(None, 3), (2, None), (None, None)]:
            self.assertEqual(classificar(i, p), (None, "pendente"))

    def test_rejeita_valores_invalidos(self):
        for valor in [True, False, "3", 0, -1, 4, 1.5, 3.0]:
            with self.subTest(valor=valor):
                with self.assertRaises(ValueError):
                    classificar(valor, 2)
                with self.assertRaises(ValueError):
                    classificar(None, valor)

    def test_cenarios_documentados(self):
        itens = carregar()
        self.assertEqual(len(itens), len({c["caso"] for c in itens}))
        self.assertTrue(all(c["motivo"].strip() for c in itens))
        self.assertTrue(any(None in (c["impacto"], c["probabilidade"]) for c in itens))

    def test_controle_reduz_probabilidade(self):
        self.assertEqual(classificar(2, 2), (4, "média"))
        self.assertEqual(classificar(2, 1), (2, "baixa"))

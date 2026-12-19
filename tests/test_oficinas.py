import sqlite3
import unittest
from unittest.mock import Mock

from app import entrar
from estudo.antes.app import entrar as antes
from estudo.cadastro import OFICINA, PARTICIPANTE, PASSE_DEMO, abrir_oficinas


class Oficinas(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sala = abrir_oficinas()
        cls.db = sala.__enter__()
        cls.addClassCleanup(sala.__exit__, None, None, None)

    def test_falha_antiga(self):
        with self.assertRaises(sqlite3.OperationalError):
            antes(self.db, OFICINA, PARTICIPANTE, PASSE_DEMO)

    def test_inscricao_valida(self):
        self.assertTrue(entrar(self.db, OFICINA, PARTICIPANTE, PASSE_DEMO))

    def test_mesmo_apelido_em_duas_oficinas(self):
        self.assertFalse(entrar(self.db, "Aquarela", PARTICIPANTE, PASSE_DEMO))
        self.assertTrue(entrar(self.db, "Aquarela", PARTICIPANTE, "outro passe"))

    def test_passe_invalido(self):
        self.assertFalse(entrar(self.db, OFICINA, PARTICIPANTE, "inválido"))

    def test_oficina_e_apelido_desconhecidos(self):
        for turma, pessoa in (("Teatro", PARTICIPANTE), (OFICINA, "Bia D'Onofre"), ("", "")):
            with self.subTest(turma=turma, pessoa=pessoa):
                self.assertFalse(entrar(self.db, turma, pessoa, PASSE_DEMO))

    def test_dois_parametros_nomeados(self):
        db = Mock()
        db.execute.return_value.fetchone.return_value = None
        entrar(db, OFICINA, PARTICIPANTE, PASSE_DEMO)
        db.execute.assert_called_once_with(
            "SELECT sal, verificador FROM inscricoes "
            "WHERE oficina = :oficina AND apelido = :apelido",
            {"oficina": OFICINA, "apelido": PARTICIPANTE},
        )

    def test_banco_local_somente_leitura(self):
        self.assertEqual(self.db.execute("PRAGMA database_list").fetchone()[2], "")
        self.assertEqual(self.db.execute("PRAGMA query_only").fetchone()[0], 1)

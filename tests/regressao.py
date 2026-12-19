"""Experimento de controle. A substituição vale só durante a segunda rodada."""
import io
import unittest
from unittest.mock import patch

from estudo.antes.app import entrar as anterior
from tests import test_oficinas as suite


def executar():
    casos = unittest.defaultTestLoader.loadTestsFromModule(suite)
    return unittest.TextTestRunner(stream=io.StringIO()).run(casos)


def main():
    atual = executar()
    if not atual.wasSuccessful():
        raise SystemExit("A versão atual falhou. Rode a suíte detalhada antes de continuar.")
    print("Login corrigido   |", atual.testsRun, "testes aprovados")
    with patch.object(suite, "entrar", anterior):
        antigo = executar()
    falhas = antigo.failures
    resumo = f"asserções que falharam = {len(falhas)} | erros = {len(antigo.errors)}"
    print("Login anterior    |", resumo)
    if not any("test_dois_parametros_nomeados" in caso.id() for caso, _ in falhas):
        raise SystemExit("A suíte não detectou a mudança na chamada ao SQLite.")
    print("Controle          | regressão detectada pelo teste dos parâmetros")
    if not executar().wasSuccessful():
        raise SystemExit("A verificação final falhou.")
    print("Verificação final | versão corrigida aprovada novamente")


if __name__ == "__main__":
    main()

"""Fotografia do problema. Usar apenas com as oficinas fictícias em memória."""
from secrets import compare_digest

from estudo.cadastro import verificador


def entrar(db, oficina, apelido, passe):
    consulta = (
        "SELECT sal, verificador FROM inscricoes WHERE oficina = '"
        + oficina + "' AND apelido = '" + apelido + "'"
    )
    linha = db.execute(consulta).fetchone()
    if linha is None:
        return False
    sal, esperado = linha
    return compare_digest(esperado, verificador(passe, sal))

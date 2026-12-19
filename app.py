"""Acesso a uma oficina de cada vez, com dois parâmetros nomeados."""
from secrets import compare_digest

from estudo.cadastro import OFICINA, PARTICIPANTE, PASSE_DEMO, abrir_oficinas, verificador


def entrar(db, oficina, apelido, passe):
    consulta = (
        "SELECT sal, verificador FROM inscricoes "
        "WHERE oficina = :oficina AND apelido = :apelido"
    )
    valores = {"oficina": oficina, "apelido": apelido}
    linha = db.execute(consulta, valores).fetchone()
    if linha is None:
        return False
    sal, esperado = linha
    return compare_digest(esperado, verificador(passe, sal))


if __name__ == "__main__":
    with abrir_oficinas() as db:
        for oficina in (OFICINA, "Aquarela"):
            aceito = entrar(db, oficina, PARTICIPANTE, PASSE_DEMO)
            print(oficina, "→", "acesso permitido" if aceito else "acesso negado")

"""Verificação com operações locais, sem conexão a servidores."""
import sqlite3

from app import entrar
from estudo.antes.app import entrar as original
from estudo.cadastro import OFICINA, PARTICIPANTE, PASSE_DEMO, abrir_oficinas


def main():
    with abrir_oficinas() as db:
        print("Oficina selecionada |", OFICINA)
        try:
            original(db, OFICINA, PARTICIPANTE, PASSE_DEMO)
        except sqlite3.OperationalError:
            print("Antes    | erro SQL ao buscar a inscrição legítima")
        else:
            raise SystemExit("A falha esperada na versão anterior não apareceu.")
        for titulo, turma, pessoa, passe, previsto in [
            ("Inscrição correta", OFICINA, PARTICIPANTE, PASSE_DEMO, True),
            ("Outra oficina", "Aquarela", PARTICIPANTE, PASSE_DEMO, False),
            ("Passe errado", OFICINA, PARTICIPANTE, "inexistente", False),
            ("Apelido ausente", OFICINA, "bia", PASSE_DEMO, False),
        ]:
            observado = entrar(db, turma, pessoa, passe)
            print(f"Depois   | {titulo:<23} {'permitido' if observado else 'negado'}")
            if observado != previsto:
                raise SystemExit("Resultado inesperado. Revise a consulta.")


if __name__ == "__main__":
    main()

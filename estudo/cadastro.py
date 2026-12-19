"""Inscrições fictícias para um portal de oficinas."""
from contextlib import contextmanager, closing
from hashlib import pbkdf2_hmac
from secrets import token_bytes
import sqlite3

OFICINA = "Gotas d'água"
PARTICIPANTE = "lia"
PASSE_DEMO = "ensaio local da oficina"


def verificador(passe, sal):
    return pbkdf2_hmac("sha256", passe.encode(), sal, 600_000)


@contextmanager
def abrir_oficinas():
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("""
            CREATE TABLE inscricoes (
                oficina TEXT NOT NULL, apelido TEXT NOT NULL,
                sal BLOB NOT NULL, verificador BLOB NOT NULL,
                PRIMARY KEY (oficina, apelido)
            )
        """)
        # O mesmo apelido tem um passe diferente em outra oficina.
        for turma, passe in [(OFICINA, PASSE_DEMO), ("Aquarela", "outro passe")]:
            sal = token_bytes(16)
            db.execute("INSERT INTO inscricoes VALUES (?, ?, ?, ?)",
                       (turma, PARTICIPANTE, sal, verificador(passe, sal)))
        db.commit()
        db.execute("PRAGMA query_only = ON")
        yield db

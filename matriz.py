"""Avaliação local de cenários já descritos. Não acessa a rede."""
import json
from pathlib import Path

BASE = Path(__file__).with_name("casos.json")


def classificar(impacto, probabilidade):
    """Retorna (pontuação, severidade). None representa contexto pendente."""
    for valor in (impacto, probabilidade):
        if valor is not None and (type(valor) is not int or valor not in (1, 2, 3)):
            raise ValueError("Use 1, 2, 3 ou null para um fator desconhecido.")
    if impacto is None or probabilidade is None:
        return None, "pendente"
    pontos = impacto * probabilidade
    if pontos <= 2:
        return pontos, "baixa"
    if pontos <= 4:
        return pontos, "média"
    return pontos, "alta"


def carregar():
    casos = json.loads(BASE.read_text(encoding="utf-8"))
    if not isinstance(casos, list) or not casos:
        raise ValueError("A lista precisa de pelo menos um cenário.")
    for item in casos:
        if not item["caso"].strip() or not item["motivo"].strip():
            raise ValueError("Cada decisão exige um caso e um motivo.")
        classificar(item["impacto"], item["probabilidade"])
    return casos


def main():
    print("Triagem | cenários didáticos")
    print(f"{'Situação':<32}{'Impacto':<10}{'Prob.':<8}{'Pontos':<9}Severidade")
    for item in carregar():
        i, p = item["impacto"], item["probabilidade"]
        pontos, nivel = classificar(i, p)
        print(f"{item['caso']:<32}{i or '?':<10}{p or '?':<8}{pontos or '-':<9}{nivel}")
    print("Uma interrogação indica que a entrevista precisa continuar.")


if __name__ == "__main__":
    main()

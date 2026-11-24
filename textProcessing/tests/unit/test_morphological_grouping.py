"""Primeiros testes de agrupamento morfológico com pytest.

Ajuste o import abaixo para o nome real do seu módulo Python.
Execute com: python -m pytest -v
"""

from tokenGrouping import join_grouped_tokens, textGroupingSentence


def token(surface: str, lemma: str, pos: str) -> dict:
    """Cria um token mínimo compatível com as funções atuais."""
    return {
        "surface": surface,
        "lemma": lemma,
        "partOfSpeech": {"raw": "", "translated": pos},
    }


def test_join_grouped_tokens_preserves_components():
    """Um verbo e seus auxiliares devem formar uma única expressão."""
    components = [
        token("食べ", "食べる", "verb"),
        token("まし", "ます", "auxiliary"),
        token("た", "た", "auxiliary"),
    ]

    result = join_grouped_tokens(components)

    assert result["surface"] == "食べました"
    assert result["Lemma"] == "食べる"  # Campo usado na implementação atual
    assert result["components"] == components



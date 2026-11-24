from tokenGrouping import join_grouped_tokens, textGroupingSentence

def token(surface: str, lemma: str, pos: str) -> dict:
    """Cria um token mínimo compatível com as funções atuais."""
    return {
        "surface": surface,
        "lemma": lemma,
        "partOfSpeech": {"raw": "", "translated": pos},
    }

def test_text_grouping_sentence_grupped_tokens():
    """Testa se a função textGroupingSentence agrupa corretamente os tokens de um verbo """
    original = [
        token("私", "私", "noun"),
        token("は", "は", "particle"),
        token("本", "本", "noun"),
        token("を", "を", "particle"),
        token("読ん", "読む", "verb"),
        token("で", "で", "particle"),
        token("、", "、", "supplementary symbol"),
        token("感想", "感想", "noun"),
        token("を", "を", "particle"),
        token("書き", "書く", "verb"),
        token("まし", "ます", "auxiliary"),
        token("た", "た", "auxiliary"),
        token("。", "。", "supplementary symbol"),
    ]

    expected = [
        token("私", "私", "noun"),
        token("は", "は", "particle"),
        token("本", "本", "noun"),
        token("を", "を", "particle"),
        token("読んで", "読む", "verb"),
        token("、", "、", "supplementary symbol"),
        token("感想", "感想", "noun"),
        token("を", "を", "particle"),
        token("書きました", "書く", "verb"),
        token("。", "。", "supplementary symbol"),
    ]

    expected = ["私","は","本","を","読んで","、","感想","を","書きました","。"]

    result = textGroupingSentence(original)
    assert isinstance(result, list)
    assert [item["surface"] for item in result] == expected
    assert result[4]["components"] == original[4:6]  # "読ん" + "で"
    assert result[8]["components"] == original[9:12]  # "書き" + "まし" + "た"
    assert result[4]["Lemma"] == "読む"
    assert result[8]["Lemma"] == "書く"
    assert "".join(item["surface"] for item in result) == "".join(
        item["surface"] for item in original
    )


def test_text_grouping_returns_entire_sentence_without_duplication():
    """Um grupo substitui seus componentes, preservando os demais tokens."""
    original = [
        token("私", "私", "noun"),
        token("は", "は", "particle"),
        token("食べ", "食べる", "verb"),
        token("まし", "ます", "auxiliary"),
        token("た", "た", "auxiliary"),
        token("。", "。", "supplementary symbol"),
    ]

    result = textGroupingSentence(original)

    assert isinstance(result, list)
    assert [item["surface"] for item in result] == ["私", "は", "食べました", "。"]
    assert result[2]["Lemma"] == "食べる"
    assert result[2]["components"] == original[2:5]
    assert "".join(item["surface"] for item in result) == "".join(
        item["surface"] for item in original
    )


import pytest

from tokenGrouping import noun_grouping


def make_token(surface, lemma, part_of_speech):
    return {
        "surface": surface,
        "lemma": lemma,
        "partOfSpeech": {
            "translated": part_of_speech
        }
    }

@pytest.mark.parametrize(
    "tokens, expected",
    [
        # Simple noun
        (
            [make_token("本", "本", "noun")],
            ["本"],
        ),

        # Noun + suffix
        (
            [
                make_token("図書", "図書", "noun"),
                make_token("館", "館", "suffix"),
            ],
            ["図書", "館"],
        ),

        # Noun + noun (compound noun)
        (
            [
                make_token("日本", "日本", "noun"),
                make_token("語", "語", "noun"),
            ],
            ["日本", "語"],
        ),

        # Noun + particle
        (
            [
                make_token("学校", "学校", "noun"),
                make_token("で", "で", "particle"),
            ],
            ["学校"],
        ),

        # Noun + noun + particle
        (
            [
                make_token("日本", "日本", "noun"),
                make_token("料理", "料理", "noun"),
                make_token("を", "を", "particle"),
            ],
            ["日本", "料理"],
        ),

        # Noun + suffix + particle
        (
            [
                make_token("図書", "図書", "noun"),
                make_token("館", "館", "suffix"),
                make_token("で", "で", "particle"),
            ],
            ["図書", "館"],
        ),

        # Noun followed by punctuation
        (
            [
                make_token("先生", "先生", "noun"),
                make_token("。", "。", "supplementary symbol"),
            ],
            ["先生"],
        ),

        # Noun + multiple suffixes
        (
            [
                make_token("研究", "研究", "noun"),
                make_token("者", "者", "suffix"),
                make_token("たち", "たち", "suffix"),
            ],
            ["研究", "者", "たち"],
        ),
    ],
)
def test_noun_grouping(tokens, expected):
    result = noun_grouping(0, tokens)

    assert [token["surface"] for token in result] == expected
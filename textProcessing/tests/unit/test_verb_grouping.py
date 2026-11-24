import pytest

from tokenGrouping import verb_grouping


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
        # Verb without auxiliary
        (
            [make_token("食べる", "食べる", "verb")],
            ["食べる"],
        ),

        # Verb + one auxiliary
        (
            [
                make_token("食べ", "食べる", "verb"),
                make_token("た", "た", "auxiliary"),
            ],
            ["食べ", "た"],
        ),

        # Verb + two auxiliaries
        (
            [
                make_token("食べ", "食べる", "verb"),
                make_token("まし", "ます", "auxiliary"),
                make_token("た", "た", "auxiliary"),
            ],
            ["食べ", "まし", "た"],
        ),

                # Verb + four auxiliaries
        (
            [
                make_token("食べ", "食べる", "verb"),
                make_token("ませ", "ませ", "auxiliary"),
                make_token("ん", "ん", "auxiliary"),
                make_token("でし", "でし", "auxiliary"),
                make_token("た", "た", "auxiliary"),
            ],
            ["食べ", "ませ", "ん", "でし", "た"],
        ),

        # Verb followed by a noun
        (
            [
                make_token("食べる", "食べる", "verb"),
                make_token("人", "人", "noun"),
            ],
            ["食べる"],
        ),

        # Verb followed by a particle
        (
            [
                make_token("読む", "読む", "verb"),
                make_token("の", "の", "particle"),
            ],
            ["読む"],
        ),

        # Verb at the end of a sentence
        (
            [
                make_token("行く", "行く", "verb"),
                make_token("。", "。", "supplementary symbol"),
            ],
            ["行く"],
        ),
    ],
)
def test_verb_grouping(tokens, expected):
    result = verb_grouping(0, tokens)

    assert [token["surface"] for token in result] == expected

def test_verb_grouping_te_form():
    tokens = [
        make_token("読ん", "読む", "verb"),
        make_token("で", "て", "particle"),
    ]

    result = verb_grouping(0, tokens)

    assert [token["surface"] for token in result] == [
        "読ん", "で"
    ]

# verbo + て/で + verbo auxiliar
def test_verb_grouping_te_from_with_auxiliary():
    tokens = [
        make_token("読ん", "読む", "verb"),
        make_token("で", "て", "particle"),
        make_token("い", "いる", "auxiliary"),
        make_token("ます", "ます", "auxiliary"),
    ]

    result = verb_grouping(0, tokens)

    assert [token["surface"] for token in result] == [
        "読ん", "で", "い", "ます"
    ]

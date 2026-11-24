
import pytest

from morphologicalAnalysis import process_document
from tokenGrouping import textGroupingSentence


@pytest.fixture(scope="module")
def processed_document():
    """Process a real Japanese document using fugashi/UniDic."""

    document = {
        "title": "私の日本語の勉強",
        "text": {
            "sentence1": "私は毎朝日本語を勉強します。",
            "sentence2": "昨日、友達と映画を見ました。",
            "sentence3": "私は本を読んで、感想を書きました。",
            "sentence4": "今日は学校へ行く。",
            "sentence5": "先生は質問に答えました。",
        },
    }

    processed = process_document(document)

    return document, processed


def get_grouped_tokens(processed, sentence_id):
    """Return grouped tokens for a processed sentence."""

    tokens = processed["text"][sentence_id]["tokens"]
    return textGroupingSentence(tokens)


def flatten_tokens(grouped_tokens):
    """Recover original tokens from the grouped representation."""

    result = []

    for token in grouped_tokens:
        if "components" in token:
            result.extend(token["components"])
        else:
            result.append(token)

    return result


def get_verb_groups(grouped_tokens):
    """Return tokens produced by verb grouping."""

    return [
        token for token in grouped_tokens
        if "components" in token
    ]


@pytest.mark.parametrize(
    "sentence_id, expected_verbs",
    [
        ("sentence1", ["します"]),
        ("sentence2", ["見ました"]),
        ("sentence3", ["読んで", "書きました"]),
        ("sentence4", ["行く"]),
        ("sentence5", ["答えました"]),
    ],
)
def test_expected_verb_grouping(
    processed_document,
    sentence_id,
    expected_verbs,
):
    _, processed = processed_document

    grouped = get_grouped_tokens(processed, sentence_id)

    # Include both grouped verbs and standalone verbs.
    actual_verbs = [
        token["surface"]
        for token in grouped
        if (
            "components" in token
            or token.get("partOfSpeech", {}).get("translated") == "verb"
        )
    ]

    assert actual_verbs == expected_verbs


@pytest.mark.parametrize(
    "sentence_id",
    [
        "sentence1",
        "sentence2",
        "sentence3",
        "sentence4",
        "sentence5",
    ],
)
def test_sentence_preservation(processed_document, sentence_id):
    document, processed = processed_document

    grouped = get_grouped_tokens(processed, sentence_id)

    reconstructed = "".join(
        token["surface"] for token in grouped
    )

    assert reconstructed == document["text"][sentence_id]


@pytest.mark.parametrize(
    "sentence_id",
    [
        "sentence1",
        "sentence2",
        "sentence3",
        "sentence4",
        "sentence5",
    ],
)
def test_original_tokens_preserved(processed_document, sentence_id):
    _, processed = processed_document

    original = processed["text"][sentence_id]["tokens"]
    grouped = textGroupingSentence(original)

    assert flatten_tokens(grouped) == original


@pytest.mark.parametrize(
    "sentence_id",
    [
        "sentence1",
        "sentence2",
        "sentence3",
        "sentence4",
        "sentence5",
    ],
)
def test_group_components_integrity(processed_document, sentence_id):
    _, processed = processed_document

    grouped = get_grouped_tokens(processed, sentence_id)

    for group in get_verb_groups(grouped):
        assert len(group["components"]) >= 1

        assert group["surface"] == "".join(
            component["surface"]
            for component in group["components"]
        )

        assert group["Lemma"] == group["components"][0]["lemma"]


def test_title_preservation(processed_document):
    document, processed = processed_document

    grouped_title = textGroupingSentence(
        processed["title"]["tokens"]
    )

    assert "".join(
        token["surface"] for token in grouped_title
    ) == document["title"]

    assert flatten_tokens(grouped_title) == processed["title"]["tokens"]


def test_document_structure(processed_document):
    document, processed = processed_document

    assert "title" in processed
    assert "text" in processed
    assert "tokens" in processed["title"]

    assert set(processed["text"].keys()) == set(
        document["text"].keys()
    )

    for sentence_id in document["text"]:
        assert "tokens" in processed["text"][sentence_id]
        assert isinstance(
            processed["text"][sentence_id]["tokens"],
            list
        )

import json
from tokenGrouping import textGroupingSentence
from morphologicalAnalysis import process_file
from mappers.partOfSpeechMapper import partOfSpeechTypeMapper
import random
import uuid
import re


def is_hanzi(text):
    return bool(re.search(r'[\u4e00-\u9fff]', text))


def have_hiragana(text):
    return bool(re.search(r'[ぁ-ゖ]', text))


def katakana_to_hiragana(content: str, reading: str | None) -> str | None:
    if reading in (None, "*"):
        return None
    
    if (not is_hanzi(content) and not have_hiragana(content)):
        return reading

    return "".join(
        chr(ord(char) - 0x60) if "ァ" <= char <= "ヶ" else char
        for char in reading
    )


def clean_sentence_elements(elements):
    cleaned_elements = []
    for element in elements:
        dict_element = element
        dict_element["content"] = element.pop("surface")
        dict_element["canonicalWordId"] = "testID"
        dict_element["wordId"] = "testID"
        # dict_element["reading"] = katakana_to_hiragana(element.pop("reading"))

        if "components" in element:
            dict_element["type"] = partOfSpeechTypeMapper.get(element["components"][0]["partOfSpeech"]["translated"])
            dict_element["reading"] = katakana_to_hiragana(element["content"], element.pop("reading"))
            cleaned_components = []
            for component in element["components"]:
                cleaned_component = component
                cleaned_component["content"] = component.pop("surface")
                cleaned_component["reading"] = katakana_to_hiragana(component["content"], component.pop("reading"))
                cleaned_component['partOfSpeech'] = component["partOfSpeech"]["translated"]
                cleaned_component["conjugationType"] = component["conjugationType"]["translated"]
                cleaned_component["conjugationForm"] = component["conjugationForm"]["translated"]
                cleaned_components.append(cleaned_component)

            dict_element["components"] = cleaned_components
        else:
            dict_element["type"] =  partOfSpeechTypeMapper.get(element["partOfSpeech"]["translated"])
            dict_element["reading"] = katakana_to_hiragana(element["content"], element.pop("reading"))
            dict_element["partOfSpeech"] = element["partOfSpeech"]["translated"]
            dict_element["conjugationType"] = element["conjugationType"]["translated"]
            dict_element["conjugationForm"] = element["conjugationForm"]["translated"]

        cleaned_elements.append(dict_element)
    return cleaned_elements

def main():
    input_file = "exampleTexts/text4.json"
    json_file = "exampleTexts/text_processed.json"
    process_file(input_file, json_file)
    with open(json_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    dict_output = {
        "ownerId": "fb37613b-82e0-4b79-87a5-eae7ec577b5e",
        # "processingId": str(uuid.uuid4()),
        "processingId": "fd5dbe91-3b4e-4749-8716-f0e6ea8360dc",
        "operation": "PUBLISH",
        "attempt_number": 3,
        "text_id": None,
        "user_id": None,
        "expected_version": None,
        "text": {
            "language": "ja",
            "title": {},
            "sentences": [],
            "description": "Some sentence examples to test the Japanese Learning App. This text is used for testing purposes only.",
        }
    }

    dict_output["text"]["title"] = {
        "content": data["title"]['content'],
        "elements": clean_sentence_elements(textGroupingSentence(data["title"]['tokens']))
    }

    for sentence_id, sentence in data['text'].items():
        gruped_sentence = textGroupingSentence(sentence['tokens']) 
        new_elements = clean_sentence_elements(gruped_sentence)
        dict_output["text"]["sentences"].append({
            "content": sentence["content"],
            "elements": new_elements
        })

    with open("exampleTexts/text_output.json", "w", encoding="utf-8") as file:
        file.write(json.dumps(dict_output, ensure_ascii=False, indent=2))
    # for sentence_id, sentence in data['text'].items():
    #     print(sentence["content"])
    #     textGroupingSentence(sentence['tokens'])

main()

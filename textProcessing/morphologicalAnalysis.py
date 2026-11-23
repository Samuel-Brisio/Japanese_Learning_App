from fugashi import Tagger
import json

from mappers.partOfSpeechMapper import partOfSpeechMapper
from mappers.conjugationTypeMapper import conjugationTypeMapper
from mappers.conjugationFormMapper import conjugationFormMapper



def translate_label(value: str, mapping: dict, dictName: str):
    if value == "*":
        return None
    
    if value not in mapping:
        print(f"Missing translation: {value} in {dictName}")

    return mapping.get(value, value)

def process_text(text: str):
    tagger = Tagger()
    results = []
    for word in tagger(text):
        results.append({
            "surface": word.surface,
            "lemma": word.feature.lemma,
            "reading": word.feature.kana,
            "partOfSpeech": {
                "raw": word.feature.pos1, 
                "translated": translate_label(word.feature.pos1, partOfSpeechMapper, "partOfSpeechMapper")
                },
            "conjugationType": {
                "raw": word.feature.cType,
                "translated": translate_label(word.feature.cType, conjugationTypeMapper, "conjugationTypeMapper")
            },
            "conjugationForm": {
                "raw": word.feature.cForm,
                "translated": translate_label(word.feature.cForm, conjugationFormMapper, "conjugationFormMapper")
            },
        })
    return results

def process_document(document: dict):
    out = {}
    out['title'] = {'content': document["title"], 'tokens': process_text(document["title"])}
    out['text'] = {}
    for sentence_id, sentence in document["text"].items():
        print(f"\n{sentence_id}: {sentence}")
        out['text'][sentence_id] = {'content': sentence, 'tokens': process_text(sentence)}
    return out

def process_file(input_file: str, output_file: str):
    with open(input_file, "r", encoding="utf-8") as file:
        document = json.load(file)

    out = process_document(document)

    with open(output_file, "w", encoding="utf-8") as file:
        file.write(json.dumps(out, ensure_ascii=False, indent=2))

def main():
    input_file = "exampleTexts/text3.json"
    output_file = "exampleTexts/text_processed.json"
    process_file(input_file, output_file)

if __name__ == "__main__":
    main()
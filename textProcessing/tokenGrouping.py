from morphologicalAnalysis import process_file
import json

# morphologicalGroups:
verb : {
    ("verb"),
    ("verb", "auxiliary"),
    ("verb", "auxiliary", "auxiliary"),
}
# {verb, auxiliary, auxiliary}

def main():
    input_file = "exampleTexts/text4.json"
    output_file = "exampleTexts/text_processed.json"
    process_file(input_file, output_file)

    json_file = "exampleTexts/text_processed.json"
    with open(json_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    print(data["title"]['content'])
    textGroupingSentence(data["title"]['tokens'])

    for sentence_id, sentence in data['text'].items():
        print(sentence["content"])
        textGroupingSentence(sentence['tokens'])

def isVerb(token: dict) -> bool:
    return token['partOfSpeech']['translated'] == 'verb'

def isAuxiliary(token: dict) -> bool:
    return token['partOfSpeech']['translated'] == 'auxiliary'

def isParticle(token: dict, particle: str = '') -> bool:
    if particle != '':
        return token['partOfSpeech']['translated'] == 'particle' and token['surface'] == particle
    return token['partOfSpeech']['translated'] == 'particle'

def isNoun(token: dict) -> bool:
    return token['partOfSpeech']['translated'] == 'noun'

def isSuffix(token: dict) -> bool:
    return token['partOfSpeech']['translated'] == 'suffix'

def verb_grouping(idx, tokensList):
    tokensGroup = [tokensList[idx]]

    if idx + 1 >= len(tokensList): 
        return tokensGroup

    if isAuxiliary(tokensList[idx + 1]):
        tokensGroup.extend(verb_grouping(idx + 1, tokensList))
        return tokensGroup
         
    if isVerb(tokensList[idx]) and ( isParticle(tokensList[idx + 1], "て") or isParticle(tokensList[idx + 1], "で")):
        tokensGroup.extend(verb_grouping(idx + 1, tokensList))
        return tokensGroup

    return tokensGroup

def noun_grouping(idx, tokensList):
    tokensGroup = [tokensList[idx]]

    if idx + 1 >= len(tokensList): 
        return tokensGroup
    if isNoun(tokensList[idx + 1]):
        tokensGroup.extend(noun_grouping(idx + 1, tokensList))
        return tokensGroup
    if isSuffix(tokensList[idx + 1]):
        while idx + 1 < len(tokensList) and isSuffix(tokensList[idx + 1]):
            tokensGroup.append(tokensList[idx + 1])
            idx += 1
        return tokensGroup
    return tokensGroup

def join_grouped_tokens(groupedTokens):
    joinDict = {
        "surface": "".join([token['surface'] for token in groupedTokens]),
        "lemma": groupedTokens[0]['lemma'],
        "reading": "".join([token['reading'] for token in groupedTokens]),
        "components": groupedTokens,
    }
    return joinDict

def textGroupingSentence(tokens: dict) -> list:
    """
    Groups tokens in a sentence based on their morphological analysis.

    Returns:
        list: A list of dictionaries containing the grouped tokens.
    """

    tokensList = [token for token in tokens]
    groupedSentence = []


    # Placeholder for the actual implementation
    idx = 0
    while idx < len(tokensList):
        token = tokensList[idx]
        if isVerb(token):
            groupedTokens = verb_grouping(idx, tokensList)
            joinedTokens = join_grouped_tokens(groupedTokens)
            groupedSentence.append(joinedTokens)
            idx += len(groupedTokens)  # Skip the grouped tokens
        else:
            groupedSentence.append(token)
            idx += 1

    return groupedSentence

            

    

if __name__ == "__main__":
    print("Starting morphological analysis...")
    main()

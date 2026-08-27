import json

# save infos
def save_word(word):
    try:
        with open("data/vocabulary.json", "r", encoding="utf-8") as file:
            vocabulary = json.load(file)
    except FileNotFoundError:
        vocabulary = []

    vocabulary.append(word)

    with open("data/vocabulary.json", "w", encoding="utf-8") as file:
        json.dump(vocabulary, file, indent=4, ensure_ascii=False)

# load infos
def load_vocabulary():
    try:
        with open("data/vocabulary.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
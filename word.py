import random

def create_word():
    word = input("What is the word? ")
    translation = input("what is the meaning in french? ")
    level = "A1"
    category = input("What is the category? ")
    example = input("Write an example sentence ")

    word = {
        "word": word,
        "translation": translation,
        "level": level,
        "category": category,
        "example": example
    }

    return word


def filter_by_level(vocabulary, level):
    filtered_words = []

    for word in vocabulary:
        if word["level"] == level:
            filtered_words.append(word)

    return filtered_words


def get_available_words(vocabulary, user):
    available_words = []

    for entry in vocabulary:
        if entry["word"] not in user["learned_words"]:
            available_words.append(entry)

    return available_words
                


def select_word(words):
    if not words:
        return None

    return random.choice(words)
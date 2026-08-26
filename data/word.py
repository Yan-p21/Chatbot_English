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

def translate_word(word):
    answer = input(f'\nWhat does "{word["word"]}" mean in French? ')

    correct = answer.strip().lower() == word["translation"].strip().lower()

    return {
        "correct": correct,
        "answer": answer
    }
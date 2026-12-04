def translate_word(word):
    print(f'\nWhat does "{word["word"]}" mean in French?')
    answer = input("> ").strip()

    correct = answer.lower() == word["translation"].strip().lower()

    return {
        "correct": correct,
        "answer": answer
    }
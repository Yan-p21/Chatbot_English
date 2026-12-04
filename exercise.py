def translate_word(word):
    print(f'\nWhat does "{word["word"]}" mean in French?')
    answer = input("> ").strip()

    if answer.lower() in ("q", "quit"):
        return False

    correct = answer.lower() == word["translation"].strip().lower()

    return {
        "correct": correct,
        "answer": answer
    }
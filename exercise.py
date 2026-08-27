def translate_word(word):
    answer = input(f'\nWhat does "{word["word"]}" mean in French? ')

    if answer.lower() == word["translation"].lower():
        return True
    else: 
        return False
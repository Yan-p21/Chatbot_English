

def show_vocabulary(vocabulary):
    print("=== WORDS TO LEARN ===")

    for word in vocabulary:
        print(f"Word: {word}")

    print(f"You have {len(vocabulary)} words to learn.")

def practice_vocabulary(user, vocabulary):
    while True:
        print("\nType 'quit' to stop.")
        word = input("Enter a word: ").lower()

        if word == "quit":
            print("Program finished.")
            break
        elif word in vocabulary:
            if word in user["learned_words"]:
                print("You already learned this word!")
            else:
                print("Word found!")
                print("+10 points")
                print("Word added to learned words.")

                user["learned_words"].append(word)
                user["score"] += 10
        else:
            print("This is a new word!")

def show_progress(user):
    print("\n=== PROGRESS ===")
    print("Score:", user["score"])

    if user["learned_words"]:
        print("Learned words:")
        for word in user["learned_words"]:
            print(word)
    else:
        print("No word learned.")

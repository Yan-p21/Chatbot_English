import user
import storage
import word
import word_storage
import exercise
import tutor

from dotenv import load_dotenv


# Vocabulary mode: ask the French translation of one word
def vocabulary_mode(current_user):
    vocabulary = word_storage.load_vocabulary()

    print("\n=====================")
    print("=== WORD TO LEARN ===  (type 'q' or 'quit' to return to the menu)")
    print("=====================\n")

    while True:
        # Keep only words of the user's level that are not learned yet
        level_words = word.filter_by_level(vocabulary, current_user["level"])
        available_words = word.get_available_words(level_words, current_user)
        selected_word = word.select_word(available_words)

        if not selected_word:
            print("No word available for your level.")
            break

        print("Word:", selected_word["word"])
        print("Example:", selected_word["example"])
        
        result = exercise.translate_word(selected_word)
        if not result:
            print("")
            print("\n===================")
            print("Back to the menu…")
            print("===================")
            break

        if result["correct"]:
            print(f"\nCorrect {current_user['name']}!")
            print("Word added to learned words.")
            print("+10 points\n")

            # Save progress in the user profile
            current_user["learned_words"].append(selected_word["word"])
            current_user["score"] += 10
        else:
            print("\nWrong answer.")
            print("Correct answer:", selected_word["translation"])
            print("")

# Ask which mode to use, until the choice is valid
def show_menu():
    valid_modes = ["1", "2", "3", "q", "quit"]

    while True:
        print("""
What do you want to practice?
  - 1 : Chat Conversation with FRIDAY
  - 2 : Voice conversation with FRIDAY
  - 3 : Practice Vocabulary
  - q or quit : Quit the program
""")
        mode = input("> ").strip()
        if mode.lower() in valid_modes:
            return mode.lower() 
        print("Invalid mode, try again.")


def main():
    load_dotenv()  # load OPENAI_API_KEY from .env

    print("\n=== ENGLISH ASSISTANT ===\n")

    # Load the existing profile, or create a new one
    current_user = storage.load_user()
    if current_user is None:
        current_user = user.create_user()
        storage.save_user(current_user) # save new user

    print(f"\nHello {current_user['name']}!")

    # Main loop: back to the menu after each mode
    while True:
        choice = show_menu()
        if choice == "1":
            tutor.start_conversation(current_user) # use_voice=False, default parameter
        elif choice == "2":
            tutor.start_conversation(current_user, use_voice=True)
        elif choice == "3":
            vocabulary_mode(current_user)
        else:
            print("Goodbye!")
            break

        storage.save_user(current_user)

if __name__ == "__main__":
    main()

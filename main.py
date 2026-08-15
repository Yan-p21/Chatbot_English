import user
import vocabulary
import storage
def main():
    print("=== ENGLISH TUTOR ===\n")
    words = ["hello", "goodbye", "please", "thanks", "sorry"]

    current_user = storage.load_user()

    if current_user is None:
        current_user = user.create_user()


    

    print(f"\nHello {current_user['name']}!\n")

    user.show_level_message(current_user)
    vocabulary.show_vocabulary(words)
    vocabulary.practice_vocabulary(current_user, words)
    vocabulary.show_progress(current_user)

    storage.save_user(current_user)

if __name__ == "__main__":
    main()
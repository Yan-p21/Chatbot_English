import user
import storage
import word
import word_storage
import exercise

def main():

    print("\n=== ENGLISH TUTOR ===\n")

    current_user = storage.load_user()
 
    if current_user is None:
        current_user = user.create_user()
    
    print(f"\nHello {current_user['name']}!\n")

    vocabulary = word_storage.load_vocabulary()

    user_level = current_user["level"]

    level_words = word.filter_by_level(vocabulary, user_level)

    available_words = word.get_available_words(level_words, current_user)

    selected_word = word.select_word(available_words)

    print("=== WORD TO LEARN ===")

    if selected_word:
       print("Word:", selected_word["word"])
       print("Example:", selected_word["example"])

       while True:        
            result = exercise.translate_word(selected_word)

            if result:
                print(f"\nCorrect {current_user["name"]}!")
                print("Word added to learned words.")
                print("+10 points")

                current_user["learned_words"].append(selected_word["word"])
                current_user["score"] += 10
            
                break
            else:
                print("\nWrong answer, try again.") 

    else:
       print("No word avalaible for your level.")

    

    
    storage.save_user(current_user)



if __name__ == "__main__":
    main()

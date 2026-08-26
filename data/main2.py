import word
import word_storage

def main():
   vocabulary = word_storage.load_vocabulary()

   a1_words = word.filter_by_level(vocabulary, "A1")

   selected_word = word.select_word(a1_words)

   print("=== WORD TO LEARN ===")

   if selected_word:
    print("Word:", selected_word["word"])
    print("Translation:", selected_word["translation"])
    print("Example:", selected_word["example"])
   else:
    print("No word avalaible for this level.")




if __name__ == "__main__":
    main()

import word
import word_storage

def main():
   vocabulary = word_storage.load_vocabulary()

   a1_words = word.filter_by_level(vocabulary, "A1")

   print("=== A1 WORDS ===")

   for item in a1_words:
    print(item["word"])


if __name__ == "__main__":
    main()

print("Welcome, I help you to learn your subject")
number = int(input("Enter the amount of words you want to learn: "))
words_dictionary = {}
def wordstolearn(amount_words):
  for word in range(amount_words):
    word = input("Enter the word:  ")
    definition = input("Enter the meaning from your word: ")
    words_dictionary[word] = definition
wordstolearn(number)
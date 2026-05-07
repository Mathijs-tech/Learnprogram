print("Welcome, I help you to learn your subject")
while True:
  try:
    number = int(input("Enter the amount of words you want to learn: "))
    break 
  except ValueError:
    print("Enter a number")
words_dictionary = {}
def wordstolearn(amount_words):
  for x in range(amount_words):
    word = input("Enter the word:  ")
    definition = input("Enter the meaning from your word: ")
    words_dictionary[word] = definition
wordstolearn(number)

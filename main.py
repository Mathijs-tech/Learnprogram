import random
print("Welcome, I help you to learn your subject")
number_onetofive = [1,2,3,4,5]
good_geuss = {}
bad_geuss = {}
compliments = ["Nice!", "Excellent!", "Good job!", "Perfect!", "Unbelievable!", "Keep this up!", "Hidden Einstein??", "Sherlock; You👀"]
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
random.shuffle(words_dictionary)
while True:
  print("1. Learn words")
  print("2. Learn definitions")
  print("3. Scramble words")
  print("4. Show all words")
  print("5. Exit")
  while True:
    try:
      user_input = int(input("Enter your choice:  "))
      break
    except ValueError:
       print("Enter a number from 1 to 5")
  if user_input == number_onetofive[0]:
    for word, definition in words_dictionary.items():
      geuss = input(f"What is the word of {definition}?:  ") 
      if geuss == word:
        
      
    
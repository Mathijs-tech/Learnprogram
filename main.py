import random
print("Welcome, I help you to learn your subject")
number_onetosix = [1,2,3,4,5,6]
good_geuss = {}
bad_geuss = {}
words_dictionary = {}
compliments = ["Nice!", "Excellent!", "Good job!", "Perfect!", "Unbelievable!", "Keep this up!", "Hidden Einstein??", "Sherlock👀; You👀", "Bro thinks hes smart(Son)😭", "Not bad, kid", "Aura farmer", "next Shakespeare??"]
no_compliments = ["Try again", "Bro thinks hes smart(Son)😭", "capri-SON💀", "a Diezgrace, a diez-grace", "SONy💀", "Bad luck!", "Bro is not smart😭", "Better luck next time", "Remember this wrong answer!"]
while True:
  try:
    number = int(input("Enter the amount of words you want to learn: "))
    break 
  except ValueError:
    print("Enter a number")
def wordstolearn(amount_words):
  for x in range(amount_words):
    word = input("Enter the word:  ")
    definition = input("Enter the meaning from your word: ")
    words_dictionary[word] = definition
wordstolearn(number)
while True:
  print("1. Learn words")
  print("2. Learn definitions")
  print("3. Scramble words")
  print("4. Show all words")
  print("5. New words")
  print("6. Exit")
  while True:
    try:
      user_input = int(input("Enter your choice:  "))
      break
    except ValueError:
      print("Enter a number from 1 to 6")
  if user_input == number_onetosix[0]:
    words_list = list(words_dictionary.items())
    random.shuffle(words_list)
    for word, definition in words_list:
      geuss = input(f"What is the word of {definition}?:  ")
      if geuss == word:
        print(random.choice(compliments))
        good_geuss[word] = definition
      else:
        print(random.choice(no_compliments))
        bad_geuss[word] = definition
    while len(bad_geuss) != 0:
      wrong_words = list(bad_geuss.items())
      random.shuffle(wrong_words)
      for word, definition in wrong_words:
        geuss = input(f"What is the word of {definition}?:  ")
        if geuss == word:
          good_geuss[word] = definition
          del bad_geuss[word]
          print("Nice recovery")
        else:
          print(f"The word was {word}")
        if len(bad_geuss) == 0:
          good_geuss.clear()
          print("You have completed this lesson")

  elif user_input == number_onetosix[1]:
    words_list = list(words_dictionary.items())
    random.shuffle(words_list)
    for word, definition in words_list:
      geuss = input(f"What is the definition of {word}?:  ")
      if geuss == definition:
        print(random.choice(compliments))
        good_geuss[word] = definition
      else:
        print(random.choice(no_compliments))
        bad_geuss[word] = definition
        while len(bad_geuss) != 0:
          wrong_words = list(bad_geuss.items())
          random.shuffle(wrong_words)
          for word, definition in wrong_words:
            geuss = input(f"What is the definition of {word}?:  ")
            if geuss == definition:
              good_geuss[word] = definition
              del bad_geuss[word]
              print("Nice recovery")
            else:
               print(f"The definition was {definition}")
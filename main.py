import random

print("Welcome! Let's build your study set.")

while True:
    try:
        number = int(input("How many words do you want to add? "))
        break
    except ValueError:
        print("Please enter a valid number.")

words_dictionary = {}

def words_to_learn(amount_words):
    for x in range(amount_words):
        word = input("Enter the word: ")
        definition = input("Enter the definition: ")
        words_dictionary[word] = definition

words_to_learn(number)
print("\nGreat! Your words are saved.")


def quiz():
    print("\n--- QUIZ ---")
    questions = []
    for word, definition in words_dictionary.items():
        questions.append(("word", word, definition))
        questions.append(("definition", definition, word))

    random.shuffle(questions)
    wrong = []

    for q_type, prompt, answer in questions:
        if q_type == "word":
            user_answer = input(f"\nWhat is the definition of '{prompt}'?\n> ")
        else:
            user_answer = input(f"\nWhat word means: '{prompt}'?\n> ")

        if user_answer.strip().lower() == answer.strip().lower():
            print("Correct!")
        else:
            print(f"Wrong! The answer was: {answer}")
            wrong.append((q_type, prompt, answer))

    while wrong:
        print(f"\nYou got {len(wrong)} wrong. Let's retry them!")
        random.shuffle(wrong)
        still_wrong = []
        for q_type, prompt, answer in wrong:
            if q_type == "word":
                user_answer = input(f"\nWhat is the definition of '{prompt}'?\n> ")
            else:
                user_answer = input(f"\nWhat word means: '{prompt}'?\n> ")

            if user_answer.strip().lower() == answer.strip().lower():
                print("Correct!")
            else:
                print(f"Wrong! The answer was: {answer}")
                still_wrong.append((q_type, prompt, answer))
        wrong = still_wrong

    print("\nYou got them all! Great job!")


def scramble_game():
    print("\n--- WORD SCRAMBLE ---")
    words = list(words_dictionary.keys())
    random.shuffle(words)

    for word in words:
        scrambled = list(word)
        while scrambled == list(word):
            random.shuffle(scrambled)
        scrambled_word = "".join(scrambled).upper()

        print(f"\nHint: {words_dictionary[word]}")
        while True:
            user_answer = input(f"Unscramble: {scrambled_word}\n> ")
            if user_answer.strip().lower() == word.strip().lower():
                print("Correct!")
                break
            else:
                print("Not quite, try again!")

    print("\nScramble complete!")


def menu():
    while True:
        print("\n--- MENU ---")
        print("1. Quiz me")
        print("2. Word scramble")
        print("3. Quit")
        choice = input("Choose: ")

        if choice == "1":
            quiz()
        elif choice == "2":
            scramble_game()
        elif choice == "3":
            print("Goodbye! Keep studying!")
            break
        else:
            print("Please enter 1, 2, or 3.")

menu()

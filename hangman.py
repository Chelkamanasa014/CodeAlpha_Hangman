import random

words = ["python", "college", "computer", "program", "student"]

word = random.choice(words)
guessed_letters = []
attempts = 6

print("================================")
print("       WELCOME TO HANGMAN")
print("================================")

while attempts > 0:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Attempts remaining:", attempts)

    if "_" not in display_word:
        print("\nCongratulations! You guessed the word!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        attempts -= 1

if attempts == 0:
    print("\nGame Over!")
    print("The correct word was:", word)

print("\nThank you for playing!")
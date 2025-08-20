import random

# Predefined list of words
words = ["purple", "english", "orange", "doctor", "china"]

# Randomly choose a word from the list
word_to_guess = random.choice(words)
# Game variables
guessed_letters = []
incorrect_guesses = 0
max_incorrect_guesses = 6

print("Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print("_ " * len(word_to_guess))

# Game loop
while incorrect_guesses < max_incorrect_guesses:
    guess = input("\nEnter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠ Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if guess is in the word
    if guess in word_to_guess:
        print("Good guess!")
    else:
        incorrect_guesses += 1
        print(f" Wrong guess! Remaining tries: {max_incorrect_guesses - incorrect_guesses}")

    # Display current word progress
    current_word = ""
    for letter in word_to_guess:
        if letter in guessed_letters:
            current_word += letter + " "
        else:
            current_word += "_ "
    print(current_word)

    # Check if player has guessed the whole word
    if "_" not in current_word:
        print("\n Congratulations! You guessed the word correctly!")
        break
else:
    print(f"\n Game Over! The word was '{word_to_guess}'.")

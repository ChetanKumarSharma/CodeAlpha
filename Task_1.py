import random

# List of predefined words
words = ["apple", "grape", "lemon", "peach", "mango"]

# Select a random word from the list
secret_word = random.choice(words)
guessed_letters = []
incorrect_guesses = 0
max_incorrect = 6

# Display the initial game state
print("Welcome to Hangman!")
print("_ " * len(secret_word))

# Main game loop
while incorrect_guesses < max_incorrect:
    guess = input("Guess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct!")
    else:
        incorrect_guesses += 1
        print(f"Incorrect! You have {max_incorrect - incorrect_guesses} guesses left.")

    # Show current progress
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print(display_word.strip())

    # Check for win
    if all(letter in guessed_letters for letter in secret_word):
        print("Congratulations! You guessed the word:", secret_word)
        break
else:
    print("Sorry, you're out of guesses. The word was:", secret_word)

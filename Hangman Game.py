import random  # Concept: random

def play_hangman():
    # Concept: lists & strings (5 predefined words)
    word_list = ["python", "coding", "intern", "script", "github"]
    secret_word = random.choice(word_list)  # Concept: random
    guessed_letters = []  # Concept: lists
    incorrect_guesses = 0
    max_attempts = 6

    print("=== Welcome to Hangman ===")

    # Concept: while loop
    while incorrect_guesses < max_attempts:
        # Concept: strings (building the masked word)
        display = ""
        for char in secret_word:
            if char in guessed_letters:  # Concept: if-else
                display += char + " "
            else:
                display += "_ "

        print("\nWord:", display.strip())
        print(f"Remaining incorrect guesses: {max_attempts - incorrect_guesses}")

        # Win check
        if "_" not in display:
            print(f"You won! The word was '{secret_word}'.")
            break

        guess = input("Guess a letter: ").lower().strip()

        # Concept: if-else validation
        if len(guess) != 1 or not guess.isalpha():
            print("Enter a single valid letter.")
            continue
        elif guess in guessed_letters:
            print("You already guessed that letter.")
            continue
        else:
            guessed_letters.append(guess)  # Concept: lists

        if guess in secret_word:
            print(f"Correct! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"Wrong! '{guess}' is not in the word.")
    else:
        print(f"\nGame Over! The word was '{secret_word}'.")

play_hangman()
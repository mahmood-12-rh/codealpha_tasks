import random

words = ["apple", "tiger", "river", "snake", "chair"]
secret_word = random.choice(words)
guessed = []
attempts = 6

print("🎮 Welcome to Hangman!")

while attempts > 0:
    display = ""
    for ch in secret_word:
        if ch in guessed:
            display += ch + " "
        else:
            display += "_ "

    print("\nWord:", display)

    if "_" not in display:
        print("\n🎉 You guessed the word! You win!")
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed:
        print("You already guessed that letter!")
        continue

    guessed.append(guess)

    if guess not in secret_word:
        attempts -= 1
        print(f"Wrong guess! Attempts left: {attempts}")

if attempts == 0:
    print("\n❌ You lost! The word was:", secret_word)
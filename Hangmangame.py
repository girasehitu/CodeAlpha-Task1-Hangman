import random
words = ["python", "java", "hangman", "developer", "program"]


chosen_word = random.choice(words)
word_length = len(chosen_word)

display = ["_"] * word_length

lives = 6
print("🎯 Welcome to Hangman Game!")
print("Guess the word, one letter at a time.")
print(" ".join(display))


while lives > 0 and "_" in display:
    guess = input("\nEnter a letter: ").lower()

    if guess in display:
        print("You already guessed that letter!")
        continue

    if guess in chosen_word:
        for position in range(word_length):
            if chosen_word[position] == guess:
                display[position] = guess
        print("✅ Correct guess!")
    else:
        lives -= 1
        print(f"❌ Wrong guess! You lost a life. Remaining lives: {lives}")

    print(" ".join(display))


if "_" not in display:
    print("\n🎉 Congratulations! You guessed the word:", chosen_word)
else:
    print("\n💀 Game Over! The correct word was:", chosen_word)

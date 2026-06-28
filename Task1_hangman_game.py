import random

words = ["code", "alpha", "python", "summer", "internship"]

word = random.choice(words)
guessed_letters = []
attempts = 6

print("Guess the word, one letter at a time.")

while attempts > 0:
    display_word = " "
    for letter in word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"
    print("Word:", display_word)

    if display_word == word:
        print("🎉 Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter.")
    elif guess in word:
        print("Good guess!")
        guessed_letters.append(guess)
    else:
        print("Wrong guess!")
        attempts -= 1
        guessed_letters.append(guess)
        print("Attempts left:", attempts)

if attempts == 0:
    print("Game Over! The word was:", word)

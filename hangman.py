import random


hangman_stages = [
    """
     ------
     |    |
     |    
     |   
     |    
     |
    ------
    """,
    """
     ------
     |    |
     |    O
     |   
     |    
     |
    ------
    """,
    """
     ------
     |    |
     |    O
     |    |
     |    
     |
    ------
    """,
    """
     ------
     |    |
     |    O
     |   /|
     |    
     |
    ------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |    
     |
    ------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |   / 
     |
    ------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |   / \\
     |
    ------
    """
]


words = ["python", "coding", "hangman", "program", "computer"]
word = random.choice(words)

guessed_letters = []
attempts = 6

print("🎯 Welcome to Hangman Game!")

while attempts > 0:
    print(hangman_stages[6 - attempts])

    
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word.strip())

   
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word correctly!")
        break

    guess = input("Guess a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("❌ Please enter a single alphabet.\n")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess not in word:
        attempts -= 1
        print("❌ Wrong guess!")

    print(f"Remaining attempts: {attempts}\n")


if attempts == 0:
    print(hangman_stages[-1])
    print("💀 Game Over!")
    print(f"The correct word was: {word}")
# Import the random module - this lets us pick random things
import random

# Our list of 5 words - the game will pick one randomly
word_list = ["python", "coding", "games", "music", "ocean"]

# Pick a random word from the list
secret_word = random.choice(word_list)

# Create a list of underscores (one for each letter in the word)
# If secret_word is "python", guessed_word becomes ['_', '_', '_', '_', '_', '_']
guessed_word = ["_"] * len(secret_word)

# Keep track of wrong guesses
wrong_guesses = 0
max_wrong = 6

# Store all letters the player has guessed
guessed_letters = []

# Print welcome message
print("🎮 Welcome to Hangman!")
print("Guess the word one letter at a time.")
print("You have 6 chances.\n")

# Main game loop - keeps running until game is won or lost
while wrong_guesses < max_wrong:
    # Show current progress
    print("Word: " + " ".join(guessed_word))
    print(f"Wrong guesses left: {max_wrong - wrong_guesses}")
    print(f"Guessed letters: {', '.join(guessed_letters)}")
    
    # Get player's guess
    guess = input("\nGuess a letter: ").lower()
    
    # Check if input is valid (single letter)
    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter only one letter!")
        continue
    
    # Check if letter was already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter!")
        continue
    
    # Add the guess to our list of guessed letters
    guessed_letters.append(guess)
    
    # Check if the guess is in the secret word
    if guess in secret_word:
        print("✅ Correct!")
        
        # Replace underscores with the correct letter
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                guessed_word[i] = guess
        
        # Check if player won (no more underscores)
        if "_" not in guessed_word:
            print("\n🎉 Congratulations! You won!")
            print(f"The word was: {secret_word}")
            break
    else:
        print("❌ Wrong!")
        wrong_guesses += 1
        
        # Check if player lost
        if wrong_guesses == max_wrong:
            print("\n💀 Game Over! You ran out of guesses.")
            print(f"The word was: {secret_word}")
            break
    
    print("-" * 40)
import random

# Predefined list of words for Hangman
words = ['python', 'hangman', 'challenge', 'programming', 'developers']

# Randomly select a word from the list
selected_word = random.choice(words)
word_length = len(selected_word)

# Create a list to keep track of guessed letters
guessed_letters = []
incorrect_guesses = 0
max_incorrect_guesses = 6

# Game loop
while incorrect_guesses < max_incorrect_guesses:
    # Display the current state of the word
    displayed_word = ''.join([letter if letter in guessed_letters else '_' for letter in selected_word])
    print('Current word: ', displayed_word)

    # Take user input
    guess = input('Guess a letter: ').lower()

    # Check if the guessed letter is valid
    if len(guess) != 1 or not guess.isalpha():
        print('Please enter a single alphabetical character.')
        continue
    
    # If the letter has already been guessed
    if guess in guessed_letters:
        print('You have already guessed that letter. Try again.')
        continue
    
    # Add the letter to guessed letters
    guessed_letters.append(guess)

    # Check if the guess is correct
    if guess in selected_word:
        print('Good guess!')
    else:
        incorrect_guesses += 1
        print(f'Incorrect guess! You have {max_incorrect_guesses - incorrect_guesses} guesses left.')
        
    # Check if the word has been fully guessed
    if all(letter in guessed_letters for letter in selected_word):
        print(f'Congratulations! You guessed the word: {selected_word}')
        break
else:
    print(f'Sorry, you ran out of guesses. The word was: {selected_word}')

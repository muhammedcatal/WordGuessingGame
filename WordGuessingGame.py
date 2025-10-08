import random

word_list = ['tree', 'river', 'mountain', 'ocean', 'forest', 'desert', 'valley', 'island', 'canyon', 'glacier', 'waterfall', 'volcano', 'meadow', 'prairie', 'swamp', 'tundra', 'jungle', 'savanna', 'reef', 'lagoon']

word = random.choice(word_list)

# track every guessed letter (correct or incorrect) so the player can't reuse it
guessed_letters = []

guessWord = ['_'] * len(word)

attempts = 10

while attempts > 0:
    print('\nCurrent word: ' + ' '.join(guessWord))
    if guessed_letters:
        print('Guessed letters: ' + ', '.join(sorted(guessed_letters)))
    else:
        print('Guessed letters: None')
    print('Attempts left: ' + str(attempts))

    guess = input('Guess a letter: ').lower().strip()

    # input validation
    if not guess:
        print('Please enter a letter.')
        continue
    if len(guess) != 1 or not guess.isalpha():
        print('Please enter a single alphabetic character.')
        continue

    # prevent using the same letter again (applies to both correct and incorrect guesses)
    if guess in guessed_letters:
        print("You've already guessed that letter. Try a different one.")
        continue

    # record this guess so it can't be reused
    guessed_letters.append(guess)

    if guess in word:
        for i, ch in enumerate(word):
            if ch == guess:
                guessWord[i] = guess
        print('Great guess!')
    else:
        attempts -= 1
        print('Wrong guess! Attempts left: ' + str(attempts))

    if '_' not in guessWord:
        print('Congratulations! You guessed the right word: ' + word)
        break

if '_' in guessWord and attempts == 0:
    print('Sorry, you\'ve run out of attempts. The word was: ' + word)
# Word Guessing Game

A simple, console-based word guessing game written in Python. The program chooses a random word from a built-in list and the player must guess the word one letter at a time before running out of attempts.

This repository contains a small, beginner-friendly project suitable for learning Python basics: randomness, user input, loops, and simple game logic.

## Features

- Random word selection from a themed word list (nature-themed by default).
- Letter-by-letter guessing with visual feedback of the current word state.
- Limited number of incorrect attempts (default: 10).
- Case-insensitive input and repeat-guess handling.

## Files

- `WordGuessingGame.py` - Main game script. Run this to play the game.

## Prerequisites

- Python 3.6 or newer installed on your system.

## How to run

Open a terminal (PowerShell on Windows) in the `WordGuessingGame` folder and run:

```powershell
python .\WordGuessingGame.py
```

The game runs in the terminal and prompts you to guess one letter at a time.

## Gameplay / Controls

- The program displays the current word with underscores for unknown letters, e.g. `_ _ _ _`.
- Type a single letter and press Enter to guess that letter.
- Correct guesses reveal the letter(s) in the word.
- Incorrect or repeated guesses reduce the remaining attempts. Repeated guesses of the same letter do not cost attempts but will prompt you to try again.
- The game ends when you either reveal the entire word (win) or run out of attempts (lose). The chosen word is shown at the end.

## Example session

Current word: _ _ _ _
Guess a letter: e
Great guess

Current word: _ e _ _
Guess a letter: a
Wrong guess! Attempts left: 9

...until you win or attempts reach 0.


Small ideas for improvements:

- Load words from an external file (e.g., `words.txt`) or from an online source.
- Add difficulty levels that select words of different lengths or set different attempt counts.
- Accept whole-word guesses in addition to single-letter guesses.
- Add ASCII art for hangman-style visualization.
- Add unit tests for game logic (e.g., reveal-letter function, guess handling).

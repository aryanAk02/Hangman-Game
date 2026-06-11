# 🎮 Hangman Game

A simple command-line Hangman game built using Python. The player has to guess the hidden word one letter at a time before running out of attempts.

## 📌 Features

- Random word selection
- Letter-by-letter guessing
- Tracks guessed letters
- Limited number of incorrect attempts (after 6 incorrect attempts the man will be hanged to death)
- Displays the current progress of the word
- Input validation for a better user experience

## 🛠️ Technologies Used

- Python 3

## 🚀 How to Run

1. Clone the repository:

```bash
git clone https://github.com/aryanAk02/Hangman-Game.git
```

2. Navigate to the project directory:

```bash
cd Hangman-Game
```

3. Run the game:

```bash
python hangman.py
```

> On some systems, you may need to use:

```bash
python3 hangman.py
```

## 🎯 How to Play

- The computer randomly selects a word.
- You guess the word by entering one letter at a time.
- Correct guesses reveal the letter's position(s) in the word.
- Incorrect guesses reduce your remaining attempts.
- The game ends when:
  - You guess the entire word correctly, or
  - You run out of attempts.

## 📂 Project Structure

```text
Hangman-Game/
├── hangman.py
└── README.md
```

## Example

```text
Word: _ _ _ _ _
Guessed Letters: a, e
Remaining Attempts: 5

Enter a letter: t
Correct Guess!

Word: _ _ t _ _
```



# SG Math Quiz

A quiz game that runs in the terminal, with multiple-choice questions in the style of Singapore primary school math (P5–P6). You can play the quizzes, add your own, list them, and check your best score. Quizzes and the best score are saved to `state.json`, so they are still there the next time you run the game.

Written in Python with only the standard library, for Mission 2 (Week 2).

## Why this topic

I teach Singapore math, so these are the kinds of questions I write every week: fractions, ratio, percentage, perimeter, average and unit-price word problems. Having them in a small game I can add to means I can reuse it for quick practice with students.

## How to run

You need Python 3.10 or higher. There is nothing to install.

```bash
git clone https://github.com/chuck1z/week2-quiz-game.git
cd week2-quiz-game
python3 main.py
```

Choose a menu item by typing its number and pressing Enter. Press Ctrl+C at any time to save and quit.

## Features

| Menu | What it does |
|---|---|
| 1. Play Quiz | Asks every quiz in order. Tells you right or wrong after each answer, then shows how many you got correct. |
| 2. Add Quiz | Asks for a question, 4 choices and the correct answer number, then saves the new quiz. |
| 3. Quiz List | Shows every saved quiz with its answer. |
| 4. Check Score | Shows your best score (the most correct answers in one game). |
| 5. Exit | Quits the game. |

Input handling:

- Spaces around a number are ignored, so ` 1 ` works like `1`.
- Text such as `abc`, an empty line or an out-of-range number shows a message and asks again.
- Ctrl+C or end of input (Ctrl+D) saves and exits without an error.
- If `state.json` is missing, the game starts with the 7 default quizzes. If it is broken, the game says so and restores the defaults.

## File structure

```
week2-quiz-game/
├── main.py              # Starting point: loads data, runs the game, handles Ctrl+C
├── quiz_game.py         # QuizGame class: menu, play, add, list, score, save/load
├── quiz.py              # Quiz class: one question with 4 choices and an answer
├── default_quizzes.py   # The 7 built-in Singapore math quizzes
├── input_utils.py       # ask_number() and ask_text(): input that re-asks on bad values
├── state.json           # Saved data (created on first save, not tracked in Git)
├── .gitignore
└── README.md
```

## Data file: `state.json`

- **Path:** `state.json` in the project root (next to `main.py`). It is created the first time you add a quiz or finish a game.
- **Role:** keeps your quizzes and best score between runs. The game reads it at start-up and writes it after you add a quiz, finish a game, or press Ctrl+C.
- **Encoding:** UTF-8.
- **Structure:**

```json
{
  "quizzes": [
    {
      "question": "What is 15% of 240?",
      "choices": ["24", "36", "32", "40"],
      "answer": 2
    }
  ],
  "best_score": 6
}
```

| Key | Type | Meaning |
|---|---|---|
| `quizzes` | list | Every quiz in play order. |
| `question` | string | The question text. |
| `choices` | list of 4 strings | The answer choices, shown as 1 to 4. |
| `answer` | number 1–4 | The position of the correct choice. |
| `best_score` | number or `null` | Most correct answers in one game, or `null` if no game has been played yet. |

The file is in `.gitignore` because it changes every time you play. Delete it to go back to the default quizzes.

## Git practice

This section was added from a second clone, pushed, then pulled into the original folder.

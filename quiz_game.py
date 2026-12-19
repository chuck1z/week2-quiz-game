import json
from pathlib import Path

from default_quizzes import get_default_quizzes
from input_utils import ask_number, ask_text
from quiz import Quiz

LINE = "========================================"
STATE_FILE = Path(__file__).parent / "state.json"


class QuizGame:
    """Runs the menu and keeps the quiz list and best score."""

    menu_dict = {
        1: 'Play Quiz',
        2: 'Add Quiz',
        3: 'Quiz List',
        4: 'Check Score',
        5: 'Exit'
    }

    def __init__(self, state_file=STATE_FILE):
        self.state_file = state_file
        self.quizzes = get_default_quizzes()
        self.best_score = None

    def run(self):
        while True:
            self.show_menu()
            choice = ask_number(" Choose: ", 1, len(self.menu_dict))

            if choice == 1:
                self.play_quiz()
            elif choice == 2:
                self.add_quiz()
            elif choice == 3:
                self.show_quiz_list()
            elif choice == 4:
                self.show_best_score()
            else:
                print(" Goodbye!")
                break
            print()

    def show_menu(self):
        print(LINE)
        print(" My Quiz Game")
        print(LINE)
        for key, value in self.menu_dict.items():
            print(f" {key}. {value}")
        print(LINE)

    def play_quiz(self):
        if not self.quizzes:
            print(" There are no quizzes yet. Add one first.")
            return

        correct = 0
        for number, quiz in enumerate(self.quizzes, start=1):
            quiz.display(number)
            choice = ask_number(" Your answer: ", 1, 4)
            if quiz.is_correct(choice):
                print(" Correct!")
                correct += 1
            else:
                print(f" Wrong. The answer is {quiz.answer}) {quiz.answer_text()}.")

        self.show_result(correct)
        self.update_best_score(correct)
        self.save()

    def show_result(self, correct):
        total = len(self.quizzes)
        percent = round(correct / total * 100)
        print()
        print(LINE)
        print(f" Result: {correct} out of {total} correct ({percent}%)")
        print(LINE)

    def update_best_score(self, score):
        if self.best_score is None or score > self.best_score:
            self.best_score = score
            print(f" New best score: {score}!")

    def add_quiz(self):
        print("\n Add a new quiz")
        question = ask_text(" Question: ")
        choices = []
        for i in range(1, 5):
            choices.append(ask_text(f" Choice {i}: "))
        answer = ask_number(" Correct answer (1-4): ", 1, 4)

        self.quizzes.append(Quiz(question, choices, answer))
        self.save()
        print(" Quiz added.")

    def show_quiz_list(self):
        if not self.quizzes:
            print(" There are no quizzes yet. Add one first.")
            return

        print(f"\n Quiz list ({len(self.quizzes)} quizzes)")
        for number, quiz in enumerate(self.quizzes, start=1):
            print(f" {number}. {quiz.question}")
            print(f"    Answer: {quiz.answer}) {quiz.answer_text()}")

    def show_best_score(self):
        if self.best_score is None:
            print(" No quiz has been played yet. Play one to set a best score.")
        else:
            print(f" Best score: {self.best_score} correct")

    def load(self):
        """Read quizzes and best score from the state file, or fall back to defaults."""
        try:
            with open(self.state_file, "r", encoding="utf-8") as file:
                data = json.load(file)
            quizzes, best_score = self.parse_state(data)
        except FileNotFoundError:
            print(" No saved data found. Starting with the default quizzes.\n")
            return
        except (json.JSONDecodeError, UnicodeDecodeError, ValueError) as error:
            print(f" The save file is broken ({error}).")
            print(" Restoring the default quizzes.\n")
            self.quizzes = get_default_quizzes()
            self.best_score = None
            self.save()
            return
        except OSError as error:
            print(f" Could not read the save file ({error}). Using the default quizzes.\n")
            return

        self.quizzes = quizzes
        self.best_score = best_score

    @staticmethod
    def parse_state(data):
        if not isinstance(data, dict):
            raise ValueError("expected a JSON object")
        if not isinstance(data.get("quizzes"), list):
            raise ValueError('"quizzes" must be a list')

        quizzes = [Quiz.from_dict(item) for item in data["quizzes"]]

        best_score = data.get("best_score")
        if best_score is not None and (type(best_score) is not int or best_score < 0):
            raise ValueError('"best_score" must be a whole number or null')

        return quizzes, best_score

    def save(self):
        data = {
            "quizzes": [quiz.to_dict() for quiz in self.quizzes],
            "best_score": self.best_score,
        }
        try:
            with open(self.state_file, "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=2)
        except OSError as error:
            print(f" Could not save to {self.state_file.name} ({error}).")

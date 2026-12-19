import json
from pathlib import Path

from default_quizzes import get_default_quizzes
from input_utils import ask_number, ask_text
from quiz import Quiz

STATE_FILE = Path(__file__).parent / "state.json"

menu_dict = {
    1: 'Play Quiz',
    2: 'Add Quiz',
    3: 'Quiz List',
    4: 'Check Score',
    5: 'Exit'
}


def show_menu():
    print("========================================")
    print(" My Quiz Game")
    print("========================================")
    for key, value in menu_dict.items():
        print(f" {key}. {value}")
    print("========================================")


def play_quiz(quizzes):
    if not quizzes:
        print(" There are no quizzes yet. Add one first.")
        return None

    correct = 0
    for number, quiz in enumerate(quizzes, start=1):
        quiz.display(number)
        choice = ask_number(" Your answer: ", 1, 4)
        if quiz.is_correct(choice):
            print(" Correct!")
            correct += 1
        else:
            print(f" Wrong. The answer is {quiz.answer}) {quiz.answer_text()}.")

    show_result(correct, len(quizzes))
    return correct


def show_result(correct, total):
    percent = round(correct / total * 100)
    print()
    print("========================================")
    print(f" Result: {correct} out of {total} correct ({percent}%)")
    print("========================================")


def add_quiz(quizzes):
    print("\n Add a new quiz")
    question = ask_text(" Question: ")
    choices = []
    for i in range(1, 5):
        choices.append(ask_text(f" Choice {i}: "))
    answer = ask_number(" Correct answer (1-4): ", 1, 4)

    quizzes.append(Quiz(question, choices, answer))
    print(" Quiz added.")


def show_quiz_list(quizzes):
    if not quizzes:
        print(" There are no quizzes yet. Add one first.")
        return

    print(f"\n Quiz list ({len(quizzes)} quizzes)")
    for number, quiz in enumerate(quizzes, start=1):
        print(f" {number}. {quiz.question}")
        print(f"    Answer: {quiz.answer}) {quiz.answer_text()}")


def update_best_score(score, best_score):
    if best_score is None or score > best_score:
        print(f" New best score: {score}!")
        return score
    return best_score


def show_best_score(best_score):
    if best_score is None:
        print(" No quiz has been played yet. Play one to set a best score.")
    else:
        print(f" Best score: {best_score} correct")


def save_state(quizzes, best_score):
    data = {
        "quizzes": [quiz.to_dict() for quiz in quizzes],
        "best_score": best_score,
    }
    with open(STATE_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def main():
    quizzes = get_default_quizzes()
    best_score = None

    while True:
        show_menu()
        choice = ask_number(" Choose: ", 1, len(menu_dict))

        if choice == 1:
            score = play_quiz(quizzes)
            if score is not None:
                best_score = update_best_score(score, best_score)
                save_state(quizzes, best_score)
            print()
            continue

        if choice == 2:
            add_quiz(quizzes)
            save_state(quizzes, best_score)
            print()
            continue

        if choice == 3:
            show_quiz_list(quizzes)
            print()
            continue

        if choice == 4:
            show_best_score(best_score)
            print()
            continue

        print(" Goodbye!")
        break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\n Quiz stopped. Goodbye!")

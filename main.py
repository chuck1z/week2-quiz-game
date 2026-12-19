from default_quizzes import get_default_quizzes
from input_utils import ask_number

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


def main():
    quizzes = get_default_quizzes()

    while True:
        show_menu()
        choice = ask_number(" Choose: ", 1, len(menu_dict))

        if choice == 1:
            play_quiz(quizzes)
            print()
            continue

        if choice == 5:
            print(" Goodbye!")
            break

        print(f" {menu_dict[choice]} is coming soon.\n")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\n Quiz stopped. Goodbye!")

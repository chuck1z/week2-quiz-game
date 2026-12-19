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


def main():
    while True:
        show_menu()
        choice = ask_number(" Choose: ", 1, len(menu_dict))

        if choice == 5:
            print(" Goodbye!")
            break

        print(f" {menu_dict[choice]} is coming soon.\n")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\n Quiz stopped. Goodbye!")

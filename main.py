menu_dict = {
    '1': 'Play Quiz',
    '2': 'Add Quiz',
    '3': 'Quiz List',
    '4': 'Check Score',
    '5': 'Exit'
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
        choice = input(" Choose: ").strip()

        if choice not in menu_dict:
            print(" Invalid input. Enter a number from 1 to 5.\n")
            continue

        if choice == '5':
            print(" Goodbye!")
            break

        print(f" {menu_dict[choice]} is coming soon.\n")


main()

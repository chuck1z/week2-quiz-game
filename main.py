import json

with open('state.json', 'r') as f:
    state = json.load(f)
    
def show_menu():
    menu_dict = {
        '1': 'Play Quiz',
        '2': 'Add Quiz',
        '3': 'Quiz List',
        '4': 'Check Score',
        '5': 'Exit'
    }
    print("========================================")
    print(" My Quiz Game")
    print("========================================")
    for key, value in menu_dict.items():
        print(f" {key}. {value}")
    print("========================================")
    choice = input(" Choose: ")
    # clean choice input
    choice = choice.strip()
    if choice not in ['1', '2', '3', '4', '5']:
        print(" Invalid choice. Please try again.")
        return show_menu()
    print(f" You chose option {menu_dict[choice]}.")
    return choice

show_menu()
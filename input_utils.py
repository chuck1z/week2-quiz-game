def ask_number(prompt, low, high):
    """Keep asking until the user types a whole number between low and high."""
    while True:
        text = input(prompt).strip()

        if text == "":
            print(f" Nothing was entered. Enter a number from {low} to {high}.")
            continue

        try:
            number = int(text)
        except ValueError:
            print(f" Invalid input. Enter a number from {low} to {high}.")
            continue

        if number < low or number > high:
            print(f" Out of range. Enter a number from {low} to {high}.")
            continue

        return number

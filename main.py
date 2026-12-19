from quiz_game import QuizGame


def main():
    game = QuizGame()
    try:
        game.load()
        game.run()
    except (KeyboardInterrupt, EOFError):
        print("\n\n Quiz stopped. Saving and exiting...")
        game.save()
        print(" Goodbye!")


if __name__ == "__main__":
    main()

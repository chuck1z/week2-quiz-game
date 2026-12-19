from quiz_game import QuizGame


def main():
    game = QuizGame()
    try:
        game.run()
    except (KeyboardInterrupt, EOFError):
        print("\n\n Quiz stopped. Goodbye!")


if __name__ == "__main__":
    main()

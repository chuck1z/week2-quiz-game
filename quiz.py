class Quiz:
    """One multiple-choice question. The answer is stored as a number from 1 to 4."""

    def __init__(self, question, choices, answer):
        self.question = question
        self.choices = choices
        self.answer = answer

    def display(self, number=None):
        title = f"Q{number}. {self.question}" if number else self.question
        print(f"\n {title}")
        for i, choice in enumerate(self.choices, start=1):
            print(f"   {i}) {choice}")

    def is_correct(self, choice):
        return choice == self.answer

    def answer_text(self):
        return self.choices[self.answer - 1]

    def to_dict(self):
        return {
            "question": self.question,
            "choices": list(self.choices),
            "answer": self.answer,
        }

    @classmethod
    def from_dict(cls, data):
        """Build a Quiz from saved data. Raises ValueError if the data has the wrong shape."""
        if not isinstance(data, dict):
            raise ValueError("quiz must be an object")

        question = data.get("question")
        choices = data.get("choices")
        answer = data.get("answer")

        if not isinstance(question, str) or not question.strip():
            raise ValueError("question must be non-empty text")
        if not isinstance(choices, list) or len(choices) != 4:
            raise ValueError("choices must be a list of 4 items")
        if not all(isinstance(choice, str) for choice in choices):
            raise ValueError("every choice must be text")
        if type(answer) is not int or not 1 <= answer <= 4:
            raise ValueError("answer must be a number from 1 to 4")

        return cls(question, choices, answer)

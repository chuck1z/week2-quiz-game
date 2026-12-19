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
        return cls(data["question"], data["choices"], data["answer"])

from quiz import Quiz


def get_default_quizzes():
    """Singapore primary math questions (P5-P6 level). Returns a new list each time."""
    return [
        Quiz(
            "3/4 of a number is 27. What is the number?",
            ["36", "20", "32", "108"],
            1,
        ),
        Quiz(
            "The ratio of boys to girls in a class is 3 : 5. "
            "There are 40 pupils. How many girls are there?",
            ["15", "24", "25", "30"],
            3,
        ),
        Quiz(
            "What is 15% of 240?",
            ["24", "36", "32", "40"],
            2,
        ),
        Quiz(
            "A rectangle is 12 cm long and 5 cm wide. What is its perimeter?",
            ["17 cm", "60 cm", "30 cm", "34 cm"],
            4,
        ),
        Quiz(
            "What is the average of 12, 15, 18 and 23?",
            ["17.5", "16", "68", "17"],
            4,
        ),
        Quiz(
            "3 pens cost $4.50. How much do 7 pens cost?",
            ["$10.50", "$9.00", "$10.00", "$31.50"],
            1,
        ),
        Quiz(
            "Express 0.35 as a fraction in its simplest form.",
            ["35/100", "7/20", "3/5", "7/25"],
            2,
        ),
    ]

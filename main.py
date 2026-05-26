import quiz

score = 0

score += quiz.ask_question(
    "What is the capital of Nepal",
    "Kathmandu"
)

score += quiz.ask_question(
    "What is 2 + 2",
    "4"
)

score += quiz.ask_question(
    "Which language are we using",
    "Python"
)

score += quiz.ask_question(
    "What color is the sky",
    "Blue"
)

score += quiz.ask_question(
    "How many days are there in a week",
    "7"
)

quiz.show_score(score, 5)
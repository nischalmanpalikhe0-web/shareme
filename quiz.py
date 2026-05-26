def ask_question(question, answer):
    user = input(question + ": ")

    if user.lower() == answer.lower():
        print("Correct!")
        return 1
    else:
        print("Wrong!")
        return 0


def show_score(score, total):
    print(f"Score: {score}/{total}")
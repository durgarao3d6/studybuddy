from studybuddy.chains import make_quiz


def run_quiz(quiz):
    score = 0
    for q in quiz.questions:
        print(q.question)
        for number, option in enumerate(q.options, 1):
            print(number, option)
        choice = input("Your answer (1-4): ").strip()
        while choice not in ("1", "2", "3", "4"):
            choice = input("Enter a number from 1 to 4: ").strip()
        if int(choice) - 1 == q.correct_index:
            score += 1
        print("Model's answer:", q.options[q.correct_index])
    print(f"Score: {score}/{len(quiz.questions)}")
    return score


if __name__ == "__main__":
    run_quiz(make_quiz(input("Topic: ")))

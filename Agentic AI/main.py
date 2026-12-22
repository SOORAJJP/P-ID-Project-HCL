
from quiz_agent import run_quiz_agent


def main():

    print("====== AI QUIZ GENERATOR ======\n")

    topic = input("Enter quiz topic: ")

    difficulty = input(
        "Enter difficulty (Easy/Intermediate/Hard): "
    )

    number_of_questions = int(
        input("Enter number of questions: ")
    )

    print("\nStarting Quiz Agent...\n")

    quiz = run_quiz_agent(
        topic,
        difficulty,
        number_of_questions
    )

    if quiz is not None:

        print("\n========== FINAL QUIZ ==========\n")
        print(quiz)

    else:

        print("\nUnable to generate a valid quiz.")
        print("Please try again later.")


if __name__ == "__main__":
    main()

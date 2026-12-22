
from quiz_generator import generate_quiz_data

quiz_data = generate_quiz_data(
    "Java",
    "Easy",
    2
)

print("\n========== STRUCTURED QUIZ ==========\n")

for i, question in enumerate(quiz_data["questions"], 1):

    print(f"Question {i}: {question['question']}")

    for label, option in question["options"].items():
        print(f"{label}) {option}")

    print("Correct Answer:", question["correct_answer"])
    print("Explanation:", question["explanation"])
    print()

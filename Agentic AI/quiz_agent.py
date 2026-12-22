
from quiz_generator import generate_quiz, correct_quiz
from quiz_validator import validate_quiz
from quiz_reviewer import review_quiz
from decision_maker import decide_next_action


def run_quiz_agent(topic, difficulty, number_of_questions):

    max_attempts = 3

    quiz = None
    errors = []

    for attempt in range(1, max_attempts + 1):

        print(f"\n========== AGENT ATTEMPT {attempt} ==========")

        # Ask Gemini to recommend the next action
        decision = decide_next_action(
            topic,
            difficulty,
            number_of_questions,
            quiz,
            errors,
            attempt
        )

        print("Gemini Agent Decision:", decision)

        # Enforce the allowed action for the current state
        if attempt == 1:
            decision = "GENERATE"
        else:
            decision = "CORRECT"

        # Execute the selected tool
        if decision == "GENERATE":

            print("Agent action: Generate a new quiz.")

            quiz = generate_quiz(
                topic,
                difficulty,
                number_of_questions
            )

        else:

            print("Agent action: Correct the previous quiz.")

            quiz = correct_quiz(
                topic,
                difficulty,
                number_of_questions,
                quiz,
                errors
            )

        # Check quiz structure
        print("\nAgent action: Run structural validation.")

        structural_result = validate_quiz(
            quiz,
            number_of_questions
        )

        if not structural_result["valid"]:

            errors = structural_result["errors"]

            print("\nStructural validation failed.")

            for error in errors:
                print("-", error)

            continue

        print("Structural validation passed!")

        # Check quiz quality
        print("\nAgent action: Run AI quality review.")

        quality_result = review_quiz(
            topic,
            difficulty,
            quiz
        )

        if quality_result["passed"]:

            print("\nAI quality review passed!")
            print("Agent decision: Accept the quiz.")

            return quiz

        else:

            print("\nAI quality review failed.")

            print(quality_result["feedback"])

            errors = [
                "AI quality review feedback: "
                + quality_result["feedback"]
            ]

            print("\nAgent observation: Quiz needs improvement.")
            print("Agent action: Prepare for correction.")

    print("\nAgent action: Maximum attempts reached.")
    return None

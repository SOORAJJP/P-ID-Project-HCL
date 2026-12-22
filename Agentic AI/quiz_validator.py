
import re


def validate_quiz(quiz_text, expected_count):

    errors = []

    # Split the quiz into individual questions
    questions = re.split(
        r"Question\s+\d+\s*:",
        quiz_text,
        flags=re.IGNORECASE
    )

    # Remove empty entries
    questions = [
        q.strip() for q in questions if q.strip()
    ]

    # Check question count
    if len(questions) != expected_count:
        errors.append(
            f"Expected {expected_count} questions, "
            f"but received {len(questions)}."
        )

    # Store questions to identify duplicates
    seen_questions = set()

    for index, question in enumerate(questions, start=1):

        # Get the actual question text
        question_parts = re.split(
            r"\n\s*A\)",
            question,
            maxsplit=1
        )

        question_text = question_parts[0].strip()

        # Check duplicate questions
        normalized = question_text.lower()

        if normalized in seen_questions:
            errors.append(
                f"Question {index} is duplicated."
            )

        seen_questions.add(normalized)

        # Extract answer options
        options = re.findall(
            r"(?m)^\s*[A-D]\)\s*.+$",
            question
        )

        if len(options) != 4:
            errors.append(
                f"Question {index} must have exactly 4 options."
            )

        # Extract the correct answer
        answer_match = re.search(
            r"Correct Answer:\s*([A-D])\)",
            question,
            flags=re.IGNORECASE
        )

        if not answer_match:
            errors.append(
                f"Question {index} has no valid correct answer."
            )
        else:
            correct_option = answer_match.group(1).upper()

            option_labels = re.findall(
                r"(?m)^\s*([A-D])\)\s*.+$",
                question
            )

            if correct_option not in option_labels:
                errors.append(
                    f"Question {index} has an answer "
                    "that does not match its options."
                )

        # Check explanation
        if not re.search(
            r"Explanation:\s*\S",
            question,
            flags=re.IGNORECASE
        ):
            errors.append(
                f"Question {index} has no explanation."
            )

    # Return validation result
    return {
        "valid": len(errors) == 0,
        "errors": errors
    }


# Test the validator independently
if __name__ == "__main__":

    sample_quiz = """
    Question 1: What is Java?

    A) Programming language
    B) Operating system
    C) Database
    D) Web browser

    Correct Answer: A) Programming language
    Explanation: Java is a programming language.
    """

    result = validate_quiz(sample_quiz, 1)

    print("\n========== VALIDATION RESULT ==========")

    if result["valid"]:
        print("Quiz is valid!")
    else:
        print("Quiz has errors:")
        for error in result["errors"]:
            print("-", error)

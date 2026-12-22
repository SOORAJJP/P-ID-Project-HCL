
from quiz_validator import validate_quiz

# Deliberately invalid quiz:
# It has only two options and no explanation.

invalid_quiz = """
Question 1: Who founded the Maurya Empire?

A) Ashoka
B) Chandragupta Maurya

Correct Answer: B) Chandragupta Maurya
"""

result = validate_quiz(invalid_quiz, 1)

print("\n========== VALIDATION FAILURE TEST ==========")

if result["valid"]:
    print("Unexpected: Quiz passed validation.")
else:
    print("Expected result: Quiz failed validation.")

    print("\nDetected errors:")

    for error in result["errors"]:
        print("-", error)

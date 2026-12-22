
from quiz_generator import correct_quiz
from quiz_validator import validate_quiz

# Deliberately invalid quiz
invalid_quiz = """
Question 1: Who founded the Maurya Empire?

A) Ashoka
B) Chandragupta Maurya

Correct Answer: B) Chandragupta Maurya
"""

# Step 1: Validate the original quiz
validation_result = validate_quiz(invalid_quiz, 1)

print("\n========== ORIGINAL VALIDATION ==========")

for error in validation_result["errors"]:
    print("-", error)

# Step 2: Ask Gemini to correct the quiz
print("\n========== GEMINI CORRECTION ==========")

corrected_quiz = correct_quiz(
    "Indian History",
    "Easy",
    1,
    invalid_quiz,
    validation_result["errors"]
)

print(corrected_quiz)
if corrected_quiz is None:
    print("\nCorrection failed. Please try again.")
    exit()

# Step 3: Validate the corrected quiz
print("\n========== FINAL VALIDATION ==========")

final_result = validate_quiz(corrected_quiz, 1)

if final_result["valid"]:
    print("Success! Corrected quiz passed validation.")
else:
    print("Corrected quiz still has errors:")

    for error in final_result["errors"]:
        print("-", error)

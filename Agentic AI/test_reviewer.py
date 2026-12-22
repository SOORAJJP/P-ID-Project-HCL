
from quiz_reviewer import review_quiz

sample_quiz = """
Question 1: Who founded the Maurya Empire?

A) Ashoka
B) Chandragupta Maurya
C) Bindusara
D) Harsha

Correct Answer: B) Chandragupta Maurya

Explanation: Chandragupta Maurya founded the Maurya Empire.
"""

result = review_quiz(
    "Indian History",
    "Easy",
    sample_quiz
)

print("\n========== AI REVIEW RESULT ==========")

if result["passed"]:
    print("Quiz passed the AI quality review!")
else:
    print("Quiz failed the AI quality review!")

print("\nFeedback:")
print(result["feedback"])

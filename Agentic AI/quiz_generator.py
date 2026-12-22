import json
import os
from dotenv import load_dotenv
from google import genai

# Load the API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Create Gemini client
client = genai.Client(api_key=api_key)


def generate_quiz(topic, difficulty, number_of_questions):

    # Instructions given to Gemini
    prompt = f"""
    You are an expert quiz generator.

    Generate {number_of_questions} multiple-choice questions
    about {topic}.

    Difficulty level: {difficulty}

    Follow these rules:
    1. Generate exactly {number_of_questions} questions.
    2. Each question must have exactly four options.
    3. Only one option must be correct.
    4. Provide the correct answer.
    5. Give a short explanation for each answer.

    Use this format:

    Question 1: [Question]

    A) [Option]
    B) [Option]
    C) [Option]
    D) [Option]

    Correct Answer: [Option]
    Explanation: [Explanation]

    Repeat for all questions.
    """

    # Send instructions to Gemini
    response = client.interactions.create(
        model="gemini-3.8-flash",
        input=prompt
    )

    # Return generated quiz
    return response.output_text


# Test the quiz generator
if __name__ == "__main__":

    topic = "Java"
    difficulty = "Intermediate"
    number_of_questions = 5

    quiz = generate_quiz(
        topic,
        difficulty,
        number_of_questions
    )

    print("\n========== GENERATED QUIZ ==========\n")
    print(quiz)


def correct_quiz(topic, difficulty, number_of_questions, previous_quiz, errors):

    error_text = "\n".join(errors)

    prompt = f"""
    You are an expert quiz correction assistant.

    The following quiz was generated but failed validation.

    Topic: {topic}
    Difficulty: {difficulty}
    Required number of questions: {number_of_questions}

    Previous quiz:
    {previous_quiz}

    Validation errors:
    {error_text}

    Your task:
    1. Correct all the validation errors.
    2. Preserve good questions wherever possible.
    3. Generate exactly {number_of_questions} questions.
    4. Each question must have exactly four options.
    5. Provide one correct answer for each question.
    6. Provide an explanation for each answer.

    Use this exact format:

    Question 1: [Question]

    A) [Option]
    B) [Option]
    C) [Option]
    D) [Option]

    Correct Answer: [Option]
    Explanation: [Explanation]

    Return only the corrected quiz.
    """

    print("Sending correction request to Gemini...")

    try:
        response = client.interactions.create(
            model="gemini-3.8-flash",
            input=prompt,
            timeout=60
        )

        print("Gemini correction completed!")

        return response.output_text

    except Exception as e:
        print("\nGemini correction request failed.")
        print("Error:", e)

        return None
    
def generate_quiz_data(topic, difficulty, number_of_questions):

    prompt = f"""
    Generate exactly {number_of_questions} multiple-choice
    questions about {topic}.

    Difficulty: {difficulty}

    Each question must have:
    - question: question text
    - options: exactly four options, labelled A, B, C, D
    - correct_answer: only the option letter (A, B, C, or D)
    - explanation: a short explanation

    Return ONLY valid JSON in this format:

    {{
        "questions": [
            {{
                "question": "Sample question?",
                "options": {{
                    "A": "Option one",
                    "B": "Option two",
                    "C": "Option three",
                    "D": "Option four"
                }},
                "correct_answer": "B",
                "explanation": "Explanation here."
            }}
        ]
    }}

    Do not include Markdown or code fences.
    """

    print("Generating structured quiz...")

    response = client.interactions.create(
        model="gemini-3.8-flash",
        input=prompt
    )

    result = response.output_text.strip()

    # Remove code fences if Gemini includes them
    if result.startswith("```"):
        result = result.replace("```json", "")
        result = result.replace("```", "").strip()

    quiz_data = json.loads(result)

    return quiz_data



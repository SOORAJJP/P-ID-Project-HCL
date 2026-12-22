
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)


def review_quiz(topic, difficulty, quiz):

    prompt = f"""
    You are an expert quiz quality reviewer.

    Review the following quiz carefully.

    Topic: {topic}
    Difficulty: {difficulty}

    Quiz:
    {quiz}

    Check the following:
    1. Are the correct answers factually accurate?
    2. Are the questions relevant to the topic?
    3. Is the difficulty appropriate?
    4. Are the questions clear and unambiguous?

    If all questions pass these checks, return:

    PASS

    If any question has a problem, return:

    FAIL
    Followed by a numbered list of the problems
    and suggested corrections.

    Do not return anything else before PASS or FAIL.
    """

    response = client.interactions.create(
        model="gemini-3.8-flash",
        input=prompt
    )

    review = response.output_text.strip()

    if review.startswith("PASS"):
        return {
            "passed": True,
            "feedback": "Quiz passed AI quality review."
        }

    return {
        "passed": False,
        "feedback": review
    }


from dotenv import load_dotenv
import os
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def decide_next_action(
    topic,
    difficulty,
    number_of_questions,
    previous_quiz,
    validation_errors,
    attempt
):

    prompt = f"""
    You are the decision-making component of an AI quiz agent.

    User requirements:
    Topic: {topic}
    Difficulty: {difficulty}
    Number of questions: {number_of_questions}

    Current attempt: {attempt}
    Maximum attempts: 3

    Previous quiz:
    {previous_quiz}

    Validation errors:
    {validation_errors}

    Decide the next action.

    Available actions:

    GENERATE:
    Use when no quiz has been generated yet.

    CORRECT:
    Use when a quiz exists but has validation errors.

    STOP:
    Use when the quiz is valid or the maximum attempts are reached.

    Return ONLY one of these words:
    GENERATE
    CORRECT
    STOP
    """

    response = client.interactions.create(
        model="gemini-3.8-flash",
        input=prompt
    )

    decision = response.output_text.strip().upper()

    if decision not in ["GENERATE", "CORRECT", "STOP"]:
        return "STOP"

    return decision

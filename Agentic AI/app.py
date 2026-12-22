
import streamlit as st
from quiz_generator import generate_quiz_data
from quiz_validator import validate_quiz

st.set_page_config(
    page_title="AI Quiz Agent",
    page_icon="🧠",
    layout="centered"
)

st.title("🧠 AI Quiz Agent")
st.write("Generate and attempt AI-powered quizzes!")

# Initialize session state
if "quiz_data" not in st.session_state:
    st.session_state.quiz_data = None

if "submitted" not in st.session_state:
    st.session_state.submitted = False


# Quiz generation section
st.header("Generate Your Quiz")

topic = st.text_input("Enter Quiz Topic")

difficulty = st.selectbox(
    "Select Difficulty",
    ["Easy", "Intermediate", "Hard"]
)

number_of_questions = st.number_input(
    "Number of Questions",
    min_value=1,
    max_value=10,
    value=2
)


if st.button("Generate Quiz"):

    if not topic.strip():
        st.warning("Please enter a quiz topic.")

    else:
        try:
            with st.spinner("AI Agent is generating your quiz..."):

                quiz_data = generate_quiz_data(
                    topic,
                    difficulty,
                    number_of_questions
                )

                questions = quiz_data.get("questions", [])

                if len(questions) != number_of_questions:
                    raise ValueError("Incorrect number of questions.")

                for question in questions:

                    if (
                        not isinstance(question.get("question"), str)
                        or not question["question"].strip()
                    ):
                        raise ValueError("Invalid question text.")

                    if (
                        not isinstance(question.get("options"), dict)
                        or set(question["options"].keys())
                        != {"A", "B", "C", "D"}
                    ):
                        raise ValueError("Each question must have four options.")

                    if any(
                        not isinstance(question["options"][key], str)
                        or not question["options"][key].strip()
                        for key in ["A", "B", "C", "D"]
                    ):
                        raise ValueError("An option is empty or invalid.")

                    if question.get("correct_answer") not in [
                        "A", "B", "C", "D"
                    ]:
                        raise ValueError("Invalid correct answer.")

                    if (
                        not isinstance(question.get("explanation"), str)
                        or not question["explanation"].strip()
                    ):
                        raise ValueError("Missing explanation.")

                st.session_state.quiz_data = quiz_data
                st.session_state.submitted = False

            st.success("Quiz generated successfully!")

        except Exception as e:
            st.error(f"Quiz generation failed: {e}")


# Display quiz
if st.session_state.quiz_data is not None:

    st.divider()
    st.header("Attempt Your Quiz")

    questions = st.session_state.quiz_data["questions"]

    if not st.session_state.submitted:

        with st.form("quiz_form"):

            answers = []

            for i, question in enumerate(questions):

                st.subheader(
                    f"Question {i + 1}: {question['question']}"
                )

                selected = st.radio(
                    "Choose your answer:",
                    options=["A", "B", "C", "D"],
                    format_func=lambda x, q=question:
                        f"{x}) {q['options'][x]}",
                    key=f"answer_{i}"
                )

                answers.append(selected)

                st.divider()

            submitted = st.form_submit_button("Submit Quiz")

        if submitted:

            st.session_state.user_answers = answers
            st.session_state.submitted = True
            st.rerun()

    # Display results
    else:

        user_answers = st.session_state.user_answers

        score = 0

        for i, question in enumerate(questions):

            if user_answers[i] == question["correct_answer"]:
                score += 1

        st.header("Your Quiz Results")

        st.metric(
            "Your Score",
            f"{score} / {len(questions)}"
        )

        percentage = (score / len(questions)) * 100

        st.write(f"Percentage: {percentage:.1f}%")

        for i, question in enumerate(questions):

            correct = question["correct_answer"]
            selected = user_answers[i]

            st.subheader(f"Question {i + 1}")

            st.write(question["question"])

            if selected == correct:
                st.success(f"Correct! Your answer: {selected}")
            else:
                st.error(
                    f"Incorrect. Your answer: {selected}. "
                    f"Correct answer: {correct}"
                )

            st.info(
                f"Explanation: {question['explanation']}"
            )

        if st.button("Generate Another Quiz"):

            st.session_state.quiz_data = None
            st.session_state.submitted = False
            st.rerun()

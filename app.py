import streamlit as st
from quiz_generator import generate_quiz

# Page configuration
st.set_page_config(
    page_title="Notes to Quiz Generator",
    page_icon="📚",
    layout="centered"
)

# Initialize session state
if "quiz" not in st.session_state:
    st.session_state.quiz = []

if "submitted" not in st.session_state:
    st.session_state.submitted = False
    
if "user_answers" not in st.session_state:
    st.session_state.user_answers = {}    

# Application heading
st.title("📚 Notes to Quiz Generator")

st.subheader("Convert your study notes into MCQs")

st.write(
    "Enter your study notes below and generate "
    "multiple-choice questions automatically."
)

st.divider()

# Notes input
notes = st.text_area(
    "📝 Enter Your Study Notes",
    height=220,
    placeholder="Paste your study notes here..."
)

# Number of questions
number = st.selectbox(
    "Select Number of Questions",
    [3, 5, 7, 10]
)

# Generate quiz button
if st.button("✨ Generate Quiz", use_container_width=True):

    if len(notes.strip()) < 50:
        st.warning("Please enter more study notes.")

    else:
        quiz = generate_quiz(notes, number)

        if not quiz:
            st.error(
                "Not enough suitable keywords found. "
                "Please enter more detailed notes."
            )

        else:
            st.session_state.quiz = quiz
            st.session_state.submitted = False

            # Clear previous answers
            for key in list(st.session_state.keys()):
                if key.startswith("answer_"):
                    del st.session_state[key]

            st.success("Quiz generated successfully!")

# Display quiz
if st.session_state.quiz:

    st.divider()
    st.header("🧠 Your Quiz")

    quiz = st.session_state.quiz

   # Display quiz
if st.session_state.quiz:

    st.divider()
    st.header("🧠 Your Quiz")

    quiz = st.session_state.quiz
    user_answers = {}

    with st.form("quiz_form"):

        for i, item in enumerate(quiz):

            st.write(
                f"**Question {i + 1}:** {item['question']}"
            )

            user_answers[i] = st.radio(
                "Select your answer:",
                options=item["options"],
                index=None,
                key=f"answer_{i}"
            )

            st.divider()

        submit = st.form_submit_button(
            "Submit Quiz",
            use_container_width=True
        )

    if submit:

        if any(answer is None for answer in user_answers.values()):
            st.warning("Please answer all questions.")

        else:
            st.session_state.user_answers = user_answers
            st.session_state.submitted = True
            st.rerun()
    # Display results
    if st.session_state.submitted:

        score = 0

        for i, item in enumerate(quiz):

            
            selected = st.session_state.user_answers.get(i)

            if selected == item["answer"]:
                score += 1

        total = len(quiz)
        percentage = (score / total) * 100

        st.divider()
        st.header("🏆 Quiz Result")

        st.metric("Your Score", f"{score}/{total}")

        st.metric(
            "Percentage",
            f"{percentage:.2f}%"
        )

        if percentage >= 80:
            st.success("Excellent Performance!")

        elif percentage >= 50:
            st.info("Good Performance! Keep Practicing.")

        else:
            st.warning("Keep Learning and Try Again!")

        st.subheader("Correct Answers")

        for i, item in enumerate(quiz):

            selected = st.session_state.get(f"answer_{i}")

            st.write(f"Question {i + 1}")

            st.write(f"Your Answer: {selected}")

            st.write(f"Correct Answer: {item['answer']}")

            if selected == item["answer"]:
                st.success("Correct Answer")
            else:
                st.error("Incorrect Answer")

        if st.button("🔄 Create New Quiz"):
            st.session_state.quiz = []
            st.session_state.submitted = False
            st.rerun()
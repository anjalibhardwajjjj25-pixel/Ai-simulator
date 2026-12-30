import streamlit as st
import pymongo
import os
import sys

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Interview Simulator",
    page_icon="🎤",
    layout="wide"
)

# ---------------- IMPORT QUESTION BANK ----------------

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from question_bank import get_questions


# ---------------- NEON PURPLE GLASSMORPHISM DESIGN ----------------

st.markdown("""
<style>

/* Background */
.stApp {
    background:
        radial-gradient(circle at 15% 20%, #30205f 0%, transparent 40%),
        radial-gradient(circle at 85% 80%, #25105c 0%, transparent 40%),
        linear-gradient(135deg, #080b20, #17102e, #090d20);
    color: white;
}

/* Remove unnecessary top spacing */
.block-container {
    padding-top: 0.5rem !important;
    padding-bottom: 1rem !important;
    max-width: 1100px;
}

/* Transparent Header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Main Title */
.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: 800;
    color: white;
    text-shadow: 0 0 15px #a855f7;
    margin-top: 0;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #b9b5d5;
    margin-bottom: 25px;
}

/* Glass Cards */
.glass-card {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(170,120,255,0.35);
    border-radius: 20px;
    padding: 25px;
    margin-bottom: 22px;
    box-shadow: 0 0 22px rgba(130,70,255,0.15);
}

/* Question Box */
.question-box {
    background: rgba(145,80,255,0.10);
    border: 1px solid rgba(170,120,255,0.4);
    border-radius: 15px;
    padding: 20px;
    color: #eee6ff;
    font-size: 19px;
    font-weight: 600;
    margin: 15px 0;
}

/* Text Area Label */
.stTextArea label {
    color: #e5dcff !important;
}

/* Text Area Background and Typing Text */
[data-testid="stTextArea"] textarea {
    background: #ffffff !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    border: 1px solid #7651bd !important;
    border-radius: 12px !important;
    caret-color: #000000 !important;
    opacity: 1 !important;
}

/* Placeholder */
[data-testid="stTextArea"] textarea::placeholder {
    color: #777777 !important;
    -webkit-text-fill-color: #777777 !important;
    opacity: 1 !important;
}

/* Text Area Focus */
[data-testid="stTextArea"] textarea:focus {
    background: #ffffff !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    border: 1px solid #b56cff !important;
    box-shadow: 0 0 12px #874bff !important;
}

/* Buttons */
.stButton button {
    width: 100%;
    border: none;
    border-radius: 12px;
    padding: 12px;
    color: white;
    font-weight: bold;
    background: linear-gradient(90deg,#7045ff,#b34dff);
    box-shadow: 0 0 15px rgba(155,80,255,0.4);
    transition: 0.3s;
}

/* Button Hover */
.stButton button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 25px #a855f7;
    color: white;
}

/* Progress Bar */
.stProgress > div > div > div > div {
    background: linear-gradient(90deg,#7045ff,#21d4fd);
}

/* Result Heading */
.result-heading {
    text-align: center;
    color: #c084fc;
    text-shadow: 0 0 15px #a855f7;
}

</style>
""", unsafe_allow_html=True)


# ---------------- LOGIN VERIFICATION ----------------

if not st.session_state.get("user"):
    st.error("⚠️ First Login!")
    st.stop()


# ---------------- MONGODB CONNECTION ----------------

@st.cache_resource
def get_database():

    conn = pymongo.MongoClient(
        st.secrets["mongo"]["uri"],
        serverSelectionTimeoutMS=5000
    )

    conn.admin.command("ping")

    mydb = conn["iter"]
    table = mydb["user_info"]

    return table


try:
    table = get_database()

except Exception as e:
    st.error(
        f"Database connection failed: {type(e).__name__}: {e}"
    )
    st.stop()


# ---------------- FETCH USER ----------------

user = table.find_one({
    "user_name": st.session_state["user"]
})

if user is None:
    st.error("User not found!")
    st.stop()

domain = user.get("domain", "")

if not domain:
    st.error("Your profile domain is missing. Please update your profile.")
    st.stop()


# ---------------- INITIALIZE QUESTIONS ----------------

if "questions" not in st.session_state:
    st.session_state.questions = get_questions(domain)

questions = st.session_state.questions

if not questions:
    st.error("No questions available for this domain.")
    st.stop()

if "q_index" not in st.session_state:
    st.session_state.q_index = 0

if st.session_state.q_index < 0:
    st.session_state.q_index = 0

if st.session_state.q_index >= len(questions):
    st.session_state.q_index = len(questions) - 1

if "answers" not in st.session_state:
    st.session_state.answers = [""] * len(questions)

if "test_id" not in st.session_state:
    st.session_state.test_id = 0

if "test_submitted" not in st.session_state:
    st.session_state.test_submitted = False


# ---------------- PAGE HEADING ----------------

st.markdown("""
<div class="main-title">🎤 AI Interview Simulator</div>
<div class="subtitle">
Practice your technical skills and improve your interview performance
</div>
""", unsafe_allow_html=True)

st.markdown(
    f"<p style='text-align:center;color:#c084fc;'>"
    f"💻 Your Selected Domain: {domain}</p>",
    unsafe_allow_html=True
)


# ---------------- INTERVIEW QUESTIONS ----------------

if not st.session_state.get("test_submitted", False):

    progress = (st.session_state.q_index + 1) / len(questions)
    progress = max(0.0, min(1.0, progress))

    st.subheader(
        f"📝 Question {st.session_state.q_index + 1} of {len(questions)}"
    )

    st.progress(progress)

    current = st.session_state.q_index

    st.markdown(
        f'<div class="question-box">{questions[current]["question"]}</div>',
        unsafe_allow_html=True
    )

    st.session_state.answers[current] = st.text_area(
        "✍️ Write Your Answer",
        value=st.session_state.answers[current],
        height=200,
        key=f"answer_{st.session_state.test_id}_{current}"
    )

    # Previous and Next Buttons

    col1, col2 = st.columns(2)

    with col1:
        if st.button("⬅ Previous", disabled=current == 0):
            st.session_state.q_index -= 1
            st.rerun()

    with col2:
        if current < len(questions) - 1:
            if st.button("Next ➡"):
                st.session_state.q_index += 1
                st.rerun()


    # ---------------- SUBMIT TEST ----------------

    if current == len(questions) - 1:

        if st.button("✅ SUBMIT TEST"):

            expected_answers = []
            user_answers = []

            for q in questions:
                expected_answers.append(q["answer"])

            for a in st.session_state.answers:
                if a.strip() == "":
                    user_answers.append(" ")
                else:
                    user_answers.append(a)

            try:
                tfidf = TfidfVectorizer()

                expected_vectors = tfidf.fit_transform(expected_answers)
                user_vectors = tfidf.transform(user_answers)

                similarity = cosine_similarity(
                    expected_vectors,
                    user_vectors
                )

                scores = []

                for i in range(len(questions)):
                    scores.append(similarity[i][i] * 100)

                percentage = sum(scores) / len(questions)

                st.session_state["question_scores"] = scores
                st.session_state["final_score"] = percentage
                st.session_state["result_user_answers"] = user_answers
                st.session_state["interview_score"] = percentage
                st.session_state["test_submitted"] = True

                st.rerun()

            except ValueError:
                st.error(
                    "Unable to calculate the score. "
                    "Please check the expected answers in question_bank.py."
                )


# ---------------- DISPLAY RESULT ----------------

if st.session_state.get("test_submitted", False):

    st.markdown(
        "<h2 class='result-heading'>📊 Interview Result</h2>",
        unsafe_allow_html=True
    )

    for i, score in enumerate(st.session_state["question_scores"]):
        st.success(f"Question {i+1} Score: {score:.2f}%")

    percentage = st.session_state["final_score"]

    st.markdown(
        f"""
        <h1 style='text-align:center;color:#c084fc;
        font-size:55px;text-shadow:0 0 15px #a855f7;'>
        {percentage:.2f}%
        </h1>
        <p style='text-align:center;color:#b9b5d5;'>
        Your Final Interview Score
        </p>
        """,
        unsafe_allow_html=True
    )

    st.progress(max(0.0, min(100.0, percentage)) / 100)

    if percentage >= 90:
        st.balloons()
        st.success("🏆 Excellent Performance")

    elif percentage >= 75:
        st.success("😊 Very Good Performance")

    elif percentage >= 60:
        st.info("🙂 Good Performance")

    elif percentage >= 40:
        st.warning("😐 Average Performance")

    else:
        st.error("📚 Need Improvement")


    # ---------------- CORRECT ANSWERS ----------------

    with st.expander("📖 VIEW CORRECT ANSWERS"):

        for i, q in enumerate(questions):

            st.markdown(f"### Question {i+1}")

            st.write("**Question:**")
            st.write(q["question"])

            st.write("**Your Answer:**")
            st.write(
                st.session_state["result_user_answers"][i]
            )

            st.write("**Expected Answer:**")
            st.write(q["answer"])

            st.divider()


    # ---------------- START NEW TEST ----------------

    if st.button("🔄 START NEW TEST"):

        st.session_state.pop("questions", None)
        st.session_state.pop("answers", None)
        st.session_state.pop("q_index", None)

        st.session_state.pop("question_scores", None)
        st.session_state.pop("final_score", None)
        st.session_state.pop("result_user_answers", None)
        st.session_state.pop("interview_score", None)

        st.session_state["test_submitted"] = False

        st.session_state["test_id"] += 1

        st.session_state["questions"] = get_questions(domain)

        st.session_state["answers"] = [
            ""
        ] * len(st.session_state.questions)

        st.session_state["q_index"] = 0

        st.rerun()
import streamlit as st
import PyPDF2
import docx

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="CV Analyzer",
    page_icon="📊",
    layout="wide"
)

# ---------------- NEON PURPLE DESIGN ----------------

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(circle at 15% 20%, #30205f 0%, transparent 40%),
        radial-gradient(circle at 85% 80%, #25105c 0%, transparent 40%),
        linear-gradient(135deg, #080b20, #17102e, #090d20);
    color: white;
}

.block-container {
    padding-top: 0.5rem !important;
    padding-bottom: 1rem !important;
    max-width: 1100px;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: 800;
    color: white;
    text-shadow: 0 0 15px #a855f7;
    margin-top: 5px;
    margin-bottom: 8px;
}

.subtitle {
    text-align: center;
    color: #b9b5d5;
    margin-bottom: 25px;
}

h2, h3 {
    color: #48d8ff !important;
}

.stFileUploader label {
    color: #e5dcff !important;
}

.stFileUploader section {
    background: rgba(255,255,255,0.06);
    border: 1px dashed #9561e8;
    border-radius: 15px;
}

.stButton > button {
    width: 100%;
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 12px;
    padding: 12px;
    color: white;
    font-weight: bold;
    background: linear-gradient(90deg,#7045ff,#b34dff);
    box-shadow: 0 0 15px rgba(155,80,255,0.4);
    transition: 0.3s;
}

.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 25px #a855f7;
    color: white;
}

.stProgress > div > div > div > div {
    background: linear-gradient(90deg,#7045ff,#21d4fd);
}

.stMarkdown, .stText {
    color: white;
}

[data-testid="stExpander"] {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(170,120,255,0.35);
    border-radius: 15px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- PAGE HEADING ----------------

st.markdown("""
<div class="main-title">
    📊 CV Analyzer
</div>

<div class="subtitle">
    Upload your resume and discover your technical skills
</div>
""", unsafe_allow_html=True)


# ---------------- UPLOAD SECTION ----------------

st.subheader("📄 Upload Your Resume")

f = st.file_uploader(
    "Choose your CV",
    type=["pdf", "docx"]
)


# ---------------- AI ANALYZER ----------------

if f is not None:

    if st.button("🚀 AI ANALYZER"):

        text = ""

        try:

            # Read PDF
            if f.name.lower().endswith(".pdf"):

                reader = PyPDF2.PdfReader(f)

                for p in reader.pages:
                    page_text = p.extract_text()

                    if page_text:
                        text += page_text + "\n"

            # Read DOCX
            elif f.name.lower().endswith(".docx"):

                doc = docx.Document(f)

                text = "\n".join(
                    [p.text for p in doc.paragraphs]
                )

            text = text.lower()

            # ---------------- EXTRACTED TEXT ----------------

            with st.expander("📄 VIEW EXTRACTED RESUME TEXT"):

                st.text(
                    text if text.strip()
                    else "No readable text found in this file."
                )

            # ---------------- SKILLS ----------------

            skills = {
                "javascript": 8,
                "python": 20,
                "java": 15,
                "sql": 15,
                "react": 10,
                "flask": 10,
                "html": 10,
                "css": 10,
                "machine learning": 20,
                "mongodb": 10,
                "postgresql": 10,
                "django": 10,
                "node.js": 10,
                "typescript": 9,
                "html5": 10,
                "css3": 7
            }

            raw_score = 0
            found = []

            for k, v in skills.items():

                if k in text:
                    raw_score += v
                    found.append(k)

            # ---------------- RESUME SCORE OUT OF 100 ----------------

            maximum_score = sum(skills.values())

            score = round(
                (raw_score / maximum_score) * 100
            )

            score = max(0, min(score, 100))

            # ---------------- RESUME SCORE ----------------

            st.subheader("⭐ Resume Score")

            st.markdown(
                f"""
                <h1 style='text-align:center;
                color:#c084fc;
                font-size:55px;
                text-shadow:0 0 15px #a855f7;'>
                {score}/100
                </h1>
                """,
                unsafe_allow_html=True
            )

            st.progress(score / 100)

            st.session_state["resume_score"] = score

            # ---------------- SKILLS FOUND ----------------

            st.subheader("💡 Skills Found")

            if found:

                st.write(
                    " | ".join(
                        ["✅ " + skill.upper() for skill in found]
                    )
                )

            else:
                st.warning("No matching technical skills found.")

            # ---------------- SUGGESTIONS ----------------

            suggestions = []

            if "python" not in found:
                suggestions.append("Learn Python")

            if "sql" not in found:
                suggestions.append("Learn SQL")

            if "flask" not in found:
                suggestions.append("Learn Flask")

            if len(found) < 3:
                suggestions.append("Add more technical skills")

            st.subheader("🎯 Suggestions")

            if suggestions:

                for suggestion in suggestions:
                    st.write("✨ " + suggestion)

            else:

                st.success(
                    "Great! Your resume contains the key skills "
                    "checked by this analyzer."
                )

        except Exception as e:

            st.error(f"Unable to analyze resume: {e}")
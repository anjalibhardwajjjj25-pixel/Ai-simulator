import streamlit as st

st.set_page_config(
    page_title="AI Career Platform",
    page_icon="🤖",
    layout="wide"
)

# ---------------- CSS DESIGN ----------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background:
        radial-gradient(circle at 20% 20%, #30205b, transparent 40%),
        radial-gradient(circle at 80% 80%, #24104c, transparent 40%),
        #0b1025;
    color: white;
}

/* Hide default header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Main title */
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 900;
    letter-spacing: 2px;
    background: linear-gradient(
        90deg, #36d9ff, #8b5cf6, #d946ef
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 0 12px #673cff);
    margin-top: 35px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #c7c5dc;
    font-size: 17px;
    margin-top: 15px;
    letter-spacing: 1px;
}

/* Glass cards */
.glass-card {
    background: rgba(255, 255, 255, 0.07);
    backdrop-filter: blur(15px);
    -webkit-backdrop-filter: blur(15px);
    border: 1px solid rgba(139, 92, 246, 0.35);
    border-radius: 22px;
    padding: 30px 25px;
    min-height: 220px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    transition: all 0.3s ease;
    margin-top: 20px;
}

/* Hover effect */
.glass-card:hover {
    transform: translateY(-7px);
    border-color: #8b5cf6;
    box-shadow: 0 0 25px rgba(139,92,246,0.4);
}

/* Card headings */
.card-heading {
    color: #ffffff;
    font-size: 25px;
    font-weight: bold;
    margin-bottom: 15px;
}

/* Card description */
.card-description {
    color: #c7c5dc;
    font-size: 16px;
    line-height: 1.7;
}

/* Bottom tagline */
.tagline {
    text-align: center;
    color: #42d9ff;
    font-size: 13px;
    letter-spacing: 4px;
    margin-top: 50px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HOME PAGE ----------------

st.markdown("""
<div class="main-title">
    🤖 AI CAREER PLATFORM
</div>

<div class="subtitle">
    AI Interview Simulator & Resume Assessment Platform
</div>
""", unsafe_allow_html=True)


st.markdown("<br>", unsafe_allow_html=True)


# ---------------- FEATURE CARDS ----------------

col1, col2 = st.columns(2, gap="large")

# ---------------- FEATURE CARDS ----------------

col1, col2 = st.columns(2, gap="large")

with col1:
    st.html("""
    <div class="glass-card">
        <div class="card-heading">
            🎤 AI Interview Simulator
        </div>
        <div class="card-description">
            Practice technical and HR interview questions
            using AI. Improve your confidence and prepare
            for your dream job.
        </div>
    </div>
    """)

with col2:
    st.html("""
    <div class="glass-card">
        <div class="card-heading">
            📄 Resume Assessment
        </div>
        <div class="card-description">
            Upload your resume, analyze your skills,
            receive AI-based feedback and discover
            opportunities for improvement.
        </div>
    </div>
    """)


# ---------------- FOOTER ----------------

st.markdown("""
<div class="tagline">
    PREPARE • PRACTICE • IMPROVE • SUCCEED
</div>
""", unsafe_allow_html=True)
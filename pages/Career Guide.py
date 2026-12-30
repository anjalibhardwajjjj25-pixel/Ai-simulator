import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(
    page_title="Career Recommendation",
    page_icon="🎯",
    layout="wide"
)

# Neon Purple Glassmorphism Design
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
    background: transparent !important;
    height: 0rem !important;
}

[data-testid="stDecoration"] {
    display: none !important;
}

.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: 800;
    color: white;
    text-shadow: 0 0 15px #a855f7;
    margin-bottom: 10px;
}

.subtitle {
    text-align: center;
    color: #b9b5d5;
    margin-bottom: 25px;
}

/* Text Area - White Background and Black Text */
.stTextArea label {
    color: #e5dcff !important;
}

[data-testid="stTextArea"] textarea {
    background: #ffffff !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    border: 1px solid #7651bd !important;
    border-radius: 12px !important;
    caret-color: #000000 !important;
    opacity: 1 !important;
}

[data-testid="stTextArea"] textarea::placeholder {
    color: #777777 !important;
    -webkit-text-fill-color: #777777 !important;
    opacity: 1 !important;
}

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

.stButton button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 25px #a855f7;
    color: white;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border: 1px solid rgba(170,120,255,0.35);
    border-radius: 12px;
    overflow: hidden;
}

</style>
""", unsafe_allow_html=True)


# Heading
st.markdown("""
<div class="main-title">🎯 Career Recommendation AI Guide</div>
<div class="subtitle">
Discover career paths that match your technical skills
</div>
""", unsafe_allow_html=True)


# Career Dataset
data = {
    "career": [
        "Web Developer",
        "AI Engineer",
        "Data Scientist",
        "UI/UX Designer"
    ],
    "Required_Skill": [
        "html css javascript react",
        "python deep learning nlp tensorflow",
        "python statistics machine learning data visualization",
        "design thinking figma ux research creativity"
    ]
}

df = pd.DataFrame(data)


# User Input
st.subheader("💡 Enter Your Skills")

user_input = st.text_area(
    "Your technical and professional skills",
    placeholder="Example: Python, Machine Learning, SQL, HTML...",
    height=130
)


# Career Recommendation
if st.button("🚀 FIND MY CAREER"):

    if user_input.strip() == "":
        st.warning("Please enter your skills.")

    else:

        # TF-IDF
        v = TfidfVectorizer()

        skill_matrix = v.fit_transform(
            df["Required_Skill"]
        )

        user_vector = v.transform(
            [user_input]
        )

        # Cosine Similarity
        similarity_score = cosine_similarity(
            user_vector,
            skill_matrix
        ).flatten()

        # Add Match Score
        df["match_score"] = similarity_score * 100

        # Sort Recommendations
        recommendation = df.sort_values(
            by="match_score",
            ascending=False
        ).head(4)

        # Recommended Careers
        st.subheader("🏆 Recommended Careers")

        result = recommendation[
            ["career", "match_score"]
        ].copy()

        result["match_score"] = result["match_score"].round(2)

        st.dataframe(
            result,
            use_container_width=True,
            hide_index=True
        )

        # Pie Chart
        chart_data = recommendation[
            recommendation["match_score"] > 0
        ]

        labels = chart_data["career"].tolist()
        sizes = chart_data["match_score"].tolist()

        st.subheader("📊 Career Recommendation Chart")

        if len(sizes) > 0:

            fig, ax = plt.subplots(figsize=(8, 5))

            fig.patch.set_facecolor("#17102e")
            ax.set_facecolor("#17102e")

            ax.pie(
                sizes,
                labels=labels,
                autopct="%1.1f%%",
                startangle=90,
                textprops={
                    "color": "white",
                    "fontsize": 10
                },
                wedgeprops={
                    "edgecolor": "#17102e",
                    "linewidth": 2
                }
            )

            ax.axis("equal")

            st.pyplot(fig)
            plt.close(fig)

        else:
            st.info("No matching careers found.")
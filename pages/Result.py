import streamlit as st
import plotly.graph_objects as go

st.set_page_config(
    page_title="AI Career - Results",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(circle at 15% 15%, #30205b, transparent 40%),
        radial-gradient(circle at 85% 85%, #24104c, transparent 40%),
        #0b1025;
    color: white;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.result-title {
    text-align: center;
    font-size: 38px;
    font-weight: 900;
    letter-spacing: 2px;
    background: linear-gradient(90deg, #36d9ff, #8b5cf6, #d946ef);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 0 12px #673cff);
    margin-top: 25px;
}

.result-subtitle {
    text-align: center;
    color: #c7c5dc;
    font-size: 15px;
    margin-bottom: 30px;
}

[data-testid="stMetric"] {
    background: rgba(255,255,255,0.06);
    backdrop-filter: blur(15px);
    border: 1px solid rgba(139,92,246,0.4);
    border-radius: 18px;
    padding: 22px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.25);
    transition: 0.3s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    border-color: #48d8ff;
    box-shadow: 0 0 20px rgba(72,216,255,0.2);
}

[data-testid="stMetricLabel"] {
    color: #c7c5dc !important;
}

[data-testid="stMetricValue"] {
    color: #48d8ff !important;
    font-weight: bold;
}

.glass-card {
    background: rgba(255,255,255,0.06);
    backdrop-filter: blur(15px);
    border: 1px solid rgba(139,92,246,0.35);
    border-radius: 20px;
    padding: 25px;
    margin: 15px 0;
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
}

.section-title {
    color: #48d8ff;
    font-size: 23px;
    font-weight: bold;
}

.performance-title {
    font-size: 30px;
    font-weight: 900;
    text-align: center;
    color: #48d8ff;
    text-shadow: 0 0 15px rgba(72,216,255,0.4);
}

.summary-text {
    color: #ded9ef;
    font-size: 17px;
    line-height: 2;
}

.stButton > button {
    width: 100%;
    height: 52px;
    background: linear-gradient(100deg, #174bff, #8515f5);
    color: white;
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 12px;
    font-size: 16px;
    font-weight: bold;
    transition: 0.3s ease;
    box-shadow: 0 0 18px rgba(111,65,255,0.3);
}

.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 25px #803dff;
    color: white;
    border-color: #a77bff;
}

</style>
""", unsafe_allow_html=True)


# ---------------- LOGIN CHECK ----------------

if not st.session_state.get("user", False):
    st.error("⚠️ First Login!")
    st.stop()


# ---------------- GET SCORES ----------------

interview_score = float(
    st.session_state.get("interview_score", 0)
)

resume_score = float(
    st.session_state.get("resume_score", 0)
)

overall_score = (interview_score + resume_score) / 2


# ---------------- PAGE HEADING ----------------

st.markdown("""
<div class="result-title">
    📊 PERFORMANCE ANALYTICS
</div>

<div class="result-subtitle">
    YOUR INTERVIEW AND RESUME ASSESSMENT REPORT
</div>
""", unsafe_allow_html=True)


# ---------------- SCORE CARDS ----------------

c1, c2, c3 = st.columns(3)

c1.metric(
    "🎤 Interview Score",
    f"{interview_score:.2f}%"
)

c2.metric(
    "📄 Resume Score",
    f"{resume_score:.2f}%"
)

c3.metric(
    "⭐ Overall Score",
    f"{overall_score:.2f}%"
)


# ---------------- PERFORMANCE GAUGE ----------------

st.markdown("""
<div class="glass-card">
    <div class="section-title">
        ⚡ Overall Performance
    </div>
</div>
""", unsafe_allow_html=True)

fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=overall_score,
    number={
        "suffix": "%",
        "font": {
            "size": 45,
            "color": "#48D8FF"
        }
    },
    title={
        "text": "Your Performance",
        "font": {
            "size": 20,
            "color": "#FFFFFF"
        }
    },
    gauge={
        "axis": {
            "range": [0, 100],
            "tickcolor": "#BDB9D1"
        },
        "bar": {
            "color": "#48D8FF",
            "thickness": 0.25
        },
        "bgcolor": "rgba(255,255,255,0.04)",
        "borderwidth": 2,
        "bordercolor": "#51447E",
        "steps": [
            {"range": [0, 40], "color": "#51213F"},
            {"range": [40, 75], "color": "#514020"},
            {"range": [75, 100], "color": "#163D52"}
        ],
        "threshold": {
            "line": {"color": "#D946EF", "width": 4},
            "thickness": 0.8,
            "value": overall_score
        }
    }
))

fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font={"color": "white"},
    height=350,
    margin={"l": 35, "r": 35, "t": 70, "b": 20}
)

st.plotly_chart(
    fig,
    use_container_width=True,
    config={"displayModeBar": False}
)


# ---------------- PERFORMANCE LEVEL ----------------

st.markdown("""
<div class="glass-card">
    <div class="section-title">
        🏆 Your Performance Level
    </div>
</div>
""", unsafe_allow_html=True)


if overall_score >= 90:
    st.balloons()
    level = "🥇 EXPERT"
    message = "Excellent Performance! You are doing outstanding work."
    color = "#48D8FF"

elif overall_score >= 75:
    level = "🥈 ADVANCED"
    message = "Very Good Performance! Keep improving your skills."
    color = "#A78BFA"

elif overall_score >= 60:
    level = "🥉 INTERMEDIATE"
    message = "Good Performance! More practice will help you improve."
    color = "#FBBF24"

elif overall_score >= 40:
    level = "😐 BEGINNER"
    message = "Keep Practicing! Focus on your weak areas."
    color = "#FB923C"

else:
    level = "📚 NEEDS IMPROVEMENT"
    message = "Practice more to improve your interview and resume skills."
    color = "#F87171"


# ---------------- PERFORMANCE MESSAGE ----------------

st.html(f"""
<div style="
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(139,92,246,0.35);
    border-radius: 20px;
    padding: 35px;
    margin: 15px 0;
    text-align: center;
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
">

    <div style="
        font-size: 30px;
        font-weight: 900;
        color: {color};
        text-shadow: 0 0 15px {color};
    ">
        {level}
    </div>

    <div style="
        color: #D1CDE0;
        font-size: 17px;
        margin-top: 15px;
    ">
        {message}
    </div>

</div>
""")


# ---------------- PERFORMANCE SUMMARY ----------------

st.markdown("""
<div class="glass-card">
    <div class="section-title">
        📋 Performance Summary
    </div>
</div>
""", unsafe_allow_html=True)


col1, col2 = st.columns(2)

with col1:

    st.markdown("""
    <div class="glass-card">
        <div style="color:#48D8FF;font-size:20px;font-weight:bold;">
            🎤 Interview Assessment
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.progress(
        max(0.0, min(100.0, interview_score)) / 100
    )

    st.write(
        f"Interview Score: **{interview_score:.2f}%**"
    )


with col2:

    st.markdown("""
    <div class="glass-card">
        <div style="color:#48D8FF;font-size:20px;font-weight:bold;">
            📄 Resume Assessment
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.progress(
        max(0.0, min(100.0, resume_score)) / 100
    )

    st.write(
        f"Resume Score: **{resume_score:.2f}%**"
    )


# ---------------- OVERALL ASSESSMENT ----------------

st.html(f"""
<div style="
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(139,92,246,0.35);
    border-radius: 20px;
    padding: 25px;
    margin: 15px 0;
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
">

    <div style="
        color: #48D8FF;
        font-size: 23px;
        font-weight: bold;
        margin-bottom: 20px;
    ">
        ⭐ Overall Assessment
    </div>

    <div style="
        color: #ded9ef;
        font-size: 17px;
        line-height: 2;
    ">

        <p>
            Interview Score:
            <b>{interview_score:.2f}%</b>
        </p>

        <p>
            Resume Score:
            <b>{resume_score:.2f}%</b>
        </p>

        <p>
            Overall Score:
            <b style="color:#48D8FF;font-size:22px;">
                {overall_score:.2f}%
            </b>
        </p>

    </div>

</div>
""")


# ---------------- BACK TO DASHBOARD ----------------

st.markdown("<br>", unsafe_allow_html=True)

if st.button("🏠 BACK TO DASHBOARD", use_container_width=True):
    st.switch_page("index.py")
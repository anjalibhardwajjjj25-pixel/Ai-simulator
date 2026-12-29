import streamlit as st
import pymongo

st.set_page_config(
    page_title="Sign In",
    page_icon="👾",
    layout="wide"
)

# ---------------- MONGODB CONNECTION ----------------

conn = pymongo.MongoClient(
    "mongodb://127.0.0.1:27017/?directConnection=true&serverSelectionTimeoutMS=2000&appName=mongosh+2.9.2"
)

mydb = conn["iter"]
table = mydb["user_info"]


# ---------------- GLASSMORPHISM CSS ----------------

st.markdown("""
<style>

/* Full screen background */
html, body, [data-testid="stAppViewContainer"] {
    min-height: 100%;
    background: #080b20 !important;
}

.stApp {
    min-height: 100vh;
    background:
        radial-gradient(circle at 15% 20%, #30205f 0%, transparent 40%),
        radial-gradient(circle at 85% 80%, #25105c 0%, transparent 40%),
        linear-gradient(135deg, #080b20, #17102e, #090d20) !important;
    color: white;
}

/* Remove top header background */
header[data-testid="stHeader"] {
    background: transparent !important;
}

/* Full page spacing */
.block-container {
    max-width: 100% !important;
    padding-top: 1rem !important;
    padding-bottom: 2rem !important;
}

/* Main heading */
.login-title {
    text-align: center;
    font-size: 38px;
    font-weight: 900;
    color: white;
    text-shadow: 0 0 15px #9b5cff;
    margin-top: 15px;
    margin-bottom: 8px;
}

/* Subtitle */
.login-subtitle {
    text-align: center;
    color: #b9b5d5;
    font-size: 16px;
    margin-bottom: 25px;
}

/* Actual Streamlit glass container */
.st-key-login_card {
    background: rgba(255, 255, 255, 0.07);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 1px solid rgba(170, 120, 255, 0.4);
    border-radius: 22px;
    padding: 30px !important;
    box-shadow: 0 0 30px rgba(130, 70, 255, 0.2);
}

/* Welcome heading */
.welcome-heading {
    text-align: center;
    font-size: 30px;
    font-weight: bold;
    color: #c9a7ff;
    text-shadow: 0 0 12px #874bff;
}

/* Description */
.welcome-text {
    text-align: center;
    color: #aaa5c7;
    margin-bottom: 25px;
}

/* Input labels */
.stTextInput label {
    color: #e5dcff !important;
}

/* Same design for username and password fields */

[data-testid="stTextInput"] div[data-baseweb="input"] {
    background: #21183d !important;
    border: 1.5px solid #9865ff !important;
    border-radius: 10px !important;
    overflow: hidden !important;
    box-shadow: none !important;
}

/* Typed text */
[data-testid="stTextInput"] input {
    background: transparent !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    border: none !important;
    box-shadow: none !important;
    caret-color: white !important;
}

/* Placeholder */
[data-testid="stTextInput"] input::placeholder {
    color: #aaa0c5 !important;
    opacity: 1 !important;
}

/* Eye icon button */
[data-testid="stTextInput"] div[data-baseweb="input"] button {
    background: transparent !important;
    border: none !important;
    color: white !important;
    box-shadow: none !important;
    border-radius: 0 !important;
}

/* Eye icon */
[data-testid="stTextInput"] button svg {
    color: white !important;
    fill: none !important;
}

/* Focus effect */
[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
    border: 1.5px solid #c084fc !important;
    box-shadow: 0 0 12px rgba(168, 85, 247, 0.4) !important;
}

/* Input focus */
.stTextInput input:focus {
    border: 1px solid #b56cff !important;
    box-shadow: 0 0 12px #874bff !important;
}

/* Sign in button */
.stButton button {
    width: 100%;
    border: none;
    border-radius: 12px;
    padding: 12px;
    color: white;
    font-weight: bold;
    background: linear-gradient(90deg, #7045ff, #b34dff);
    box-shadow: 0 0 15px rgba(155, 80, 255, 0.4);
    transition: 0.3s;
}

/* Button hover */
.stButton button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 25px #a855f7;
    color: white;
}

/* Footer */
.footer-text {
    text-align: center;
    color: #aaa5c7;
    margin-top: 20px;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- PAGE HEADING ----------------

st.markdown("""
<div class="login-title">
    👾 AI Interview Simulator
</div>

<div class="login-subtitle">
    And Resume Assessment Platform
</div>
""", unsafe_allow_html=True)


# ---------------- LOGIN LAYOUT ----------------

left, center, right = st.columns([1, 1.2, 1])

with center:

    # Real Streamlit container instead of separate HTML divs
    with st.container(key="login_card"):

        st.markdown("""
        <div class="welcome-heading">
            Welcome Back
        </div>

        <div class="welcome-text">
            Sign in to continue your journey
        </div>
        """, unsafe_allow_html=True)

        t1 = st.text_input(
            "👤 USER NAME",
            placeholder="Enter your username"
        )

        t2 = st.text_input(
            "🔒 PASSWORD",
            type="password",
            placeholder="Enter your password"
        )

        if st.button("🚀 SIGN IN"):

            if not t1.strip() or not t2:
                st.warning("Please enter both username and password.")

            else:
                res = table.find_one({
                    "user_name": t1.strip(),
                    "password": t2
                })

                if res:
                    st.session_state["user"] = res["user_name"]
                    st.session_state["password"] = res["password"]

                    st.switch_page("pages/profile.py")

                else:
                    st.error("Invalid username or password.")


    # Footer
    st.markdown("""
    <div class="footer-text">
        ✨ AI-powered learning starts here ✨
    </div>
    """, unsafe_allow_html=True)
import streamlit as st
import pymongo
import bcrypt

st.set_page_config(
    page_title="Sign In",
    page_icon="👾",
    layout="wide"
)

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


# ---------------- GLASSMORPHISM CSS ----------------

st.markdown("""
<style>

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

header[data-testid="stHeader"] {
    background: transparent !important;
}

.block-container {
    max-width: 100% !important;
    padding-top: 1rem !important;
    padding-bottom: 2rem !important;
}

.login-title {
    text-align: center;
    font-size: 38px;
    font-weight: 900;
    color: white;
    text-shadow: 0 0 15px #9b5cff;
    margin-top: 15px;
    margin-bottom: 8px;
}

.login-subtitle {
    text-align: center;
    color: #b9b5d5;
    font-size: 16px;
    margin-bottom: 25px;
}

.st-key-login_card {
    background: rgba(255, 255, 255, 0.07);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 1px solid rgba(170, 120, 255, 0.4);
    border-radius: 22px;
    padding: 30px !important;
    box-shadow: 0 0 30px rgba(130, 70, 255, 0.2);
}

.welcome-heading {
    text-align: center;
    font-size: 30px;
    font-weight: bold;
    color: #c9a7ff;
    text-shadow: 0 0 12px #874bff;
}

.welcome-text {
    text-align: center;
    color: #aaa5c7;
    margin-bottom: 25px;
}

.stTextInput label {
    color: #e5dcff !important;
}

/* TEXT BOX BACKGROUND AND TEXT COLOR FIX */

[data-testid="stTextInput"] div[data-baseweb="input"] {
    background: #ffffff !important;
    border: 1.5px solid #9865ff !important;
    border-radius: 10px !important;
    overflow: hidden !important;
    box-shadow: none !important;
}

[data-testid="stTextInput"] input {
    background: #ffffff !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    border: none !important;
    box-shadow: none !important;
    caret-color: #000000 !important;
}

[data-testid="stTextInput"] input::placeholder {
    color: #777777 !important;
    -webkit-text-fill-color: #777777 !important;
    opacity: 1 !important;
}

[data-testid="stTextInput"] div[data-baseweb="input"] button {
    background: #ffffff !important;
    border: none !important;
    color: #000000 !important;
    box-shadow: none !important;
    border-radius: 0 !important;
}

[data-testid="stTextInput"] button svg {
    color: #000000 !important;
    fill: none !important;
}

[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
    border: 1.5px solid #c084fc !important;
    box-shadow: 0 0 12px rgba(168, 85, 247, 0.4) !important;
}

.stTextInput input:focus {
    border: none !important;
    box-shadow: none !important;
}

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

.stButton button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 25px #a855f7;
    color: white;
}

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

    with st.container(key="login_card"):

        st.markdown("""
        <div class="welcome-heading">
            Welcome Back
        </div>

        <div class="welcome-text">
            Sign in to continue your journey
        </div>
        """, unsafe_allow_html=True)

        username = st.text_input(
            "👤 USER NAME",
            placeholder="Enter your username"
        )

        password = st.text_input(
            "🔒 PASSWORD",
            type="password",
            placeholder="Enter your password"
        )

        if st.button("🚀 SIGN IN"):

            if not username.strip() or not password:
                st.warning("Please enter both username and password.")

            else:
                try:
                    user = table.find_one({
                        "user_name": username.strip()
                    })

                    if user and user.get("password"):

                        stored_password = user["password"]

                        if isinstance(stored_password, str):

                            password_match = bcrypt.checkpw(
                                password.encode("utf-8"),
                                stored_password.encode("utf-8")
                            )

                        else:
                            password_match = False

                        if password_match:

                            st.session_state["user"] = user["user_name"]

                            st.success("Login successful! Welcome back.")

                            st.switch_page("pages/profile.py")

                        else:
                            st.error("Invalid username or password.")

                    else:
                        st.error("Invalid username or password.")

                except Exception as e:
                    st.error(
                        f"Login error: {type(e).__name__}: {e}"
                    )


    st.markdown("""
    <div class="footer-text">
        ✨ AI-powered learning starts here ✨
    </div>
    """, unsafe_allow_html=True)
import streamlit as st
import pymongo
import smtplib

st.set_page_config(
    page_title="AI Career Platform - Signup",
    page_icon="🤖",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(circle at 15% 20%, #30205b, transparent 40%),
        radial-gradient(circle at 85% 80%, #24104c, transparent 40%),
        #0b1025;
    color: white;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* Main heading */
.signup-title {
    text-align: center;
    font-size: 38px;
    font-weight: 900;
    letter-spacing: 2px;
    background: linear-gradient(90deg, #36d9ff, #8b5cf6, #d946ef);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 0 12px #673cff);
    margin-top: 20px;
}

.signup-subtitle {
    text-align: center;
    color: #c7c5dc;
    font-size: 15px;
    margin-bottom: 25px;
}

/* Glass form */
[data-testid="stForm"] {
    background: rgba(255,255,255,0.06);
    backdrop-filter: blur(15px);
    -webkit-backdrop-filter: blur(15px);
    border: 1px solid rgba(139,92,246,0.4);
    border-radius: 22px;
    padding: 30px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
}

/* Labels */
.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stSlider label {
    color: #d8d3f0 !important;
    font-weight: 600;
}

/* Input fields */
.stTextInput input,
.stTextArea textarea {
    background: rgba(12,16,40,0.8) !important;
    color: white !important;
    border: 1px solid #51447e !important;
    border-radius: 10px !important;
}

/* Dropdown */
.stSelectbox div[data-baseweb="select"] > div {
    background: rgba(12,16,40,0.9);
    color: white;
    border-color: #51447e;
    border-radius: 10px;
}

/* Signup button */
.stFormSubmitButton button {
    width: 100%;
    height: 50px;
    background: linear-gradient(90deg, #174bff, #8515f5);
    color: white;
    border: none;
    border-radius: 12px;
    font-size: 17px;
    font-weight: bold;
    box-shadow: 0 0 18px rgba(111,65,255,0.35);
    transition: 0.3s ease;
}

.stFormSubmitButton button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 25px #803dff;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ---------------- PAGE HEADING ----------------

st.markdown("""
<div class="signup-title">
    🤖 AI CAREER PLATFORM
</div>
<div class="signup-subtitle">
    CREATE YOUR ACCOUNT • START YOUR JOURNEY
</div>
""", unsafe_allow_html=True)


# ---------------- SIGNUP FORM ----------------

left, center, right = st.columns([1, 2, 1])

with center:

    with st.form("signup_form"):

        st.markdown(
            "<h2 style='text-align:center;color:#48d8ff;'>✨ Create Account</h2>",
            unsafe_allow_html=True
        )

        st.markdown(
            "<p style='text-align:center;color:#bdb9d1;'>Enter your details to get started</p>",
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:
            t1 = st.text_input("👤 USER NAME")
            t2 = st.text_input("🔒 PASSWORD", type="password")
            t3 = st.text_input("📧 EMAIL")
            t4 = st.text_input("📱 MOBILE NUMBER")

        with col2:
            t5 = st.text_area("🏠 ADDRESS")
            t6 = st.text_area("🎓 COLLEGE NAME")
            t7 = st.selectbox(
                "📝 COURSE",
                ['B.Tech', 'M.Tech', 'BCA', 'MCA',
                 'BBA', 'MBA', 'other']
            )
            t8 = st.slider("🎯 SEMESTER", 1, 8)

        t9 = st.selectbox(
            "🧑‍🎓 PROFESSION",
            ['Fresher', 'Job Seeker',
             'Working Professional', 'other']
        )

        t10 = st.selectbox(
            "🌐 DOMAIN",
            ['AI', 'ML', 'Data Science',
             'Web Development', 'Cyber Security',
             'Cloud Computing', 'other']
        )

        submitted = st.form_submit_button("📝 SIGN UP")


# ---------------- MONGODB AND EMAIL ----------------

if submitted:

    try:
        conn = pymongo.MongoClient(
            "mongodb://127.0.0.1:27017/?directConnection=true&serverSelectionTimeoutMS=2000&appName=mongosh+2.9.2"
        )

        mydb = conn["iter"]
        table = mydb["user_info"]

        table.insert_one({
            "user_name": t1,
            "password": t2,
            "email": t3,
            "mobile": t4,
            "address": t5,
            "college_name": t6,
            "course": t7,
            "semester": t8,
            "profession": t9,
            "domain": t10
        })

        st.success("Account created successfully!")

        try:
            email = st.secrets["EMAIL"]
            password = st.secrets["EMAIL_PASSWORD"]

            with smtplib.SMTP("smtp.gmail.com", 587, timeout=20) as server:
                server.ehlo()
                server.starttls()
                server.ehlo()
                server.login(email, password)

                server.sendmail(
                    email,
                    t3,
                    "Subject: Signup Successful\n\nHello! Your signup was successful."
                )

            st.success("Confirmation email sent successfully!")

        except Exception as e:
            st.warning(f"Account created, but email could not be sent: {e}")

    except Exception as e:
        st.error(f"Signup error: {e}")
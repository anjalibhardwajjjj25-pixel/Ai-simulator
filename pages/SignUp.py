import streamlit as st
import pymongo
import smtplib
import bcrypt
import ssl
from email.message import EmailMessage

st.set_page_config(
    page_title="AI Career Platform - Signup",
    page_icon="🤖",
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
except Exception:
    st.error("Database connection failed. Please check your configuration.")
    st.stop()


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

[data-testid="stForm"] {
    background: rgba(255,255,255,0.06);
    backdrop-filter: blur(15px);
    -webkit-backdrop-filter: blur(15px);
    border: 1px solid rgba(139,92,246,0.4);
    border-radius: 22px;
    padding: 30px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
}

.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stSlider label {
    color: #d8d3f0 !important;
    font-weight: 600;
}

.stTextInput input,
.stTextArea textarea {
    background: rgba(12,16,40,0.8) !important;
    color: white !important;
    border: 1px solid #51447e !important;
    border-radius: 10px !important;
}

.stSelectbox div[data-baseweb="select"] > div {
    background: rgba(12,16,40,0.9);
    color: white;
    border-color: #51447e;
    border-radius: 10px;
}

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


# ---------------- SIGNUP VERIFICATION ----------------

if submitted:

    username = t1.strip()
    email_address = t3.strip().lower()

    if not all([
        username, t2, email_address, t4.strip(),
        t5.strip(), t6.strip()
    ]):
        st.warning("Please fill in all required fields.")

    elif len(t2) < 8:
        st.warning("Password must contain at least 8 characters.")

    elif len(t2.encode("utf-8")) > 72:
        st.warning("Password must not exceed 72 bytes.")

    elif "@" not in email_address or "." not in email_address.split("@")[-1]:
        st.warning("Please enter a valid email address.")

    else:

        try:

            # Check duplicate username or email
            existing_user = table.find_one({
                "$or": [
                    {"user_name": username},
                    {"email": email_address}
                ]
            })

            if existing_user:
                st.error(
                    "Username or email already registered. Please use another."
                )

            else:

                # ---------------- PASSWORD HASHING ----------------

                hashed_password = bcrypt.hashpw(
                    t2.encode("utf-8"),
                    bcrypt.gensalt()
                ).decode("utf-8")

                # ---------------- SAVE USER ----------------

                user_data = {
                    "user_name": username,
                    "password": hashed_password,
                    "email": email_address,
                    "mobile": t4.strip(),
                    "address": t5.strip(),
                    "college_name": t6.strip(),
                    "course": t7,
                    "semester": t8,
                    "profession": t9,
                    "domain": t10
                }

                table.insert_one(user_data)

                st.success("Account created successfully! 🎉")

                # ---------------- SEND CONFIRMATION EMAIL ----------------

                try:

                    if "EMAIL" not in st.secrets:
                        raise ValueError(
                            "EMAIL is missing from Streamlit Cloud Secrets."
                        )

                    if "EMAIL_PASSWORD" not in st.secrets:
                        raise ValueError(
                            "EMAIL_PASSWORD is missing from Streamlit Cloud Secrets."
                        )

                    sender_email = st.secrets["EMAIL"].strip()
                    sender_password = st.secrets["EMAIL_PASSWORD"].strip()

                    if not sender_email or not sender_password:
                        raise ValueError(
                            "Email address or App Password is empty."
                        )

                    msg = EmailMessage()

                    msg["Subject"] = "AI Career Platform - Signup Successful"
                    msg["From"] = sender_email
                    msg["To"] = email_address

                    msg.set_content(
                        f"""
Hello {username}!

Your account has been created successfully.

Welcome to AI Career Platform.

You can now sign in and start your learning journey.

Thank you!
AI Career Platform Team
"""
                    )

                    context = ssl.create_default_context()

                    with smtplib.SMTP(
                        "smtp.gmail.com",
                        587,
                        timeout=30
                    ) as server:

                        server.ehlo()
                        server.starttls(context=context)
                        server.ehlo()

                        server.login(
                            sender_email,
                            sender_password
                        )

                        server.send_message(msg)

                    st.success(
                        "Confirmation email sent successfully! 📧"
                    )

                except smtplib.SMTPAuthenticationError:
                    st.warning(
                        "Account created, but Gmail authentication failed. "
                        "Check EMAIL and EMAIL_PASSWORD in Streamlit Secrets. "
                        "Use a Google App Password, not your normal Gmail password."
                    )

                except smtplib.SMTPException as e:
                    st.warning(
                        f"Account created, but Gmail SMTP error occurred: {e}"
                    )

                except Exception as e:
                    st.warning(
                        f"Account created, but email could not be sent: {e}"
                    )

        except Exception:
            st.error(
                "Signup failed. Please check your database connection and try again."
            )
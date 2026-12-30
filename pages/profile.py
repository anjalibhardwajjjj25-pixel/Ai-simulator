import streamlit as st
import pymongo
import html
import bcrypt

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Career Dashboard",
    page_icon="🤖",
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

.dashboard-title {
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

.dashboard-subtitle {
    text-align: center;
    color: #c7c5dc;
    font-size: 15px;
    margin-bottom: 30px;
}

.glass-card {
    background: rgba(255,255,255,0.06);
    backdrop-filter: blur(15px);
    -webkit-backdrop-filter: blur(15px);
    border: 1px solid rgba(139,92,246,0.35);
    border-radius: 20px;
    padding: 25px;
    margin-top: 15px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    transition: 0.3s ease;
}

.glass-card:hover {
    transform: translateY(-4px);
    border-color: #8b5cf6;
    box-shadow: 0 0 20px rgba(139,92,246,0.3);
}

.profile-heading {
    color: #48d8ff;
    font-size: 23px;
    font-weight: bold;
    margin-bottom: 15px;
}

.welcome-text {
    color: #48d8ff;
    font-size: 20px;
    font-weight: bold;
    text-align: center;
}

.profile-label {
    color: #48d8ff;
    font-weight: bold;
}

.profile-info {
    color: #e4e0f5;
    font-size: 15px;
    margin: 15px 0;
}

.stButton > button {
    width: 100%;
    min-height: 48px;
    background: linear-gradient(100deg, #174bff, #8515f5);
    color: white;
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 12px;
    font-size: 15px;
    font-weight: bold;
    transition: 0.3s ease;
    box-shadow: 0 0 15px rgba(111,65,255,0.25);
}

.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 22px #803dff;
    color: white;
    border-color: #a77bff;
}

[data-testid="stDialog"] {
    background: #17152e;
}

[data-testid="stForm"] {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(139,92,246,0.3);
    border-radius: 15px;
    padding: 20px;
}

.stTextInput input {
    background: #101329 !important;
    color: white !important;
    border: 1px solid #51447e !important;
    border-radius: 10px !important;
}

.stTextInput label {
    color: #d8d3f0 !important;
}

.stFormSubmitButton button {
    background: linear-gradient(90deg, #174bff, #8515f5);
    color: white;
    border-radius: 10px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)


# ---------------- LOGIN CHECK ----------------

if st.session_state.get("user"):
    p1 = st.session_state["user"]
else:
    st.error("First Login !!!")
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


# ---------------- DASHBOARD HEADING ----------------

st.markdown("""
<div class="dashboard-title">
    🤖 AI CAREER DASHBOARD
</div>

<div class="dashboard-subtitle">
    INTERVIEW • ASSESSMENT • CAREER GROWTH
</div>
""", unsafe_allow_html=True)

st.markdown(
    f"<div class='welcome-text'>Welcome, {html.escape(str(p1))} 👋</div>",
    unsafe_allow_html=True
)


# ---------------- NAVIGATION BUTTONS ----------------

st.markdown("<br>", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4, gap="medium")
# ---------------- EDIT PROFILE ----------------

@st.dialog("✨ Edit Profile")
def edit():

    i = table.find_one({"user_name": p1})

    if i is None:
        st.error("User not found!")
        return

    with st.form("edit_profile_form"):

        st.markdown(
            "<h3 style='color:#48d8ff;text-align:center;'>Update Your Details</h3>",
            unsafe_allow_html=True
        )

        t1 = st.text_input("USERNAME", value=i.get("user_name", ""))
        t2 = st.text_input("NEW PASSWORD", type="password")
        t3 = st.text_input("EMAIL ID", value=i.get("email", ""))
        t4 = st.text_input("MOBILE NUMBER", value=i.get("mobile", ""))
        t5 = st.text_input("ADDRESS", value=i.get("address", ""))
        t6 = st.text_input("COLLEGE", value=i.get("college_name", ""))
        t7 = st.text_input("COURSE", value=i.get("course", ""))
        t8 = st.text_input("SEMESTER", value=str(i.get("semester", "")))
        t9 = st.text_input("PROFESSION", value=i.get("profession", ""))
        t10 = st.text_input("DOMAIN", value=i.get("domain", ""))

        submitted = st.form_submit_button("💾 SAVE CHANGES")

        if submitted:

            if not all([
                t1.strip(), t3.strip(), t4.strip(),
                t5.strip(), t6.strip(), t7.strip(),
                t8.strip(), t9.strip(), t10.strip()
            ]):
                st.error("Please fill all fields!")

            else:

                existing_user = table.find_one({
                    "user_name": t1.strip(),
                    "_id": {"$ne": i["_id"]}
                })

                if existing_user:
                    st.error("This username is already taken!")

                else:

                    updated_data = {
                        "user_name": t1.strip(),
                        "email": t3.strip(),
                        "mobile": t4.strip(),
                        "address": t5.strip(),
                        "college_name": t6.strip(),
                        "course": t7.strip(),
                        "semester": t8.strip(),
                        "profession": t9.strip(),
                        "domain": t10.strip()
                    }

                    if t2.strip():
                        updated_data["password"] = bcrypt.hashpw(
                            t2.encode("utf-8"),
                            bcrypt.gensalt()
                        ).decode("utf-8")

                    table.update_one(
                        {"_id": i["_id"]},
                        {"$set": updated_data}
                    )

                    st.session_state["user"] = t1.strip()

                    st.success("Profile updated successfully!")
                    st.rerun()


# ---------------- PROFILE BUTTON ----------------

if c1.button("👤 PROFILE", use_container_width=True):

    res = table.find_one({"user_name": p1})

    if res:

        st.markdown("""
        <div class="glass-card">
            <div class="profile-heading">
                👤 MY PROFILE INFORMATION
            </div>
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2, gap="medium")

        with col1:
            st.markdown(f"""
<div class="glass-card">
    <div class="profile-heading">👤 USER DETAILS</div>
    <p class="profile-info"><span class="profile-label">Username:</span> {html.escape(str(res.get("user_name", "")))}</p>
    <p class="profile-info"><span class="profile-label">Email:</span> {html.escape(str(res.get("email", "")))}</p>
    <p class="profile-info"><span class="profile-label">Mobile:</span> {html.escape(str(res.get("mobile", "")))}</p>
    <p class="profile-info"><span class="profile-label">Address:</span> {html.escape(str(res.get("address", "")))}</p>
</div>
""", unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
<div class="glass-card">
    <div class="profile-heading">🎓 EDUCATION & CAREER</div>
    <p class="profile-info"><span class="profile-label">College:</span> {html.escape(str(res.get("college_name", "")))}</p>
    <p class="profile-info"><span class="profile-label">Course:</span> {html.escape(str(res.get("course", "")))}</p>
    <p class="profile-info"><span class="profile-label">Semester:</span> {html.escape(str(res.get("semester", "")))}</p>
    <p class="profile-info"><span class="profile-label">Profession:</span> {html.escape(str(res.get("profession", "")))}</p>
    <p class="profile-info"><span class="profile-label">Domain:</span> {html.escape(str(res.get("domain", "")))}</p>
</div>
""", unsafe_allow_html=True)

    else:
        st.error("User not found!")


# ---------------- EDIT BUTTON ----------------

if c2.button("✏️ EDIT PROFILE", use_container_width=True):
    edit()


# ---------------- RESULT BUTTON ----------------

if c3.button("🎯 RESULTS", use_container_width=True):
    st.switch_page("pages/Result.py")


# ---------------- LOGOUT BUTTON ----------------

if c4.button("🚪 LOGOUT", use_container_width=True):

    del st.session_state["user"]
    st.switch_page("index.py")
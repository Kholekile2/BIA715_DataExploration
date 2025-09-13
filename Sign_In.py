import streamlit as st
from PIL import Image

# --- Page config ---
st.set_page_config(page_title="Car Price Prediction", page_icon="🚗", layout="centered")

# --- Fake user database (temporary storage in session) ---
if "users" not in st.session_state:
    st.session_state.users = {"admin@example.com": {"name": "Admin", "password": "1234"}}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user" not in st.session_state:
    st.session_state.user = None

# --- Slogan ---
st.markdown("<h2 style='text-align: center; color: #4CAF50;'>🚗Predict Your Car Price with Ease!</h2>", unsafe_allow_html=True)

# --- Image ---
try:
    image = Image.open("Car.jpg")   # make sure Car.jpg is in same folder
    st.image(image, use_container_width=True)
except:
    st.warning("Car.jpg not found. Place your image in the same folder as this script.")

# --- Tabs for Sign In / Sign Up ---
tab1, tab2 = st.tabs(["🔑 Sign In", "📝 Sign Up"])

with tab1:
    st.subheader("Sign In")
    email = st.text_input("Email", key="signin_email")
    password = st.text_input("Password", type="password", key="signin_password")
    if st.button("Login"):
        if email in st.session_state.users and st.session_state.users[email]["password"] == password:
            st.session_state.logged_in = True
            st.session_state.user = st.session_state.users[email]["name"]
            st.success(f"✅ Welcome back, {st.session_state.user}!")
        else:
            st.error("❌ Invalid email or password")

with tab2:
    st.subheader("Sign Up")
    name = st.text_input("Full Name", key="signup_name")
    email_new = st.text_input("Email", key="signup_email")
    password_new = st.text_input("Password", type="password", key="signup_password")
    confirm_password = st.text_input("Confirm Password", type="password", key="signup_confirm")

    if st.button("Register"):
        if password_new != confirm_password:
            st.error("❌ Passwords do not match")
        elif not name or not email_new or not password_new:
            st.error("⚠️ Please complete all fields")
        elif email_new in st.session_state.users:
            st.error("⚠️ Email already registered. Try logging in.")
        else:
            st.session_state.users[email_new] = {"name": name, "password": password_new}
            st.success(f"🎉 Account created for {name}! You can now sign in.")

# --- After login redirect ---
if st.session_state.logged_in:
    st.success(f"🌟 You are logged in as {st.session_state.user}")
    st.info("👉 Next step: Navigate to Car Description or Prediction page")

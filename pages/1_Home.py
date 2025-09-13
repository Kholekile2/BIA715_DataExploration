import streamlit as st

# --- Page config ---
st.set_page_config(page_title="Home", page_icon="🏠", layout="wide")

st.title("🏠 Home Dashboard")

# --- Sidebar Navigation ---
menu = st.sidebar.radio(
    "Navigation",
    ["👤 Profile", "📢 Announcements", "💼 Vacancies", "⚙️ Settings"]
)

# --- Profile Section ---
if menu == "👤 Profile":
    st.subheader("👤 Profile Information")
    with st.form("profile_form"):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("First Name")
            dob = st.date_input("Date of Birth")
            gender = st.selectbox("Gender", ["Male", "Female", "Other"])
            qualification = st.text_input("Qalification")
        with col2:
            surname = st.text_input("Surname")
            contact = st.text_input("Contact Number")
            email = st.text_input("Email Address")
            location = st.text_input("Location")
        
        submitted = st.form_submit_button("Save Profile")
        if submitted:
            st.session_state.profile = {
                "name": name,
                "surname": surname,
                "dob": dob,
                "gender": gender,
                "contact": contact,
                "email": email,
                "location": location
            }
            st.success("✅ Profile information saved!")

# --- Announcements Section ---
elif menu == "📢 Announcements":
    st.subheader("📢 Company Announcements")
    st.info("🎉 We are thrilled to announce that new prices will take effect starting next month! These updates are designed to give you better value and more affordable options across all our products and services. Along with the new pricing, expect exclusive promotions, special bundles, and exciting deals that you won’t want to miss. Our goal is to enhance your experience and make every purchase even more rewarding. Mark your calendars and get ready to enjoy these changes—next month is going to be amazing!")
    st.info("🎉 Special promotions are running this week, giving you the perfect chance to enjoy amazing deals and exclusive offers on our products and services. From limited-time discounts to exciting bundles, there’s something for everyone to take advantage of. Don’t miss out—these promotions are only available for a short time, so act fast and make the most of this week’s opportunities. Treat yourself, save big, and experience the value we’re bringing just for you!")
    st.info("🚀 Exciting News! Version 2.0 is Here! Our latest release is now available, bringing better performance, enhanced features, and a smoother experience than ever before. We’ve listened to your feedback and worked hard to make this update faster, smarter, and more reliable. Don’t miss the chance to explore all the improvements and enjoy the enhanced functionality. Upgrade today and experience the power of Version 2.0 for yourself!")
    st.info("✨ New features added: AI-powered predictions.")
    st.info("🏅 Employee of the Month: John Doe.")

# --- Vacancies Section ---
elif menu == "💼 Vacancies":
    st.subheader("💼 Job Opportunities")
    jobs = [
        "🔧 Mechanic",
        "🛠️ Data Engineer",
        "🗂️ Admin Assistant",
        "📊 Data Analyst",
        "🛡️ Security Officer"
    ]
    
    selected_jobs = st.multiselect("Select the job(s) you want to apply for:", jobs)
    if st.button("Apply"):
        if selected_jobs:
            st.success(f"✅ You have applied for: {', '.join(selected_jobs)}")
        else:
            st.warning("⚠️ Please select at least one job to apply.")

# --- Settings Section ---
elif menu == "⚙️ Settings":
    st.subheader("⚙️ User Settings")
    
    st.write("### Language")
    lang = st.selectbox("Choose Language", 
                        ["English", "French", "German", "Dutch", "Spanish", "Portuguese"])

    st.write("### Account Settings")
    two_fa = st.checkbox("Two-factor authentication")
    login_alerts = st.checkbox("Login alerts via email")
    
    st.write("### Communication Settings")
    newsletters = st.checkbox("Receive newsletters")
    promo_offers = st.checkbox("Receive promotional offers")
    security_alerts = st.checkbox("Receive security alerts")
    
    if st.button("Save Settings"):
        st.session_state.settings = {
            "language": lang,
            "two_fa": two_fa,
            "login_alerts": login_alerts,
            "newsletters": newsletters,
            "promo_offers": promo_offers,
            "security_alerts": security_alerts
        }
        st.success("✅ Settings updated successfully")

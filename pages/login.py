import streamlit as st
from supabase_client import get_client

st.set_page_config(page_title="Login", page_icon="🔑", layout="centered")

# Initialize session state variables if not set
if "user" not in st.session_state:
    st.session_state.user = None
    st.session_state.access_token = None

# If already logged in → redirect to Add Tasks
if st.session_state.user:
    st.success("✅ You are already logged in.")
    st.switch_page("pages/Add_Tasks.py")  # ✅ fixed plural

st.title("🔑 Login")

email = st.text_input("Email")
password = st.text_input("Password", type="password")

if st.button("Login"):
    client = get_client()
    try:
        auth_response = client.auth.sign_in_with_password({
            "email": email,
            "password": password
        })
        if auth_response.user:
            st.session_state.user = auth_response.user
            st.session_state.access_token = auth_response.session.access_token
            st.success("Login successful! Redirecting...")
            st.switch_page("pages/Add_Tasks.py")  # ✅ fixed plural
        else:
            st.error("Invalid email or password.")
    except Exception as e:
        st.error(f"Error: {e}")

# --- Sign up link ---
st.markdown("---")
st.page_link("pages/Sign_Up.py", label="🆕 Sign up here")  # ✅ proper navigation

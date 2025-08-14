import streamlit as st
from supabase_client import get_client

st.set_page_config(page_title="Sign Up", page_icon="🆕", layout="centered")

# If already logged in → redirect to Add Task
if "user" in st.session_state and st.session_state.user:
    st.success("✅ You are already logged in.")
    st.switch_page("pages/Add_Tasks.py")  # ✅ fixed path

st.title("🆕 Create an Account")

with st.form("signup_form"):
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    confirm_password = st.text_input("Confirm Password", type="password")
    submitted = st.form_submit_button("Sign Up")

    if submitted:
        if not email or not password:
            st.error("Please fill in all fields.")
        elif password != confirm_password:
            st.error("Passwords do not match.")
        elif len(password) < 6:
            st.error("Password must be at least 6 characters long.")
        else:
            client = get_client()
            try:
                auth_response = client.auth.sign_up({
                    "email": email,
                    "password": password
                })

                if auth_response.user:
                    st.success("🎉 Account created successfully! Please log in.")
                    st.switch_page("pages/Login.py")  # ✅ fixed path
                else:
                    st.error("Sign up failed. Please try again.")
            except Exception as e:
                st.error(f"Error: {e}")

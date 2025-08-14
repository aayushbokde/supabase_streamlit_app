# app.py
import streamlit as st

st.set_page_config(page_title="Supabase Task Manager", page_icon="📝")

st.title("📝 Supabase Task Manager")
st.write("Welcome to the Supabase Task Manager!")

# Initialize session state variables if missing
if "user" not in st.session_state:
    st.session_state.user = None
    st.session_state.access_token = None

# If user is not logged in → show login link
if st.session_state.user is None:
    st.info("Please login to continue.")
    st.page_link("pages/Login.py", label="🔑 Go to Login Page")  # ✅ Match filename exactly
else:
    st.success(f"Welcome back, {st.session_state.user.email}!")
    st.page_link("pages/Add_Task.py", label="➕ Add Task")  # ✅ Match filename exactly
    st.page_link("pages/My_Tasks.py", label="📋 My Tasks")  # ✅ Match filename exactly

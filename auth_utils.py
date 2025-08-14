import streamlit as st

def require_login():
    """Redirect to Login page if user not logged in."""
    if "user" not in st.session_state or not st.session_state.user:
        st.warning("Please log in to continue.")
        st.switch_page("Login.py")

def show_profile_sidebar():
    """Show profile info & logout button in the sidebar."""
    with st.sidebar:
        st.subheader("👤 Profile")
        if "user" in st.session_state and st.session_state.user:
            st.write(f"**Email:** {st.session_state.user.email}")
            if st.button("Logout"):
                st.session_state.user = None
                st.session_state.access_token = None
                st.success("You have been logged out.")
                st.switch_page("Login.py")
        else:
            st.write("Not logged in.")

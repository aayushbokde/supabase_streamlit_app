from supabase import create_client, Client
from dotenv import load_dotenv
import os
import streamlit as st

load_dotenv(dotenv_path="C:\\Users\\aayus\\Downloads\\Supabase\\Supabase_learn\\supabase_streamlit_app\\.env")

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

def get_client():
    token = st.session_state.get("access_token")
    return create_client(url, key)

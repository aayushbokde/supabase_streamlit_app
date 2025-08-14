from supabase_client import get_client
import streamlit as st

# --- Supabase functions ---

def get_tasks():
    client = get_client()
    user_id = st.session_state.user.id
    return (
        client.table("tasks")
        .select("*")
        .eq("user_id", user_id)
        .execute()
        .data
    )

def add_task(title, description):
    client = get_client()
    user_id = st.session_state.user.id
    client.table("tasks").insert({
        "title": title,
        "description": description,
        "user_id": user_id
    }).execute()
    
def delete_task(task_id):
    client = get_client()
    user_id = st.session_state.user.id
    client.table("tasks").delete().eq("id", task_id).eq("user_id", user_id).execute()

def update_task(task_id, new_title, new_description):
    client = get_client()
    user_id = st.session_state.user.id
    client.table("tasks").update({
        "title": new_title,
        "description": new_description
    }).eq("id", task_id).eq("user_id", user_id).execute()

import streamlit as st
import task_manager as tm
from auth_utils import require_login, show_profile_sidebar

st.set_page_config(page_title="Add Task", page_icon="➕")

# Ensure user is logged in
require_login()

# Sidebar profile
show_profile_sidebar()

# Page title
st.title("➕ Add Task")

task_title = st.text_input("Enter task title:")
task_description = st.text_input("Enter description:")

if st.button("Add Task"):
    if task_title:
        tm.add_task(task_title, task_description)
        st.success("Task Added Successfully!")
    else:
        st.error("Please Enter a task title.")

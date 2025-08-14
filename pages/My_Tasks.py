import streamlit as st
import task_manager as tm
from auth_utils import require_login, show_profile_sidebar

st.set_page_config(page_title="My Tasks", page_icon="📋")

# Ensure user is logged in
require_login()

# Sidebar profile
show_profile_sidebar()

# Page title
st.title("📋 My Tasks")

tasks = tm.get_tasks()
if tasks:
    for task in tasks:
        with st.expander(f"{task['title']}"):
            new_title = st.text_input("Edit title", value=task['title'], key=f"title_{task['id']}")
            new_desc = st.text_area("Edit description", value=task.get('description', ''), key=f"desc_{task['id']}")

            col1, col2 = st.columns([1, 1])
            with col1:
                if st.button("Update", key=f"update_{task['id']}"):
                    tm.update_task(task['id'], new_title, new_desc)
                    st.success("Task updated successfully!")
                    st.rerun()

            with col2:
                if st.button("Delete", key=f"delete_{task['id']}"):
                    tm.delete_task(task['id'])
                    st.warning("Task deleted.")
                    st.rerun()
else:
    st.info("No tasks available.")

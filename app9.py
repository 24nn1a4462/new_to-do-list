import streamlit as st
import json
import os

st.set_page_config(
    page_title="To-Do List",
    page_icon="📝",
    layout="centered"
)

FILE_NAME = "tasks.json"

# -------------------------------
# Load Tasks
# -------------------------------
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# -------------------------------
# Save Tasks
# -------------------------------
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

# -------------------------------
# Session State
# -------------------------------
if "tasks" not in st.session_state:
    st.session_state.tasks = load_tasks()

# -------------------------------
# Title
# -------------------------------
st.title("📝 To-Do List")
st.write("Manage your daily tasks efficiently!")

st.divider()

# -------------------------------
# Add New Task
# -------------------------------
with st.form("task_form"):

    task = st.text_input("Enter New Task")

    submitted = st.form_submit_button("➕ Add Task")

    if submitted:
        if task.strip():
            st.session_state.tasks.append(
                {
                    "task": task,
                    "done": False
                }
            )
            save_tasks(st.session_state.tasks)
            st.success("Task Added Successfully!")
        else:
            st.warning("Please enter a task.")

st.divider()

# -------------------------------
# Display Tasks
# -------------------------------
st.subheader("📋 My Tasks")

if len(st.session_state.tasks) == 0:
    st.info("No tasks available.")
else:

    remove_index = None

    for i, item in enumerate(st.session_state.tasks):

        col1, col2 = st.columns([8,1])

        with col1:
            done = st.checkbox(
                item["task"],
                value=item["done"],
                key=f"task_{i}"
            )

            st.session_state.tasks[i]["done"] = done

        with col2:
            if st.button("❌", key=f"delete_{i}"):
                remove_index = i

    if remove_index is not None:
        st.session_state.tasks.pop(remove_index)
        save_tasks(st.session_state.tasks)
        st.rerun()

save_tasks(st.session_state.tasks)

st.divider()

# -------------------------------
# Statistics
# -------------------------------
total = len(st.session_state.tasks)
completed = sum(task["done"] for task in st.session_state.tasks)
pending = total - completed

col1, col2, col3 = st.columns(3)

col1.metric("Total", total)
col2.metric("Completed", completed)
col3.metric("Pending", pending)
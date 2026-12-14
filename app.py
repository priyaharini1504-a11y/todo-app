import streamlit as st

st.title("My To-Do List")

if "tasks" not in st.session_state:
    st.session_state.tasks = []

with st.form("add_task", clear_on_submit=True):
    new_task = st.text_input("New task")
    if st.form_submit_button("Add task") and new_task.strip():
        st.session_state.tasks.append({"text": new_task.strip(), "done": False})

if not st.session_state.tasks:
    st.info("No tasks yet. Add your first one above.")

for i, task in enumerate(st.session_state.tasks):
    task["done"] = st.checkbox(task["text"], value=task["done"], key=f"task_{i}")

if st.session_state.tasks:
    done = sum(t["done"] for t in st.session_state.tasks)
    total = len(st.session_state.tasks)
    st.progress(done / total, text=f"{done} of {total} done")

    if st.button("Clear completed"):
        st.session_state.tasks = [t for t in st.session_state.tasks if not t["done"]]
        # Reset checkbox states so they don't carry over to other tasks
        for key in list(st.session_state.keys()):
            if str(key).startswith("task_"):
                del st.session_state[key]
        st.rerun()
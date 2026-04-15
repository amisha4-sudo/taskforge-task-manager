import streamlit as st

st.title("TaskForge")

task = st.text_input("Add Task")

if "tasks" not in st.session_state:
    st.session_state.tasks = []

if st.button("Add"):
    st.session_state.tasks.append(task)

st.write(st.session_state.tasks)

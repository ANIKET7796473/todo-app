import streamlit as st
import functions

# Load todos from your function
todos = functions.get_todos()

st.title("My Todo-App")
st.subheader("This is my Todo-App")
st.write("This is to increase your productivity")

# Show todos as checkboxes
for index, todo in enumerate(todos):
    st.checkbox(todo, key=f"todo_{index}")

# Input for adding a new todo
new_todo = st.text_input(label="", placeholder="Add New Todo...")

# If user types something, show it on screen
if new_todo:
    st.write("You just added:", new_todo)

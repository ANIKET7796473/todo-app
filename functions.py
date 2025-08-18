# functions.py

FILEPATH = "subfiles/todos.txt"

def get_todos(filepath=FILEPATH):
    """Read a text file and return the list of to-dos."""
    try:
        with open(filepath, "r") as file:
            todos = file.readlines()
    except FileNotFoundError:
        todos = []
    return todos


def write_todos(todos, filepath=FILEPATH):
    """Write the to-dos list to a text file."""
    with open(filepath, "w") as file:
        file.writelines(todos)

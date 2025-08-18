
import FreeSimpleGUI as sg
import functions
sg.theme("DarkGrey")
label = sg.Text("Type in a To-do")
input_box = sg.InputText(tooltip="Enter todo", key="Todo")
add_button = sg.Button("Add")
list_box = sg.Listbox(values=functions.get_todos(),
                      key="Listbox",
                      enable_events=True,
                      size=(50, 10))
edit_button = sg.Button("Edit")
complete_button = sg.Button("Complete")
exit_button = sg.Button("Exit")
# Create window
window = sg.Window(
    "My To-do app",
    layout=[
        [label],
        [input_box, add_button],
        [list_box, edit_button,complete_button],
        [exit_button]

    ],
    font=("Helvetica", 20)
)

while True:
    event, values = window.read()

    if event in (sg.WIN_CLOSED, "Exit"):
        break

    match event:
        case "Add":
            todos = functions.get_todos()
            new_todo = values['Todo'].strip() + '\n'
            if new_todo.strip():  # prevent adding empty todos
                todos.append(new_todo)
                functions.write_todos(todos)
                window["Listbox"].update(values=todos)
                window["Todo"].update(value="")

        case "Edit":
            try:
                todo_to_edit = values["Listbox"][0]
                new_todo = values["Todo"].strip() + '\n'
                todos = functions.get_todos()
                index = todos.index(todo_to_edit)
                todos[index] = new_todo
                functions.write_todos(todos)
                window["Listbox"].update(values=todos)
                window["Todo"].update(value="")
                
            except IndexError:
                sg.popup("Please select an item first.")
        case "Complete":
            try:
                todo_to_complete = values["Listbox"][0]
                todos = functions.get_todos()
                todos.remove(todo_to_complete)
                functions.write_todos(todos)
                window["Listbox"].update(values=todos)
                window["Todo"].update(value="")  # <-- also fix typo here ('Todo', not 'todo')
            except IndexError:
                sg.popup("Please select an item first.")

        case "Listbox":
            # When selecting an item from the list, show it in the input box
            window["Todo"].update(value=values["Listbox"][0])

window.close()



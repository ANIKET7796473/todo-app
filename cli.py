todos=[]
import time
while True:
    # get user input and strip space chars from it
    todo1 = input("type add  show,edit,complete or exit:")
    todo1 = todo1.strip()
    match todo1:
        #check if user action is "add
        case "add":
         todo = input("enter the todo:")+"\n"

         #file = open("subfiles/todos.txt", "r")
         #todos=file.readlines()
         #file.close()
         with open("subfiles/todos.txt", "r")as file:
           #content=file.read()
           todos = file.readlines()

         todos.append(todo)
         with open("subfiles/todos.txt", "w") as file:
           #file=open("subfiles/todos.txt", "w")
           file.writelines(todos)
          # file.close()
        case "show":
            #file = open("subfiles/todos.txt", "r")
            #todos=file.readlines()
            #file.close()
            with open("subfiles/todos.txt", "r") as file:
                todos = file.readlines()
                new_todos=[]
            for index,item in enumerate(todos):
             new_item=item.strip('\n')
             print(new_item)
             new_todos.append(new_item)

            #new_todos=[item.strip('\n') for item in new_todos]

            for index,item in enumerate(new_todos):
                item=item.strip('\n')
                #print(index,item)
                row=f"{index+1}-{item}"
                print(row)

                #print("hello",index,item)
                #print(f"length is,{index+1}")
                print(len(todos))
        case "edit":
              number=int(input("enter number of todo to edit"))
              number=number-1
              with open("subfiles/todos.txt", "r") as file:
                  todos = file.readlines()
                  print(todos)



              print(number)
              new_todo=input("new todo")
              todos[number] = new_todo+'\n'
              print(new_todo)
              with open("subfiles/todos.txt", "w") as file:
                  # file=open("subfiles/todos.txt", "w")
                  file.writelines(todos)

        case "complete":
           number = int(input("enter number of todo to edit"))

           with open("subfiles/todos.txt", "r") as file:
               todos = file.readlines()
               index=number-1
           todo_remove=todos[index].strip('\n')
           todos.pop(number-1)
           with open("subfiles/todos.txt", "w") as file:
               # file=open("subfiles/todos.txt", "w")
               file.writelines(todos)
               message=f"todo {todo_remove}was removed from the list"

        case "exit":
            break
        ###case x:
            ###print("hey,i am")
print("bye")




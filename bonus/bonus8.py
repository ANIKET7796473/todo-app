date=(input("enter date:"))
mood=input("how do yu rate  your mood:")
journal=input("let your thoughts flow:\n")


with open("../journal/date.txt", 'w') as file:
    file.write(mood)
    file.write(journal)

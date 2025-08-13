import json

with open("bonus.json","r") as f:
    data =f.read()
print(data)
data1 = json.loads(data)
print(data1)

for question in data1:
    print(question["questions_text"])
    for index,alternative in enumerate(question["alternatives"]):
        print(index + 1,"-",alternative["answer"])
        user=int(input("enter your answer"))
        question["user"]=user
print(data1)


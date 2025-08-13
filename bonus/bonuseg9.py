#from http.cookiejar import uppercase_escaped_char

password=input("enter the password:")
#result=[]
result={}

if len(password) >= 8:
    result["length"]=True
else:
    result["length"]=False
digit=  False
for i in password:
    if i.isdigit():
        digit=True

result["digits"]=digit
uppercase=False
for i in password:
    if i.isupper():
        uppercase=True
result["upper-case"]=uppercase






if all(result.values()):
     print("ok,this is strong password")
else:
     print("ok,this is weak password")
print(result)
print(result.values())

print(all(result))
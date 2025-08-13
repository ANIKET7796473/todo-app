import  glob
myfiles=glob.glob("files1/*.txt")

for filepath in myfiles:
    with open(filepath,"r") as f:
        print(f.read().upper())
print(myfiles)
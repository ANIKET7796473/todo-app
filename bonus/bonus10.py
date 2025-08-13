try:
     width=float(input("enter the width of the todos:"))
     length=float(input("enter the length of the todos:"))
     if width==length:
          exit("that lookslike square")
     area=length*width
     print(area)
except ValueError:
    print("error")
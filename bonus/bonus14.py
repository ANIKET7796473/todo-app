from zoneinfo import reset_tzpath


feet_inches=input("type feet and inches:")
def convert_feet_inches(feet_inches):
    parts=feet_inches.split(" ")
    feet=float(parts[0])
    inches=float(parts[0])
    meters=feet*0.3048+inches*0.0254
   # return f"{feet} feet and {inches} inches is equal to {meters} meters."
    return meters
print(convert_feet_inches(feet_inches))


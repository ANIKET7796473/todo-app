import csv
with open("wheather.csv","r") as f:
    reader = list(csv.reader(f))
city=input("enter city name")
for row in reader:
         if row[0]==city:
             print(row[1])

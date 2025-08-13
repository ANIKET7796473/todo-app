def get_avg():
    with open("../subfiles/data.txt", "r") as f:
        data = f.readlines()
    values=data[1:]
    values=[float(i) for i in values]
    avg=sum(values)/len(values)
    return  avg
avg=get_avg()
print(avg)
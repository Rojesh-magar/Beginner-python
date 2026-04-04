import json
import datetime

print("Enter -1 to exit")

while True:
    desc = str(input("Enter task: "))
    
    if desc == '-1':
        break
    
    created = str(datetime.datetime.now().strftime("%m/%d %H:%M"))
    
    try:
        with open("data.json", "r") as f:
            tasks = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        tasks = []
    
    index = len(tasks)
    
    data = {
        "Id" : index + 1,
        "Description" : desc,
        "created" : created
        }
    
    tasks.append(data)
    
    with open("data.json", "w") as f:
        json.dump(tasks, f, indent=2)


    

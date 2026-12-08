from datetime import datetime

# task 1: create a new log file

with open('demo.txt',"w") as file:
    timestamp =datetime.now()
    file.write(f"log created on {timestamp}\n")

print("log file created successfully!")

# task 2 : append 5 log entries

def add_logs():
    events=[
        "user logged in",
        "user viewed loging page",
        "user logged out",
        "system backup complete"
    ]

    with open("demo.txt","a") as file:
        for event in events:
            timestamp = datetime.now()
            file.write(f"{event}-{timestamp}\n")

print("2. five log entries added")
add_logs()

# task 3 : read entire file

with open("demo.txt","r") as file:
    txt=file.read()
    print(txt)

# task 4: read 3rd log entry from eof

from collections import deque

with open("demo.txt", "r") as file:
   txt=file.readlines()
   print(txt[-3])


with open("demo.txt", "r") as file:
    file.readline()
    file.readline()

    remaining_data = file.readline()
    print(remaining_data)
    
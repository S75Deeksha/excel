import csv

data = [
    ["Name", "Score", "Language"],
    ["Deeksha", 95, "Python"],
    ["Rahul", 88, "Java"],
    ["Anita", 92, "C++"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

print("students.csv created!")

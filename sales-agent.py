import csv

with open("clients.csv", encoding="utf-8-sig", newline="") as file:
    data = list(csv.DictReader(file))

for client in data:
    if client["status"].strip().lower() == "follow up":
        print("Follow up with:", client["name"])

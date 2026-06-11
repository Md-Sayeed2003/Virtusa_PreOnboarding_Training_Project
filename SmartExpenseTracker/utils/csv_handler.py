import csv
import os

CSV_FILE = "data/expenses.csv"

def load_data():
    if not os.path.exists(CSV_FILE):
        return []
    with open(CSV_FILE) as f:
        return list(csv.DictReader(f))

def save_all(data):
    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id","date","category","amount","description"])
        for row in data:
            writer.writerow(row.values())

def add_expense(row):
    data = load_data()
    next_id = max([int(d["id"]) for d in data], default=0) + 1
    row["id"] = next_id
    data.append(row)
    save_all(data)

def delete_expense(index):
    data = load_data()
    if 0 <= index < len(data):
        data.pop(index)
        save_all(data)
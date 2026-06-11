import tkinter as tk
from tkinter import ttk
from datetime import datetime
from utils.csv_handler import add_expense

CATEGORIES = ["Food","Travel","Bills","Shopping","Health","Entertainment","Education","Other"]

class AddPopup:
    def __init__(self, parent, refresh_callback):
        self.top = tk.Toplevel(parent)
        self.top.title("Add Expense")
        self.top.geometry("400x350")
        self.top.grab_set()

        self.refresh_callback = refresh_callback

        tk.Label(self.top, text="Date").pack()
        self.date = tk.Entry(self.top)
        self.date.insert(0, datetime.now().strftime("%d-%m-%Y"))
        self.date.pack()

        tk.Label(self.top, text="Category").pack()
        self.cat = ttk.Combobox(self.top, values=CATEGORIES)
        self.cat.pack()

        tk.Label(self.top, text="Amount").pack()
        self.amount = tk.Entry(self.top)
        self.amount.pack()

        tk.Label(self.top, text="Description").pack()
        self.desc = tk.Entry(self.top)
        self.desc.pack()

        self.err = tk.Label(self.top, fg="red")
        self.err.pack()

        tk.Button(self.top, text="Save", command=self.save).pack()

    def save(self):
        try:
            d = datetime.strptime(self.date.get(), "%d-%m-%Y")

            add_expense({
                "date": d.strftime("%Y-%m-%d"),
                "category": self.cat.get(),
                "amount": float(self.amount.get()),
                "description": self.desc.get()
            })

            self.top.destroy()
            self.refresh_callback()

        except:
            self.err.config(text="Invalid input!")
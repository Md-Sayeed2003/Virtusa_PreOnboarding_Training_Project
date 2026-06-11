import tkinter as tk
from tkinter import ttk
from utils.csv_handler import load_data, delete_expense
from utils.filters import filter_data
from utils.charts import draw_charts
from utils.insights import get_insights
from ui.add_popup import AddPopup

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class ExpenseDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Expense Tracker")
        self.root.geometry("1300x800")

        self.month = None
        self.year = None

        self.build_ui()
        self.refresh()

    def build_ui(self):
        # Top button
        btn = ttk.Button(self.root, text="Add Expense", command=self.open_popup)
        btn.pack(pady=5)

        # Table
        self.tree = ttk.Treeview(self.root, columns=("Date","Cat","Amt","Desc"), show="headings")
        for c in ("Date","Cat","Amt","Desc"):
            self.tree.heading(c, text=c)
        self.tree.pack(fill="both", expand=True, padx=10, pady=5)

        self.fig = plt.figure(figsize=(8,6))

        self.ax_pie = self.fig.add_subplot(2,2,1)
        self.ax_line = self.fig.add_subplot(2,2,2)
        self.ax_bar = self.fig.add_subplot(2,1,2)  

        self.canvas = FigureCanvasTkAgg(self.fig, master=self.root)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

        # Insights
        self.insight = tk.Label(self.root, font=("Segoe UI", 11))
        self.insight.pack(pady=5)

    def open_popup(self):
        AddPopup(self.root, self.refresh)

    def refresh(self):
        data = load_data()
        data = filter_data(data, self.month, self.year)

        # Refresh table
        for i in self.tree.get_children():
            self.tree.delete(i)

        for d in data:
            self.tree.insert("", "end", values=(
                d["date"],
                d["category"],
                f"₹{float(d['amount']):.2f}",
                d["description"]
            ))

        
        draw_charts(self.fig, (self.ax_pie, self.ax_line, self.ax_bar), data)
        self.canvas.draw()

        # Insights
        self.insight.config(text=get_insights(data))
import tkinter as tk
from tkinter import ttk, messagebox
import csv, os
from datetime import datetime
import matplotlib.pyplot as plt

FILE_NAME = "expenses.csv"

# ---------------- Initialize File ----------------
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Description", "Amount"])

# ---------------- Core Functions ----------------
def add_expense():
    category = category_entry.get()
    description = desc_entry.get()
    amount = amount_entry.get()

    if not category or not description or not amount:
        messagebox.showwarning("Input Error", "Please fill all fields.")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Invalid Input", "Amount must be a number.")
        return

    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, description, amount])

    messagebox.showinfo("Success", "Expense added successfully!")
    clear_entries()
    load_expenses()

def clear_entries():
    category_entry.delete(0, tk.END)
    desc_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

def load_expenses():
    for row in tree.get_children():
        tree.delete(row)

    if not os.path.exists(FILE_NAME):
        return

    total = 0
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader, None)
        for row in reader:
            if len(row) < 4:
                continue
            try:
                amount = float(row[3])
            except ValueError:
                continue
            tree.insert("", tk.END, values=row)
            total += amount

    total_label.config(text=f"💰 Total Spent: ₹{total}")

def show_summary():
    category_summary = {}
    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if len(row) < 4:
                continue
            category = row["Category"]
            try:
                amount = float(row["Amount"])
            except ValueError:
                continue
            category_summary[category] = category_summary.get(category, 0) + amount

    if not category_summary:
        messagebox.showinfo("No Data", "No expenses to show.")
        return

    plt.bar(category_summary.keys(), category_summary.values(), color="black")
    plt.title("Expenses by Category", color="black")
    plt.xlabel("Category")
    plt.ylabel("Amount (₹)")
    plt.show()

def delete_all():
    confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete all expenses?")
    if confirm:
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Description", "Amount"])
        load_expenses()

# ---------------- UI Setup ----------------
root = tk.Tk()
root.title("💵 Expense Tracker")
root.geometry("750x550")
root.config(bg="#0C2B4E")  # Dark navy blue background

initialize_file()

# ---------- Styles ----------
style = ttk.Style()
style.theme_use("clam")

# Treeview colors
style.configure(
    "Treeview",
    background="#101820",      # dark gray background
    foreground="white",
    fieldbackground="#101820",
    rowheight=25,
)
style.configure("Treeview.Heading", background="#000000", foreground="white", font=("Arial", 10, "bold"))
style.map("Treeview", background=[("selected", "#2C2C2C")])

# ---------- Input Frame ----------
input_frame = tk.Frame(root, bg="#0C2B4E")
input_frame.pack(pady=10)

label_style = {"bg": "#0C2B4E", "fg": "white", "font": ("Arial", 10, "bold")}

tk.Label(input_frame, text="Category:", **label_style).grid(row=0, column=0, padx=5, pady=5)
category_entry = tk.Entry(input_frame, bg="#101820", fg="white", insertbackground="white")
category_entry.grid(row=0, column=1, padx=5)

tk.Label(input_frame, text="Description:", **label_style).grid(row=0, column=2, padx=5, pady=5)
desc_entry = tk.Entry(input_frame, bg="#101820", fg="white", insertbackground="white")
desc_entry.grid(row=0, column=3, padx=5)

tk.Label(input_frame, text="Amount (₹):", **label_style).grid(row=0, column=4, padx=5, pady=5)
amount_entry = tk.Entry(input_frame, bg="#101820", fg="white", insertbackground="white")
amount_entry.grid(row=0, column=5, padx=5)

# ---------- Button Styling ----------
def style_button(btn):
    btn.config(
        font=("Arial", 10, "bold"),
        bg="#000000",      # black button color
        fg="white",        # white text
        relief="flat",
        activebackground="#222222",
        activeforeground="white",
        cursor="hand2",
        width=15,
        pady=5
    )

add_btn = tk.Button(root, text="➕ Add Expense", command=add_expense)
style_button(add_btn)
add_btn.pack(pady=5)

# ---------- Table ----------
columns = ("Date", "Category", "Description", "Amount")
tree = ttk.Treeview(root, columns=columns, show="headings", height=10)
for col in columns:
    tree.heading(col, text=col)
tree.pack(pady=10, fill="x", padx=20)

# Scrollbar
scrollbar = ttk.Scrollbar(root, orient="vertical", command=tree.yview)
tree.configure(yscroll=scrollbar.set)
scrollbar.pack(side="right", fill="y")

# ---------- Total Label ----------
total_label = tk.Label(root, text="💰 Total Spent: ₹0", bg="#0C2B4E", fg="white", font=("Arial", 12, "bold"))
total_label.pack(pady=5)

# ---------- Buttons Frame ----------
btn_frame = tk.Frame(root, bg="#0C2B4E")
btn_frame.pack(pady=10)

summary_btn = tk.Button(btn_frame, text="📊 Show Summary", command=show_summary)
style_button(summary_btn)
summary_btn.grid(row=0, column=0, padx=10)

delete_btn = tk.Button(btn_frame, text="🗑️ Delete All", command=delete_all)
style_button(delete_btn)
delete_btn.grid(row=0, column=1, padx=10)

refresh_btn = tk.Button(btn_frame, text="🔄 Refresh", command=load_expenses)
style_button(refresh_btn)
refresh_btn.grid(row=0, column=2, padx=10)

# ---------- Load Data ----------
load_expenses()
root.mainloop()

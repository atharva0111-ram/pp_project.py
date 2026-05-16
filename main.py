import tkinter as tk
from tkinter import messagebox

expenses = []
total_expense = 0

# Function to add expense
def add_expense():

    global total_expense

    # Get category
    category = entry_category.get()

    # Get amount
    amount = entry_amount.get()

    # Check empty fields
    if category == "" or amount == "":
        result_label.config(text="Enter all details")
        return

    # Check amount is number
    try:
        amount = float(amount)

    except:
        messagebox.showerror(
            "Error",
            "Enter numbers only in amount"
        )
        return

    # Add total expense
    total_expense = total_expense + amount

    # Save expense
    expenses.append((category, amount))

    # Show in listbox
    expense_list.insert(
        tk.END,
        category + "  -  ₹" + str(amount)
    )

    # Update total
    total_label.config(
        text="Total Expense : ₹" + str(total_expense)
    )

    # Clear boxes
    entry_category.delete(0, tk.END)
    entry_amount.delete(0, tk.END)

    # Success message
    result_label.config(text="Expense Added Successfully")


# Main Window
root = tk.Tk()

root.title("PG Student Expense Tracker")

root.geometry("400x450")


# Title
title = tk.Label(
    root,
    text="PG Expense Tracker",
    font=("Arial", 16, "bold")
)

title.pack(pady=10)


# Category
label_category = tk.Label(
    root,
    text="Enter Expense Category"
)

label_category.pack()

entry_category = tk.Entry(root)

entry_category.pack()


# Amount
label_amount = tk.Label(
    root,
    text="Enter Amount"
)

label_amount.pack()

entry_amount = tk.Entry(root)

entry_amount.pack()


# Add Button
add_button = tk.Button(
    root,
    text="Add Expense",
    command=add_expense
)

add_button.pack(pady=10)


# Expense List
expense_list = tk.Listbox(
    root,
    width=35,
    height=10
)

expense_list.pack(pady=10)


# Total Expense
total_label = tk.Label(
    root,
    text="Total Expense : ₹0",
    font=("Arial", 12, "bold")
)

total_label.pack()


# Result Label
result_label = tk.Label(
    root,
    text=""
)

result_label.pack()


# Run Window
root.mainloop()
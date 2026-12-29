#!/usr/bin/env python
# coding: utf-8

# In[3]:


import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

# Create CSV file if it does not exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Description", "Amount"])


# Add expense
def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
        category = input("Enter category: ")
        description = input("Enter description: ")
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be positive!")
            return

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date, category, description, amount])

        print("Expense added successfully!")

    except ValueError:
        print("Invalid date or amount!")


# Read expenses
def read_expenses():
    expenses = []

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            expenses.append(row)

    return expenses


# View all expenses
def view_expenses():
    expenses = read_expenses()

    if not expenses:
        print("No expenses found!")
        return

    for expense in expenses:
        print(expense)


# Total by category
def category_total():
    expenses = read_expenses()
    totals = {}

    for expense in expenses:
        category = expense["Category"]
        amount = float(expense["Amount"])

        totals[category] = totals.get(category, 0) + amount

    print("\nExpenses by Category:")
    for category, total in totals.items():
        print(category, ":", total)


# Total by month
def monthly_total():
    expenses = read_expenses()
    totals = {}

    for expense in expenses:
        month = expense["Date"][:7]
        amount = float(expense["Amount"])

        totals[month] = totals.get(month, 0) + amount

    print("\nExpenses by Month:")
    for month, total in totals.items():
        print(month, ":", total)


# Main menu
while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total by Category")
    print("4. Total by Month")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        category_total()

    elif choice == "4":
        monthly_total()

    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")


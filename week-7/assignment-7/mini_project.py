import os
import csv
from datetime import datetime

file_path = "../data/expenses.csv"

if not os.path.exists(file_path):
    print("Error: expenses.csv not found.")
else:
    expenses = []

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)

    food_expenses = []

    for expense in expenses:
        if expense["category"] == "Food":
            food_expenses.append(expense)

    total = 0

    for expense in food_expenses:
        total += expense["amount"]

    today = datetime.now()
    formatted_date = today.strftime("%B %d, %Y")

    with open("food_report.txt", "w") as report:
        report.write(f"Food Expense Report - generated {formatted_date}\n")

        for expense in food_expenses:
            report.write(
                f"{expense['date']}: ${expense['amount']:.2f}\n"
            )

        report.write(f"Total: ${total:.2f}\n")

    print("Food report generated successfully!")
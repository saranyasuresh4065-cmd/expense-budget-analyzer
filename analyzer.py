import csv

monthly_budget = 1500
category_totals = {}
total_spent = 0

with open("expenses.csv", mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        category = row["Category"]
        amount = float(row["Amount"])
        total_spent += amount
        category_totals[category] = category_totals.get(category, 0) + amount

lines = ["=== Expense & Budget Summary ==="]
for category, amt in category_totals.items():
    lines.append(f"{category}: ₹{amt:.0f}")

lines.append(f"\nTotal Spent: ₹{total_spent:.0f}")
lines.append(f"Budget Limit: ₹{monthly_budget}")

if total_spent > monthly_budget:
    lines.append(f"Alert: Budget exceeded by ₹{total_spent - monthly_budget:.0f}!")
else:
    lines.append(f"Status: Within budget! ₹{monthly_budget - total_spent:.0f} remaining.")

report_text = "\n".join(lines)
print(report_text)

with open("summary_report.txt", mode="w", encoding="utf-8") as report_file:
    report_file.write(report_text)

print("\nReport saved to summary_report.txt")
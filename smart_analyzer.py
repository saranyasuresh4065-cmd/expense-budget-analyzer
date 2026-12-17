import csv
import matplotlib.pyplot as plt

monthly_budget = 1500
category_totals = {}
total_spent = 0

tips = {
    "Food": "Plan weekly meals or set a per-meal cap on snacks/takeout to trim food expenses.",
    "Travel": "Use a monthly pass or bundle short trips to lower daily travel costs.",
    "Data": "Track monthly data usage before renewing add-on packs.",
    "Study": "Borrow reference books or check digital notes before buying new materials.",
}

with open("expenses.csv", mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        category = row["Category"].strip()
        amount = float(row["Amount"])
        total_spent += amount
        category_totals[category] = category_totals.get(category, 0) + amount

top_category = max(category_totals, key=category_totals.get)
top_amount = category_totals[top_category]
smart_tip = tips.get(
    top_category,
    f"Review '{top_category}' entries weekly to spot recurring costs you can reduce.",
)

lines = ["=== Smart Expense & Budget Summary ==="]
for category, amt in category_totals.items():
    lines.append(f"{category}: ₹{amt:.0f}")

lines.append(f"\nTotal Spent: ₹{total_spent:.0f}")
lines.append(f"Budget Limit: ₹{monthly_budget}")

if total_spent > monthly_budget:
    lines.append(f"Alert: Budget exceeded by ₹{total_spent - monthly_budget:.0f}!")
else:
    lines.append(f"Status: Within budget! ₹{monthly_budget - total_spent:.0f} remaining.")

lines.append(f"\nTop Spending Category: {top_category} (₹{top_amount:.0f})")
lines.append(f"Smart Tip: {smart_tip}")

report_text = "\n".join(lines)
print(report_text)

with open("summary_report.txt", mode="w", encoding="utf-8") as report_file:
    report_file.write(report_text)

categories = list(category_totals.keys())
amounts = list(category_totals.values())

plt.figure(figsize=(8, 5))
plt.bar(categories, amounts)
plt.title("Expenses by Category")
plt.xlabel("Category")
plt.ylabel("Amount (₹)")
plt.tight_layout()
plt.savefig("spending_chart.png")
plt.close()

print("\nUpdated summary_report.txt and saved spending_chart.png")
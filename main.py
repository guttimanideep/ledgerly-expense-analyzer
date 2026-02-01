import os
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------
# Read statement text
# -----------------------
with open("data/statement.txt", "r") as f:
    lines = f.readlines()

transactions = []

# -----------------------
# Rule-based parser
# -----------------------
for line in lines:
    parts = line.strip().split()

    date = parts[0]
    amount = float(parts[-1])
    description = " ".join(parts[1:-1])

    if amount >= 0:
        t_type = "credit"
        category = "Salary"
    else:
        t_type = "debit"
        amount = abs(amount)

        desc = description.lower()

        if "zomato" in desc or "swiggy" in desc:
            category = "Food"
        elif "uber" in desc or "ola" in desc:
            category = "Travel"
        elif "amazon" in desc or "flipkart" in desc:
            category = "Shopping"
        elif "netflix" in desc:
            category = "Entertainment"
        else:
            category = "Other"

    transactions.append({
        "date": date,
        "description": description,
        "amount": amount,
        "type": t_type,
        "category": category
    })

# -----------------------
# DataFrame
# -----------------------
df = pd.DataFrame(transactions)
df["date"] = pd.to_datetime(df["date"])

os.makedirs("output", exist_ok=True)
df.to_csv("output/transactions.csv", index=False)

# -----------------------
# Charts
# -----------------------
expense_df = df[df["type"] == "debit"]

# Pie chart
plt.figure()
expense_df.groupby("category")["amount"].sum().plot(
    kind="pie", autopct="%1.1f%%"
)
plt.title("Spending by Category")
plt.ylabel("")
plt.savefig("output/category_pie.png")
plt.close()

# Bar chart
plt.figure()
expense_df.groupby("date")["amount"].sum().plot(kind="bar")
plt.title("Daily Spending")
plt.xlabel("Date")
plt.ylabel("Amount")
plt.tight_layout()
plt.savefig("output/daily_spend.png")
plt.close()

print("✅ Ledgerly analysis complete. Check the output folder.")

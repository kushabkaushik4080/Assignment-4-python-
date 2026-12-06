import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
records = []

for i in range(n):
    label, sales = input().split()
    records.append([label, float(sales)])

df = pd.DataFrame(records, columns=["Label", "Sales"])

positions = list(range(n))

plt.figure(figsize=(8, 5))
plt.plot(positions, df["Sales"], marker="o")
plt.xticks(positions, df["Label"], rotation=45)
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

plt.figure(figsize=(8, 5))
sns.barplot(x=positions, y=df["Sales"])
plt.xticks(positions, df["Label"], rotation=45)
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

total = df["Sales"].sum()
highest = df.loc[df["Sales"].idxmax()]

print(f"Total Sales: {total:.2f}")
print("Highest Sales Label:", highest["Label"])
print(f"Highest Sales: {highest['Sales']:.2f}")
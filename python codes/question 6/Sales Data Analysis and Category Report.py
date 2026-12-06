import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns
from decimal import Decimal

n = int(input())
records = []

for i in range(n):
    product, category, quantity, price = input().split()

    records.append([
        product, category, int(quantity), Decimal(price)
    ])

df = pd.DataFrame(records, columns=[
    "Product", "Category", "Quantity", "Price"
])

df["Revenue"] = df["Quantity"] * df["Price"]

total = df["Revenue"].sum()

product_revenue = df.groupby("Product")["Revenue"].sum()

top_product = product_revenue.idxmax()

category_summary = df.groupby(
    "Category", as_index=False
)["Revenue"].sum()

print(f"Total Revenue: {total:.2f}")
print("Top Product:", top_product)
print(f"Top Product Revenue: {product_revenue[top_product]:.2f}")

print("Category-wise Revenue:")

for i, row in category_summary.iterrows():
    print(f"{row['Category']}: {row['Revenue']:.2f}")

category_summary["Revenue"] = category_summary["Revenue"].astype(float)

category_summary.to_csv(
    "category_report.csv",
    index=False,
    float_format="%.2f"
)

plt.figure(figsize=(8, 5))

sns.barplot(
    data=category_summary,
    x="Category",
    y="Revenue"
)

plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.close()
import pandas as pd

n = int(input())
records = []

for i in range(n):
    name, m1, m2, m3, attendance = input().split()

    records.append([
        name, float(m1), float(m2),
        float(m3), float(attendance)
    ])

df = pd.DataFrame(records, columns=[
    "Name", "Mark1", "Mark2", "Mark3", "Attendance"
])

df["Average"] = df[["Mark1", "Mark2", "Mark3"]].mean(axis=1)

passed = (
    (df["Mark1"] >= 40) &
    (df["Mark2"] >= 40) &
    (df["Mark3"] >= 40) &
    (df["Attendance"] >= 75)
)

df["Result"] = passed.map({True: "Pass", False: "Fail"})

for i, row in df.iterrows():
    print(f"{row['Name']}: {row['Average']:.2f}")

class_average = df["Average"].mean()
topper = df.loc[df["Average"].idxmax()]

print(f"Class Average: {class_average:.2f}")
print(f"Topper: {topper['Name']}")
print(f"Highest Average: {topper['Average']:.2f}")
print("Passed Students:", passed.sum())

failed = df.loc[~passed, "Name"].tolist()

print("Failed Students:", ", ".join(failed) if failed else "None")

df.to_csv("student_report.csv", index=False, float_format="%.2f")
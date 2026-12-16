import pandas as pd

df = pd.read_csv("students.csv")

print("FIRST 5 ROWS")
print(df.head())

print("\nLAST 5 ROWS")
print(df.tail())

print("\nDATA TYPES")
print(df.dtypes)

print("\nSUMMARY")
print(df.describe())

print("\nMEAN:", df["Marks"].mean())
print("MEDIAN:", df["Marks"].median())
print("MINIMUM:", df["Marks"].min())
print("MAXIMUM:", df["Marks"].max())

print("\nFILTERED STUDENTS")
filtered = df[df["Marks"] > 80]
print(filtered)

print("\nSELECTED COLUMNS")
print(df[["Name", "Marks"]])

print("\nFIRST 3 RECORDS")
print(df.iloc[:3])

filtered.to_csv("filtered_students.csv", index=False)

print("\nFiltered data saved successfully!")
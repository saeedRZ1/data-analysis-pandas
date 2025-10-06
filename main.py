import pandas as pd

# Sample dataset
data = {
    "Name": ["Ali", "Sara", "Reza", "Mina"],
    "Age": [23, 29, 31, 25],
    "Score": [85, 90, 88, 76]
}

# Create DataFrame
df = pd.DataFrame(data)
print("Dataset:")
print(df)

# Basic analysis
print("\nAverage Age:", df["Age"].mean())
print("Highest Score:", df["Score"].max())

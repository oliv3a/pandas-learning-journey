import pandas as pd

data = {
    "Name": ["Alex", "Ben", None, "David"],
    "Score": [85, None, 90, 45],
    "Subject": ["Math", "Math", "CS", None]
}

df = pd.DataFrame(data)
print(df.isnull())
df.clean = df.dropna()
print(df.clean)
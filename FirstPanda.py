import pandas as pd

data = {
    "Name": ["Alex", "Ben", "Chris"],
    "Subject": ["Math", "Math", "CS"],
    "Score": [85, 60, 90]
}

df = pd.DataFrame(data)

print(df)
print(df[df["Score"] > 70])
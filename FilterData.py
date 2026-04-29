import pandas as pd
data = {
    "Name" : ["Ben","Tom","Dave"],
    "Course" : ["CS","CE","CS"],
    "GPA" : [3.9,3.7,4.0]
}

df = pd.DataFrame(data)
print("CS students:\n")
print(df[df["Course"] == "CS"])

print("CE students:\n")
print(df[df["Course"] == "CE"])

print("GPA >= 3.9:\n")
print(df[df["GPA"] >= 3.9])



print(df.dtypes)
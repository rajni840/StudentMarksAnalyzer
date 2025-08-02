import pandas as pd
df=pd.read_csv("students.csv")
df["Average"]=df[["Math","Science","English"]].mean(axis=1)
df["Result"]=df["Average"].apply(lambda x:"Pass" if x>=40 else "Fail")
print("📊 Data with Averages:")
print("✅ Final Data:")
print(df)
print("Total Students:",len(df))

print("Passed",len(df[df["Result"]=="Pass"]))
print("Fail",len(df[df["Result"]=="Fail"]))

topper=df.loc[df["Average"].idxmax()]
print(f"🏆 Topper:{topper['Name']} with average {topper['Average']}")

import matplotlib.pyplot as plt
plt.figure(figsize=(8,5))
plt.bar(df["Name"],df["Average"],color="skyblue")
plt.title("Student Average Marks")
plt.xlabel("Student Name")
plt.ylabel("Average Marks")
plt.grid(True)
plt.show()
df.to_csv("final_report.csv", index=False)
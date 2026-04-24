import pandas as pd
import matplotlib.pyplot as plt

# Load the data
df = pd.read_csv("students.csv")

# Calculate total and average marks
df["Total"] = df["Math"] + df["Science"] + df["English"] + df["Tamil"]
df["Average"] = df["Total"] / 4

# Pass or Fail (pass if average >= 60)
df["Result"] = df["Average"].apply(lambda x: "Pass" if x >= 60 else "Fail")

# Print the full result
print("===== Student Report =====")
print(df[["Name", "Total", "Average", "Result"]])

# Topper
topper = df[df["Total"] == df["Total"].max()]["Name"].values[0]
print(f"\n🏆 Topper: {topper}")

# Pass and fail count
print(f"✅ Passed: {df[df['Result'] == 'Pass'].shape[0]} students")
print(f"❌ Failed: {df[df['Result'] == 'Fail'].shape[0]} students")

# Bar chart - Average marks per student
plt.figure(figsize=(10, 5))
plt.bar(df["Name"], df["Average"], color="skyblue")
plt.title("Average Marks per Student")
plt.xlabel("Student Name")
plt.ylabel("Average Marks")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("average_marks.png")
plt.show()
print("\n📊 Chart saved as average_marks.png")
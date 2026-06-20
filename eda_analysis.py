import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/student_data.csv")

print("Shape of Dataset:", df.shape)

print("\nColumns:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nSummary Statistics:")
print(df.describe(include="all"))

# Calculate average marks
df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)

print("\nStudent Averages:")
print(df[["Student", "Average"]])

# Top student
top_student = df.loc[df["Average"].idxmax()]

print("\nTop Student:")
print(top_student)

# Bar chart
plt.bar(df["Student"], df["Average"])
plt.title("Average Marks of Students")
plt.xlabel("Student")
plt.ylabel("Average Marks")
plt.xticks(rotation=45)
plt.show()

# Gender distribution
df["Gender"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Gender Distribution")
plt.ylabel("")
plt.show()

print("\nEDA Completed Successfully!")
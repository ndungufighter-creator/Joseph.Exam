import pandas as pd
import numpy as np
import matplotlib.pyplot as plt



# Load dataset (spreadsheet)
df = pd.read_csv("students.csv")

# Display first rows
print("First 5 rows:")
print(df.head())



# Check info
print("\nDataset Info:")
print(df.info())



# Clean data (remove missing values)
df = df.dropna()

# Basic statistics
print("\nStatistics:")
print(df.describe())



# Analysis: average score
avg_score = df["score"].mean()
print("\nAverage Score:", avg_score)



# Visualization: Score distribution
plt.hist(df["score"])
plt.title("Score Distribution")
plt.xlabel("Scores")
plt.ylabel("Frequency")
plt.show()
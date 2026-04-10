import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression




# Load dataset FIRST
df = pd.read_csv("students.csv")



# Optional: check data
print(df.head())



# Features and target
X = df[["hours_studied"]]
y = df["score"]



# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)



# Create model
model = LinearRegression()



# Train model
model.fit(X_train, y_train)



# Make predictions
predictions = model.predict(X_test)

print("\nPredicted Scores:")
print(predictions)
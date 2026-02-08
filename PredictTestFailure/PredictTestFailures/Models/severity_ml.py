import pandas as pd
from sklearn.linear_model import LogisticRegression

# Load data
df = pd.read_csv("../TrainingData/Data1.csv")

# Weighted defect score
df["defect_score"] = (
        df["critical"] * 5 +
        df["high"] * 3 +
        df["medium"] * 2 +
        df["low"] * 1
)

print("\nDataset with Defect Score:")
print(df)

# Features
X = df[["code_changes", "defect_score"]]

# Label
y = df["test_failed"]

# Create model
model = LogisticRegression()

# Train
model.fit(X, y)

# Predict new test
new_test = [[6, 8]]   # 6 code changes, defect score 8
prediction = model.predict(new_test)

if prediction[0] == 1:
    print("\nPrediction: Test likely to FAIL")
else:
    print("\nPrediction: Test likely to PASS")

import pandas as pd
from sklearn.linear_model import LogisticRegression

# Create sample QA data
data = {
    "code_changes": [2, 5, 1, 10, 7, 3],
    "past_defects": [0, 2, 0, 5, 3, 1],
    "test_failed": [0, 1, 0, 1, 1, 0]
}

df = pd.DataFrame(data)

# Input features
X = df[["code_changes", "past_defects"]]

# Output
y = df["test_failed"]

# Create ML model
model = LogisticRegression()

# Train model
model.fit(X, y)

# Predict new test
new_test = [[6, 2]]   # 6 code changes, 2 past defects
prediction = model.predict(new_test)

if prediction[0] == 1:
    print("Test likely to FAIL")
else:
    print("Test likely to PASS")

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("../TrainingData/test_history.csv")

X = df[["lines_changed","module_fail_rate","test_last_failed","priority"]]
y = df["failed"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))

df["risk"] = model.predict_proba(X)[:,1]

priority_tests = df.sort_values(by="risk", ascending=False)

print(priority_tests[["test_id","risk"]])

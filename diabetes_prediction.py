# Diabetes Prediction Project
# Author: Khushboo Kumari

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# -------------------------------
# 1. Load Dataset
# -------------------------------
data = pd.read_csv("diabetes.csv")

# Column names set (dataset me header nahi tha)
data.columns = [
    "Pregnancies", "Glucose", "BloodPressure", "SkinThickness",
    "Insulin", "BMI", "DiabetesPedigreeFunction", "Age", "Outcome"
]

print("Dataset Loaded Successfully")
print(data.head())


# -------------------------------
# 2. Features and Target
# -------------------------------
X = data.drop("Outcome", axis=1)
y = data["Outcome"]


# -------------------------------
# 3. Train-Test Split
# -------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Data Split Completed")


# -------------------------------
# 4. Logistic Regression Model
# -------------------------------
log_model = LogisticRegression(max_iter=1000)
log_model.fit(X_train, y_train)

log_pred = log_model.predict(X_test)

print("\nLogistic Regression Results")
print("Accuracy:", accuracy_score(y_test, log_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, log_pred))
print("Classification Report:\n", classification_report(y_test, log_pred))


# -------------------------------
# 5. Random Forest Model
# -------------------------------
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

rf_pred = rf_model.predict(X_test)

print("\nRandom Forest Results")
print("Accuracy:", accuracy_score(y_test, rf_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, rf_pred))
print("Classification Report:\n", classification_report(y_test, rf_pred))


# -------------------------------
# 6. Final Conclusion
# -------------------------------
print("\nConclusion:")
print("Random Forest performs better than Logistic Regression for this dataset.")
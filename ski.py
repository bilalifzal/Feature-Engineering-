from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import pandas as pd
import numpy as np
data = {
    'Study_Hours': [2, 3, 5, 7, 8, 9, 10, 12],
    'Sleep_Hours': [8, 7, 7, 6, 6, 5, 5, 4]
}
labels = [0, 0, 0, 1, 1, 1, 1, 1] 
X = pd.DataFrame(data) 
y = np.array(labels)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print("Model train ho raha hai...")
model = LogisticRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print("---------------------------------")
print("Model ki Predictions:", predictions)
print("Asal Values:", y_test)
accuracy = accuracy_score(y_test, predictions)
print(f"Model Accuracy: {accuracy * 100}%")
print("---------------------------------")
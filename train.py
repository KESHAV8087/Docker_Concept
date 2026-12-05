from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load a small built-in dataset. No download needed.
X, y = load_iris(return_X_y=True)

# Split into train and test sets.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train a simple model.
model = RandomForestClassifier(n_estimators=50, random_state=42)
model.fit(X_train, y_train)

# Evaluate and print the result.
preds = model.predict(X_test)
accuracy = accuracy_score(y_test, preds)

print("Model trained successfully inside the container.")
print(f"Test accuracy: {accuracy:.4f}")
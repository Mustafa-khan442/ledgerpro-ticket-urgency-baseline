
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv('tickets.csv')

# Print total tickets
print("Total Tickets:", len(df))

# Separate input and output
X = df['Subject'] + " " + df['Body']
Y = df['Urgency']

# Split dataset into 80% training and 20% testing
X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y,
    test_size=0.2,
    random_state=32,
    stratify=Y
)

# Print training and testing sizes
print("Training Tickets:", len(X_train))
print("Testing Tickets:", len(X_test))

# Baseline rule
def baseline_rule(text):
    text = text.lower()

    if 'missing' in text or 'locked' in text:
        return 'High'
    else:
        return 'Low'

# Make predictions
predictions = X_test.apply(baseline_rule)

# Calculate accuracy
accuracy = accuracy_score(Y_test, predictions)

# Print results
print("Actual:", list(Y_test))
print("Predicted:", list(predictions))
print("Baseline Accuracy:", accuracy * 100, "%")

# Save train/test split
split_data = pd.DataFrame({
    'Text': list(X_train) + list(X_test),
    'Urgency': list(Y_train) + list(Y_test),
    'Split': ['Train'] * len(X_train) + ['Test'] * len(X_test)
})

split_data.to_csv('train_test_split.csv', index=False)

# Save baseline predictions
results = pd.DataFrame({
    'Text': list(X_test),
    'Actual': list(Y_test),
    'Predicted': list(predictions)
})

results.to_csv('baseline_predictions.csv', index=False)

print("Split saved: train_test_split.csv")
print("Predictions saved: baseline_predictions.csv")

print("\nClass Distribution:")
print(df['Urgency'].value_counts())

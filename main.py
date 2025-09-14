import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import LabelEncoder

# Generate synthetic data
data = {
    'age': np.random.randint(20, 80, 100),
    'gender': np.random.choice(['Male', 'Female'], 100),
    'symptom1': np.random.choice(['Yes', 'No'], 100),
    'symptom2': np.random.choice(['Yes', 'No'], 100),
    'symptom3': np.random.choice(['Yes', 'No'], 100),
    'medical_history': np.random.choice(['Diabetes', 'Heart Disease', 'None'], 100),
    'disease': np.random.choice(['Disease A', 'Disease B', 'No Disease'], 100)
}

df = pd.DataFrame(data)

# Preprocess the data
le = LabelEncoder()
df['gender'] = le.fit_transform(df['gender']) # Male: 1, Female: 0
df['symptom1'] = df['symptom1'].map({'Yes': 1, 'No': 0})
df['symptom2'] = df['symptom2'].map({'Yes': 1, 'No': 0})
df['symptom3'] = df['symptom3'].map({'Yes': 1, 'No': 0})
df['medical_history'] = le.fit_transform(df['medical_history']) # Assign numerical values
df['disease'] = le.fit_transform(df['disease']) # Assign numerical values

# Split data into features (X) and target (y)
X = df.drop('disease', axis=1)
y = df['disease']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Train a Random Forest Classifier model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy}")
print(classification_report(y_test, y_pred))

# Example prediction for a new patient
new_patient = pd.DataFrame({
    'age': [55],
    'gender': [1], # Male
    'symptom1': [1], # Yes
    'symptom2': [0], # No
    'symptom3': [1], # Yes
    'medical_history': [0] # Diabetes
})

prediction = model.predict(new_patient)
print(f"Predicted disease for the new patient: {prediction[0]}")
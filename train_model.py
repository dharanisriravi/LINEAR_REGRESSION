
import pandas as pd
import pickle
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder

# Load data
data = pd.read_csv("calories_data.csv")

# Encode categorical columns
le_gender = LabelEncoder()
le_activity = LabelEncoder()
data['Gender'] = le_gender.fit_transform(data['Gender'])
data['Activity'] = le_activity.fit_transform(data['Activity'])

# Features and target
X = data[['Age', 'Gender', 'Duration', 'Activity']]
y = data['Calories_Burned']

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model and encoders
with open("model/calories_model.pkl", "wb") as f:
    pickle.dump((model, le_gender, le_activity), f)

print("Model trained and saved.")


from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load model and encoders
with open("model/calories_model.pkl", "rb") as f:
    model, le_gender, le_activity = pickle.load(f)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    age = int(request.form["age"])
    gender = le_gender.transform([request.form["gender"]])[0]
    duration = float(request.form["duration"])
    activity = le_activity.transform([request.form["activity"]])[0]

    features = np.array([[age, gender, duration, activity]])
    prediction = model.predict(features)[0]
    prediction = round(prediction, 2)

    return render_template("result.html", calories=prediction)

if __name__ == "__main__":
    app.run(debug=True)


# Calories Burned Estimator

A simple web application that estimates the number of calories burned based on user input such as age, gender, activity type, and duration.
The model is trained using Linear Regression  and is served through a Flask web interface with a clean UI.

## Features
Predict calories burned for different activities.

Beautiful and responsive HTML/CSS UI.

Easy to customize with your own dataset.

Trained model stored as .pkl for quick loading.

Real-time prediction using Flask.

## Project Structure

![alt text](image.png)

## Dataset Format

Your CSV file (calories_data.csv) must have these exact headers:


Age,Gender,Duration,Activity,Calories
25,Male,30,Running,300
30,Female,45,Walking,200
22,Male,20,Cycling,150
35,Female,60,Running,500


Age: Integer

Gender: "Male" or "Female"

Duration: Minutes (float/int)

Activity: Activity type (e.g., Running, Walking, Cycling)

Calories: Calories burned (numeric target)

## Installation

1. Clone the repository

git clone https://github.com/your-username/calories-burned-estimator.git
cd calories-burned-estimator

2. Install dependencies

pip install -r requirements.txt

3. Train the model

python train_model.py

4. Run the Flask app

python app.py

5. Usage
Open your browser and go to:

http://127.0.0.1:5000/
Enter your age, gender, duration, and activity.

Click Estimate Calories.

View the predicted calories burned.

## Requirements

Your requirements.txt should include:

Flask
pandas
scikit-learn

## INPUT PREVIWE

![alt text](image-1.png)


## OUTPUT PREVIWE

![alt text](image-2.png)


## AUTHOR

R.DHARANI SRI
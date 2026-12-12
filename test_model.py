import joblib
import pandas as pd

# Load Saved Model
model = joblib.load("models/best_model.pkl")

print("Credit Scoring Model Loaded!")

# Customer Details
customer = pd.DataFrame([{
    'person_age': 25,
    'person_income': 500000,
    'person_home_ownership': 'RENT',
    'person_emp_length': 3,
    'loan_intent': 'EDUCATION',
    'loan_grade': 'B',
    'loan_amnt': 100000,
    'loan_int_rate': 10.5,
    'loan_percent_income': 0.20,
    'cb_person_default_on_file': 'N',
    'cb_person_cred_hist_length': 4
}])

# Make Prediction
prediction = model.predict(customer)

# Calculate Default Probability

probability = model.predict_proba(customer)[0][1]

print("\nDefault Probability:")
print(round(probability * 100, 2), "%")

# Display Result
print("\nCustomer Credit Risk:")

if prediction[0] == 1:
    print("HIGHER DEFAULT RISK")
else:
    print("LOWER DEFAULT RISK")
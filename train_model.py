import pandas as pd
import joblib

# Load the dataset
df = pd.read_csv("dataset/credit_risk_dataset.csv")

# Display first 5 rows
print(df.head())
# Check number of rows and columns
print("Dataset Shape:")
print(df.shape)

# Display column information
print("\nDataset Information:")
df.info()

# Display column names
print("\nColumn Names:")
print(df.columns.tolist())

# Check missing values

print("\nMissing Values:")

print(df.isnull().sum())

print("\nMissing Values Count:")

print(df.isnull().sum())

# Check duplicate records

print("\nDuplicate Records:")

print(df.duplicated().sum())

# Remove duplicate records

print("\nBefore Removing Duplicates:")
print(df.shape)

df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df.shape)

# Handle Missing Values

df["person_emp_length"] = df["person_emp_length"].fillna(
    df["person_emp_length"].median()
)

df["loan_int_rate"] = df["loan_int_rate"].fillna(
    df["loan_int_rate"].median()
)

# Check Missing Values Again

print("\nMissing Values After Filling:")

print(df.isnull().sum())

# Separate Numerical and Categorical Columns

# Separate Numerical and Categorical Columns

numerical_columns = df.select_dtypes(
    include=['int64', 'float64']
).columns.tolist()

# Remove target column
numerical_columns.remove('loan_status')

categorical_columns = df.select_dtypes(
    include=['str']
).columns.tolist()


print("\nNumerical Columns:")
print(numerical_columns)

print("\nCategorical Columns:")
print(categorical_columns)

print("\nTarget Column:")
print('loan_status')

# One-Hot Encoding

encoded_data = pd.get_dummies(
    df,
    columns=categorical_columns
)

print("\nEncoded Dataset:")
print(encoded_data.head())

# STEP 19 - Split Input and Output

X = df.drop('loan_status', axis=1)

y = df['loan_status']


# Split Training and Testing Data

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# Display Dataset Sizes

print("\nTraining Data:", X_train.shape)

print("Testing Data:", X_test.shape)

print("Training Labels:", y_train.shape)

print("Testing Labels:", y_test.shape)

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Numerical Data Processing
numerical_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='median')),
    ('scaler', StandardScaler())
])

# Categorical Data Processing
categorical_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('encoder', OneHotEncoder(handle_unknown='ignore'))
])

# Combine Both Processing Methods
preprocessor = ColumnTransformer(transformers=[
    ('num', numerical_transformer, numerical_columns),
    ('cat', categorical_transformer, categorical_columns)
])

# Create Logistic Regression Model
model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', LogisticRegression(max_iter=1000))
])

print("\nLogistic Regression Model Created Successfully!")

# STEP 21 - Train Logistic Regression

print("\nTraining Started...")

model.fit(X_train, y_train)

print("Training Completed Successfully!")

# STEP 22 - Test the Model

print("\nTesting Started...")

y_pred = model.predict(X_test)

print("Testing Completed Successfully!")

print("\nFirst 10 Predictions:")
print(y_pred[:10])

print("\nActual Answers:")
print(y_test.iloc[:10].values)

# STEP 23 - Calculate Accuracy
from sklearn.metrics import accuracy_score
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:")
print(accuracy * 100, "%")

from sklearn.metrics import precision_score, recall_score

# STEP 24 - Precision and Recall

precision = precision_score(y_test, y_pred)

recall = recall_score(y_test, y_pred)

print("\nModel Precision:")
print(precision * 100, "%")

print("\nModel Recall:")
print(recall * 100, "%")

from sklearn.metrics import f1_score

# STEP 25 - F1 Score

f1 = f1_score(y_test, y_pred)

print("\nModel F1 Score:")
print(f1 * 100, "%")

from sklearn.metrics import roc_auc_score

# STEP 26 - ROC AUC Score

y_prob = model.predict_proba(X_test)[:, 1]

roc_auc = roc_auc_score(y_test, y_prob)

print("\nROC-AUC Score:")
print(roc_auc)

from sklearn.metrics import confusion_matrix

# STEP 27 - Confusion Matrix

cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")

print(cm)


# STEP 63 - Save Model Performance Metrics

performance_metrics = {
    "Accuracy": round(accuracy * 100, 2),
    "Precision": round(precision * 100, 2),
    "Recall": round(recall * 100, 2),
    "F1 Score": round(f1 * 100, 2),
    "ROC-AUC": round(roc_auc * 100, 2)
}

joblib.dump(
    performance_metrics,
    "models/performance_metrics.pkl"
)

print("\nModel Performance Metrics Saved Successfully!")

# STEP 67 - Save ROC Curve Data

from sklearn.metrics import roc_curve, auc

best_probabilities = best_model.predict_proba(X_test)[:, 1]

fpr, tpr, thresholds = roc_curve(
    y_test,
    best_probabilities
)

roc_auc_best = auc(fpr, tpr)

roc_data = pd.DataFrame({
    "False Positive Rate": fpr,
    "True Positive Rate": tpr
})

joblib.dump(
    roc_data,
    "models/roc_curve.pkl"
)

print("\nROC Curve Data Saved Successfully!")
print("Best Model ROC-AUC:", round(roc_auc_best, 4))
print(best_model)
import matplotlib.pyplot as plt
import seaborn as sns

# STEP 28 - Confusion Matrix Visualization

plt.figure(figsize=(6, 4))

sns.heatmap(
    cm,
    annot=True,
    fmt='d',
    cmap='Blues',
    xticklabels=['No Default', 'Default'],
    yticklabels=['No Default', 'Default']
)

plt.xlabel("Predicted Values")
plt.ylabel("Actual Values")

plt.title("Credit Risk Confusion Matrix")

plt.show()

from sklearn.metrics import classification_report

# STEP 29 - Classification Report

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=['No Default', 'Default']
    )
)

from sklearn.tree import DecisionTreeClassifier

# STEP 30 - Decision Tree Model

print("\nDecision Tree Training Started...")

decision_tree_model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', DecisionTreeClassifier(
        max_depth=8,
        random_state=42,
        class_weight='balanced'
    ))
])

from sklearn.tree import DecisionTreeClassifier

# Train Decision Tree
decision_tree_model.fit(X_train, y_train)

print("Decision Tree Training Completed!")

# Make Predictions
dt_predictions = decision_tree_model.predict(X_test)

# Calculate Accuracy
dt_accuracy = accuracy_score(y_test, dt_predictions)

print("\nDecision Tree Accuracy:")
print(dt_accuracy * 100, "%")

from sklearn.ensemble import RandomForestClassifier

# STEP 31 - Random Forest Model

print("\nRandom Forest Training Started...")

random_forest_model = Pipeline(steps=[
    ('preprocessor', preprocessor),

    ('classifier', RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        random_state=42,
        class_weight='balanced',
        n_jobs=-1
    ))
])

from sklearn.ensemble import RandomForestClassifier


# Train Random Forest
random_forest_model.fit(X_train, y_train)

print("Random Forest Training Completed!")

# Make Predictions
rf_predictions = random_forest_model.predict(X_test)

# Calculate Accuracy
rf_accuracy = accuracy_score(y_test, rf_predictions)

print("\nRandom Forest Accuracy:")
print(rf_accuracy * 100, "%")

# STEP 32 - Model Comparison

models = {
    "Logistic Regression": accuracy,
    "Decision Tree": dt_accuracy,
    "Random Forest": rf_accuracy
}

# STEP 64 - Save Model Comparison

model_comparison = pd.DataFrame({
    "Model": [
        "Logistic Regression",
        "Decision Tree",
        "Random Forest"
    ],
    "Accuracy": [
        accuracy * 100,
        dt_accuracy * 100,
        rf_accuracy * 100
    ]
})

joblib.dump(
    model_comparison,
    "models/model_comparison.pkl"
)

print("\nModel Comparison Saved Successfully!")

print("\n========== MODEL COMPARISON ==========")

for model_name, score in models.items():
    print(model_name, ":", round(score * 100, 2), "%")

# Find Best Model

best_model_name = max(models, key=models.get)

print("\nBest Model:", best_model_name)

print("Best Accuracy:", round(
    models[best_model_name] * 100, 2
), "%")

import joblib

# STEP 34 - Save Best Model

trained_models = {
    "Logistic Regression": model,
    "Decision Tree": decision_tree_model,
    "Random Forest": random_forest_model
}

# Select Best Model
best_model = trained_models[best_model_name]

# Save Model
joblib.dump(
    best_model,
    "models/best_model.pkl"
)

# STEP 66 - Best Model Confusion Matrix

from sklearn.metrics import confusion_matrix

best_predictions = best_model.predict(X_test)

best_cm = confusion_matrix(
    y_test,
    best_predictions
)

joblib.dump(best_cm,"models/confusion_matrix.pkl"
)

print("\nBest Model Confusion Matrix Saved Successfully!")
print(best_cm)

print("\nBest Model Saved Successfully!")
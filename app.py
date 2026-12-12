import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime

if "probability" not in st.session_state:
    st.session_state.probability = None

import streamlit as st
import pandas as pd
import joblib

# Page Configuration
st.set_page_config(
    page_title="CREDITIQ | AI Credit Intelligence",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)
# Session State
if "probability" not in st.session_state:
    st.session_state.probability = None

if "prediction" not in st.session_state:
    st.session_state.prediction = None

if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []

# SIDEBAR NAVIGATION

st.sidebar.markdown("## 💎 CREDITIQ")
st.sidebar.caption("CREDIT INTELLIGENCE")
st.sidebar.divider()

selected_page = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Overview",
        "💳 Credit Prediction",
        "📊 Analytics",
        "🧠 Model Insights",
        "📁 Prediction History"
    ]
)

st.sidebar.divider()
st.sidebar.success("● AI ENGINE ONLINE")
st.sidebar.caption("CREDITIQ VERSION 1.0")

# STEP 79.3 - CREDITIQ Sidebar Navigation

st.sidebar.markdown(
    """
<div style="padding:15px 5px 20px 5px;">
<h1 style="font-size:30px;font-weight:900;background:linear-gradient(90deg,#E9D5FF,#A855F7);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:0;">💎 CREDITIQ</h1>
<p style="color:#A99AB8;font-size:11px;letter-spacing:2px;margin-top:5px;">CREDIT INTELLIGENCE</p>
</div>
    """,
    unsafe_allow_html=True
)

st.sidebar.divider()

if selected_page == "🏠 Overview":

# STEP 79.4 - Dashboard Header

    col1, col2 = st.columns([3, 1])

    with col1:
        st.caption("NEXT-GEN FINANCIAL INTELLIGENCE")
        st.title("Welcome back, User 👋")
        st.write(
        "Monitor credit risk, customer insights and AI model performance."
    )

    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        st.success("● AI ENGINE ACTIVE")

    st.divider()

st.sidebar.divider()

st.sidebar.success("AI ENGINE ONLINE")

st.sidebar.caption("CREDITIQ VERSION 1.0")

st.sidebar.markdown("---")

st.sidebar.caption("AI ENGINE • ONLINE")
st.sidebar.caption("CREDITIQ v1.0")

if selected_page == "💳 Credit Prediction":

    st.header("Customer Information")

    person_age = st.number_input(
    "Customer Age",
    min_value=18,
    max_value=100,
    value=25
)

    person_income = st.number_input(
    "Annual Income",
    min_value=0,
    value=500000
)

    person_emp_length = st.number_input(
    "Employment Length (Years)",
    min_value=0.0,
    value=3.0
)

    person_home_ownership = st.selectbox(
    "Home Ownership",
    ["RENT", "OWN", "MORTGAGE", "OTHER"]
)

    st.header("Loan Information")

    loan_intent = st.selectbox(
    "Loan Purpose",
    [
        "EDUCATION",
        "MEDICAL",
        "VENTURE",
        "PERSONAL",
        "DEBTCONSOLIDATION",
        "HOMEIMPROVEMENT"
    ]
)

    loan_grade = st.selectbox(
    "Loan Grade",
    ["A", "B", "C", "D", "E", "F", "G"]
)

    loan_amnt = st.number_input(
    "Loan Amount",
    min_value=0,
    value=100000
)

    loan_int_rate = st.number_input(
    "Loan Interest Rate (%)",
    min_value=0.0,
    max_value=100.0,
    value=10.5
)

if selected_page == "💳 Credit Prediction":

    st.header("Credit History Information")



    person_income = st.number_input(...)


    if person_income > 0:
            loan_percent_income = loan_amnt / person_income
    else:
            loan_percent_income = 0.0

    st.metric(
            "Loan-to-Income Ratio",
            f"{loan_percent_income * 100:.2f}%"
        )

    cb_person_default_on_file = st.selectbox(
        "Previous Default Record",
        ["N", "Y"]
    )

    cb_person_cred_hist_length = st.number_input(
        "Credit History Length (Years)",
        min_value=0,
        value=4
    )

# Load Trained Model
model = joblib.load("models/best_model.pkl")

# Load Trained Model
model = joblib.load("models/best_model.pkl")

# Load Model Performance Metrics

performance_metrics = joblib.load(
    "models/performance_metrics.pkl"
)

if selected_page == "🏠 Overview":

# STEP 79.5 - Dashboard KPI Cards

        st.markdown("### 📊 Financial Overview")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Total Predictions",
                len(st.session_state.prediction_history)
    )

        with col2:
            st.metric(
                "Model Accuracy",
                f"{performance_metrics['Accuracy']}%"
    )

        with col3:
            st.metric(
        "AI Models",
        "03"
    )

        with col4:
            if selected_page == "💳 Credit Prediction" and st.session_state.probability is not None:
                risk_value = f"{st.session_state.probability * 100:.2f}%"
            else:
                risk_value = "Pending"

        st.metric(
        "Latest Default Risk",
        risk_value
    )

        st.divider()

if selected_page == "💳 Credit Prediction":

# Prediction Button
    if st.button("Predict Credit Risk"):

        customer = pd.DataFrame([{
            'person_age': person_age,
            'person_income': person_income,
            'person_home_ownership': person_home_ownership,
            'person_emp_length': person_emp_length,
            'loan_intent': loan_intent,
            'loan_grade': loan_grade,
            'loan_amnt': loan_amnt,
            'loan_int_rate': loan_int_rate,
            'loan_percent_income': loan_percent_income,
            'cb_person_default_on_file': cb_person_default_on_file,
            'cb_person_cred_hist_length': cb_person_cred_hist_length
    }])

        prediction = model.predict(customer)[0]

        probability = model.predict_proba(customer)[0][1]

    # Store Results
        st.session_state.prediction = int(prediction)
        st.session_state.probability = float(probability)

    # Save Prediction History
        st.session_state.prediction_history.append({
            "Age": person_age,
            "Income": person_income,
            "Loan Amount": loan_amnt,
            "Default Probability": round(probability * 100, 2),
            "Risk": "Higher Risk" if prediction == 1 else "Lower Risk"
    })


# Display Prediction
if st.session_state.probability is not None:

    prediction = st.session_state.prediction
    probability = st.session_state.probability

    # AI Risk Score Gauge
    risk_score = round(probability * 100, 2)

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=risk_score,
        title={"text": "AI DEFAULT RISK SCORE"},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "#67E8F9"},
            "steps": [
                {"range": [0, 30], "color": "#064E3B"},
                {"range": [30, 60], "color": "#78350F"},
                {"range": [60, 100], "color": "#7F1D1D"}
            ]
        }
    ))

    fig.update_layout(
        paper_bgcolor="#101426",
        font_color="white",
        height=350
    )

    st.plotly_chart(fig, use_container_width=True)


if selected_page == "💳 Credit Prediction" and st.session_state.probability is not None:

    st.divider()

    st.subheader("Risk Summary")

    st.caption(
        "This bar represents the model's estimated probability of loan default."
    )

if selected_page == "🧠 Model Insights":

    st.divider()

    st.header("🧠 AI Model Performance Dashboard")
    st.caption("Performance evaluation of the trained machine learning model.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("🎯 Accuracy", f"{performance_metrics['Accuracy']}%")

    with col2:
        st.metric("⚡ Precision", f"{performance_metrics['Precision']}%")

    with col3:
        st.metric("🔍 Recall", f"{performance_metrics['Recall']}%")

    col4, col5 = st.columns(2)

    with col4:
        st.metric("📊 F1 Score", f"{performance_metrics['F1 Score']}%")

    with col5:
        st.metric("📈 ROC-AUC", f"{performance_metrics['ROC-AUC']}%")

    # MODEL COMPARISON

    st.divider()
    st.header("🏆 Machine Learning Model Comparison")

    model_comparison = joblib.load("models/model_comparison.pkl")

    st.dataframe(model_comparison, use_container_width=True)

    fig_comparison = px.bar(
        model_comparison,
        x="Model",
        y="Accuracy",
        color="Model",
        text="Accuracy",
        title="ML Algorithm Accuracy Comparison"
    )

    fig_comparison.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(20,12,32,0.7)",
        font=dict(family="Inter", color="#EDE4FA", size=13),
        title_font=dict(size=21, color="#D8B4FE"),
        yaxis_title="Model Accuracy (%)",
        xaxis_title="Machine Learning Algorithm",
        showlegend=False,
        margin=dict(l=30, r=30, t=65, b=40)
    )

    st.plotly_chart(fig_comparison, use_container_width=True)

    # CONFUSION MATRIX

    st.divider()
    st.header("🎯 Confusion Matrix Analysis")

    cm = joblib.load("models/confusion_matrix.pkl")

    fig_cm = px.imshow(
        cm,
        text_auto=True,
        x=["Predicted No Default", "Predicted Default"],
        y=["Actual No Default", "Actual Default"],
        color_continuous_scale="Blues",
        title="Best Model - Confusion Matrix"
    )

    fig_cm.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(20,12,32,0.7)",
        font=dict(family="Inter", color="#EDE4FA", size=13),
        title_font=dict(size=22, color="#D8B4FE"),
        xaxis_title="Predicted Values",
        yaxis_title="Actual Values",
        margin=dict(l=40, r=40, t=65, b=40)
    )

    st.plotly_chart(fig_cm, use_container_width=True)

    # FEATURE IMPORTANCE

    st.divider()
    st.header("🧠 AI Feature Importance Analysis")

    classifier = model.named_steps["classifier"]
    preprocessor = model.named_steps["preprocessor"]
    feature_names = preprocessor.get_feature_names_out()

    if hasattr(classifier, "feature_importances_"):

        importance_values = classifier.feature_importances_

        importance_df = pd.DataFrame({
            "Feature": feature_names,
            "Importance": importance_values
        })

        importance_df = importance_df.sort_values(
            by="Importance",
            ascending=True
        ).tail(10)

        fig_importance = px.bar(
            importance_df,
            x="Importance",
            y="Feature",
            orientation="h",
            title="Top 10 Important Customer Features",
            color="Importance",
            color_continuous_scale="Teal"
        )

        fig_importance.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(20,12,32,0.7)",
            font=dict(family="Inter", color="#EDE4FA", size=13),
            title_font=dict(size=21, color="#D8B4FE"),
            xaxis_title="Feature Importance",
            yaxis_title="Customer Features",
            margin=dict(l=30, r=30, t=65, b=40)
        )

        st.plotly_chart(fig_importance, use_container_width=True)

    else:
        st.info("Feature importance is unavailable for this model.")

    # ABOUT MODEL

    st.divider()
    st.header("About This Model")

    st.write("Machine Learning Algorithm: Logistic Regression / Decision Tree / Random Forest")
    st.write("Dataset: Credit Risk Dataset")
    st.write("Prediction Type: Loan Default Risk Classification")
    st.write("Output Classes:")
    st.write("0 - No Default")
    st.write("1 - Default")

    st.warning(
        "This project is developed for educational purposes. "
        "It should not be used as the sole basis for real loan approval decisions."
    )

 # Generate Prediction Report

if selected_page == "💳 Credit Prediction" and st.session_state.probability is not None:

    probability = st.session_state.probability
    prediction = st.session_state.prediction

    report = pd.DataFrame([{
        "Age": person_age,
        "Annual Income": person_income,
        "Loan Amount": loan_amnt,
        "Loan Purpose": loan_intent,
        "Default Probability": round(probability * 100, 2),
        "Predicted Risk": "Higher Risk" if prediction == 1 else "Lower Risk"
    }])

    st.download_button(
        label="Download Prediction Report",
        data=report.to_csv(index=False),
        file_name="credit_risk_report.csv",
        mime="text/csv"
    )

if selected_page == "📁 Prediction History":

    st.divider()
    st.header("📁 Prediction History")

history = st.session_state.prediction_history

history_df = pd.DataFrame(history)

if selected_page == "📁 Prediction History":

    if history:
        st.subheader("📋 Customer Prediction Records")

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

        st.success(f"Total Predictions: {len(history_df)}")

    else:
        st.info("No prediction history available yet. Make your first prediction!")

if selected_page == "📊 Analytics":

# FINANCIAL ANALYTICS DASHBOARD

    st.divider()

    st.markdown("## ✦ Credit Intelligence Analytics")

    st.caption(
        "Real-time overview of customer credit risk and prediction activity."
    )

    st.header("📊 Financial Analytics Dashboard")

    if history:

        history_df = pd.DataFrame(history)

        total_customers = len(history_df)

        lower_risk = (history_df["Risk"] == "Lower Risk").sum()

        higher_risk = (history_df["Risk"] == "Higher Risk").sum()

        average_probability = history_df["Default Probability"].mean()

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "👥 Total Customers",
                total_customers
            )

            st.metric(
                "🟢 Lower Risk Customers",
                int(lower_risk)
            )

        with col2:
            st.metric(
                "🔴 Higher Risk Customers",
                int(higher_risk)
            )

            st.metric(
                "📈 Average Default Probability",
                f"{average_probability:.2f}%"
            )

    else:

        st.info("Run customer predictions to view analytics.")

# Risk Distribution Donut Chart

if history:

    risk_counts = history_df["Risk"].value_counts()

    fig = px.pie(
        values=risk_counts.values,
        names=risk_counts.index,
        hole=0.65,
        title="Customer Risk Distribution",
        color=risk_counts.index,
        color_discrete_map={
            "Lower Risk": "#10B981",
            "Higher Risk": "#EF4444"
        }
    )

    fig.update_layout(
        paper_bgcolor="#101426",
        font_color="white",
        title_font_size=22
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # LOAN RISK ANALYSIS

st.divider()

st.subheader("📈 Loan Amount vs Default Probability")

if st.session_state.prediction_history:

    history_df = pd.DataFrame(
        st.session_state.prediction_history
    )

    fig_scatter = px.scatter(
        history_df,
        x="Loan Amount",
        y="Default Probability",
        color="Risk",
        size="Default Probability",
        hover_data=["Age", "Income"],
        color_discrete_map={
            "Lower Risk": "#10B981",
            "Higher Risk": "#EF4444"
        },
        title="Customer Loan Risk Analysis"
    )

    fig_scatter.update_layout(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(20,12,32,0.7)",
    font=dict(
        family="Inter",
        color="#EDE4FA",
        size=13
    ),
    title=dict(
        text="Customer Loan Risk Analysis",
        font=dict(size=21, color="#D8B4FE")
    ),
    xaxis_title="Loan Amount",
    yaxis_title="Default Probability (%)",
    margin=dict(l=35, r=35, t=65, b=40)
)
    st.plotly_chart(
        fig_scatter,
        use_container_width=True
    )

else:
    st.info("Make predictions to view loan risk analysis.")

st.metric("Total Predictions", len(history))

if history:

    history_df = pd.DataFrame(history)

    st.dataframe(history_df, use_container_width=True)

    st.subheader("Risk Distribution Chart")

    history_df = pd.DataFrame(history)

    risk_counts = history_df["Risk"].value_counts()

    st.bar_chart(risk_counts)

else:
    st.info("No prediction history available yet.")

# STEP 70 - Individual Credit Risk Report

st.subheader("📄 Individual Credit Risk Report")

if st.session_state.prediction is not None:

    risk_status = (
        "High Credit Risk"
        if st.session_state.prediction == 1
        else "Low Credit Risk"
    )

    report = f"""
CREDITIQ - INDIVIDUAL CREDIT RISK REPORT

Prediction: {risk_status}

Default Probability:
{st.session_state.probability * 100:.2f}%

Generated by: CREDITIQ AI System

Generated On: {datetime.now().strftime("%d-%m-%Y %I:%M %p")}

Disclaimer: Educational purposes only.
"""

    st.download_button(
        label="📥 Download Individual Report",
        data=report,
        file_name="CREDITIQ_Individual_Report.txt",
        mime="text/plain"
    )

    st.subheader("Export Prediction History")

    st.download_button(
        label="Download Prediction History",
        data=history_df.to_csv(index=False),
        file_name="credit_prediction_history.csv",
        mime="text/csv"
    )

    if st.button("Clear Prediction History"):

        st.session_state.prediction_history = []
        st.session_state.probability = None
        st.session_state.prediction = None

        st.rerun()

else:

    st.info("No prediction history available yet.")
    


st.markdown("""
<style>

/* GLOBAL */
.stApp {
    background:
        radial-gradient(ellipse at 15% 0%, rgba(107, 33, 168, 0.20), transparent 40%),
        radial-gradient(ellipse at 90% 20%, rgba(88, 28, 135, 0.13), transparent 35%),
        #09070F;
    color: #F4EFFB;
    font-family: 'Inter', sans-serif;
}

/* MAIN LAYOUT */
.block-container {
    max-width: 1400px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* HEADINGS */
h1 {
    color: #FFFFFF !important;
    font-size: 2.7rem !important;
    font-weight: 800 !important;
    letter-spacing: -1.5px;
}

h2, h3 {
    color: #F1E8FF !important;
    font-weight: 650 !important;
    letter-spacing: -0.4px;
}

/* METRIC CARDS */
div[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        rgba(45, 30, 62, 0.72),
        rgba(19, 14, 29, 0.88)
    );
    border: 1px solid rgba(196, 163, 230, 0.16);
    border-radius: 20px;
    padding: 23px;
    box-shadow: 0 12px 35px rgba(0,0,0,0.25);
    backdrop-filter: blur(18px);
    transition: all 0.3s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    border-color: rgba(190, 130, 255, 0.5);
    box-shadow: 0 15px 40px rgba(126, 65, 180, 0.16);
}

/* INPUTS */
.stNumberInput input,
.stTextInput input {
    background: rgba(28, 20, 40, 0.95) !important;
    color: #FFFFFF !important;
    border: 1px solid #49345D !important;
    border-radius: 12px !important;
}

/* SELECTBOX */
.stSelectbox div[data-baseweb="select"] {
    background: rgba(28, 20, 40, 0.95);
    border-radius: 12px;
}

/* BUTTONS */
.stButton button,
.stDownloadButton button {
    background: linear-gradient(110deg, #7942B8, #A45CE5);
    color: white !important;
    border: 1px solid rgba(210, 170, 255, 0.25);
    border-radius: 13px;
    padding: 12px 25px;
    font-weight: 650;
    transition: all 0.3s ease;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: linear-gradient(110deg, #9254D5, #B875F0);
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(153, 91, 220, 0.25);
}

/* CHARTS */
div[data-testid="stPlotlyChart"] {
    background: rgba(24, 17, 35, 0.72);
    border: 1px solid rgba(196, 163, 230, 0.13);
    border-radius: 20px;
    padding: 12px;
}

/* DATA TABLE */
div[data-testid="stDataFrame"] {
    border: 1px solid rgba(196, 163, 230, 0.18);
    border-radius: 15px;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #160E21, #0B0811);
    border-right: 1px solid rgba(196, 163, 230, 0.13);
}

/* PREMIUM SIDEBAR NAVIGATION */

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #171020,
        #0B0812
    );
    border-right: 1px solid rgba(190, 140, 255, 0.15);
}

/* Sidebar Radio Options */
section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 10px;
}

/* Navigation Labels */
section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: rgba(255,255,255,0.025);
    border: 1px solid transparent;
    border-radius: 12px;
    padding: 12px;
    transition: 0.25s ease;
}

/* Hover Effect */
section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: rgba(160, 100, 220, 0.13);
    border-color: rgba(190, 140, 255, 0.3);
}

/* Selected Navigation */
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(
        100deg,
        rgba(125, 65, 190, 0.35),
        rgba(80, 40, 120, 0.2)
    );
    border: 1px solid rgba(190, 140, 255, 0.4);
}

/* ALERTS */
div[data-testid="stAlert"] {
    border-radius: 15px;
    border: 1px solid rgba(196, 163, 230, 0.18);
}

/* DIVIDERS */
hr {
    border-color: rgba(196, 163, 230, 0.15);
}

/* SCROLLBAR */
::-webkit-scrollbar {
    width: 6px;
}

::-webkit-scrollbar-thumb {
    background: #765092;
    border-radius: 10px;
}

/* PREMIUM KPI CARDS */

div[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        rgba(40, 25, 55, 0.95),
        rgba(20, 13, 30, 0.95)
    );

    border: 1px solid rgba(190, 140, 255, 0.20);
    border-radius: 18px;
    padding: 22px 18px;

    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.25);

    transition: all 0.3s ease;
}

/* CARD HOVER EFFECT */

div[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    border-color: rgba(190, 140, 255, 0.65);
    box-shadow: 0 12px 30px rgba(130, 70, 190, 0.18);
}

/* KPI LABEL */

div[data-testid="stMetricLabel"] {
    color: #B9A7CC;
    font-size: 14px;
}

/* KPI VALUE */

div[data-testid="stMetricValue"] {
    color: #F3E9FF;
    font-size: 30px;
    font-weight: 700;
}

/* PREMIUM ANALYTICS CHART CARDS */

div[data-testid="stPlotlyChart"] {
    background: linear-gradient(
        145deg,
        rgba(35, 23, 48, 0.95),
        rgba(17, 12, 25, 0.95)
    );

    border: 1px solid rgba(190, 140, 255, 0.18);
    border-radius: 18px;
    padding: 15px;

    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.20);

    transition: 0.3s ease;
}

/* CHART HOVER */

div[data-testid="stPlotlyChart"]:hover {
    border-color: rgba(190, 140, 255, 0.45);
    box-shadow: 0 10px 30px rgba(130, 70, 190, 0.15);
}

/* PREMIUM DASHBOARD TYPOGRAPHY */

/* Main Heading */
h1 {
    color: #F3E8FF !important;
    font-size: 36px !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

/* Section Headings */
h2 {
    color: #E9D5FF !important;
    font-size: 26px !important;
    font-weight: 700 !important;
}

/* Sub Headings */
h3 {
    color: #D8B4FE !important;
    font-size: 20px !important;
    font-weight: 650 !important;
}

/* Caption Text */
.stCaption {
    color: #A99AB8 !important;
    letter-spacing: 0.4px;
}

/* Divider */
hr {
    border-color: rgba(190, 140, 255, 0.18) !important;
}

/* PREMIUM BUTTON DESIGN */

.stButton > button {
    background: linear-gradient(
        135deg,
        #9333EA,
        #6D28D9
    );

    color: white !important;
    border: 1px solid rgba(216, 180, 254, 0.35);
    border-radius: 12px;

    padding: 12px 24px;
    font-weight: 700;

    transition: all 0.3s ease;
}

/* BUTTON HOVER */

.stButton > button:hover {
    background: linear-gradient(
        135deg,
        #A855F7,
        #7E22CE
    );

    border-color: #D8B4FE;
    box-shadow: 0 5px 20px rgba(147, 51, 234, 0.35);
    transform: translateY(-2px);
}

/* BUTTON TEXT */

.stButton > button p {
    color: white !important;
}

/* PREMIUM INPUT FIELDS */

div[data-baseweb="input"] input,
div[data-baseweb="select"] > div,
div[data-baseweb="textarea"] textarea {
    background-color: #1B1325 !important;
    color: #F3E8FF !important;
    border: 1px solid rgba(190, 140, 255, 0.25) !important;
    border-radius: 10px !important;
}

/* INPUT FOCUS EFFECT */

div[data-baseweb="input"]:focus-within,
div[data-baseweb="select"]:focus-within {
    border-color: #A855F7 !important;
    box-shadow: 0 0 10px rgba(168, 85, 247, 0.20);
}

/* INPUT LABELS */

.stNumberInput label,
.stSelectbox label,
.stTextInput label {
    color: #D8B4FE !important;
    font-weight: 600 !important;
}

/* PREMIUM SECTION SPACING */

div[data-testid="stVerticalBlock"] > div:has(> div[data-testid="stPlotlyChart"]) {
    border-radius: 16px;
}

/* CONTAINER BORDER */

div[data-testid="stContainer"] {
    border-color: rgba(190, 140, 255, 0.18) !important;
    border-radius: 16px !important;
}

/* GENERAL CONTENT SPACING */

.block-container {
    padding-top: 2rem !important;
    padding-bottom: 3rem !important;
    max-width: 1500px !important;
}

/* PREMIUM STATUS MESSAGES */

div[data-testid="stAlert"] {
    background: rgba(35, 22, 48, 0.85);
    border: 1px solid rgba(190, 140, 255, 0.25);
    border-radius: 14px;
    padding: 15px;
    color: #F3E8FF;
}

/* SUCCESS MESSAGE */

div[data-testid="stAlert"][kind="success"] {
    border-left: 4px solid #A855F7;
}

/* WARNING MESSAGE */

div[data-testid="stAlert"][kind="warning"] {
    border-left: 4px solid #FBBF24;
}

/* ERROR MESSAGE */

div[data-testid="stAlert"][kind="error"] {
    border-left: 4px solid #F87171;
}

/* PREMIUM DASHBOARD BACKGROUND */

.stApp {
    background:
        radial-gradient(
            circle at 15% 10%,
            rgba(100, 45, 145, 0.16),
            transparent 35%
        ),
        radial-gradient(
            circle at 85% 80%,
            rgba(75, 35, 120, 0.12),
            transparent 35%
        ),
        #0B0811;
}

/* MAIN CONTENT AREA */

section[data-testid="stMain"] {
    background: transparent;
}

/* REMOVE DEFAULT HEADER BACKGROUND */

header[data-testid="stHeader"] {
    background: transparent;
}

/* SIDEBAR NAVIGATION TEXT */

section[data-testid="stSidebar"] p {
    color: #C4B5D5;
    font-weight: 500;
}

/* RADIO BUTTON TEXT */

section[data-testid="stSidebar"] div[role="radiogroup"] label p {
    color: #E9D5FF !important;
    font-size: 14px;
}

/* HIDE RADIO CIRCLES */

section[data-testid="stSidebar"] div[role="radiogroup"] input {
    accent-color: #A855F7;
}

/* SIDEBAR DIVIDERS */

section[data-testid="stSidebar"] hr {
    border-color: rgba(190, 140, 255, 0.18);
}



</style>
""", unsafe_allow_html=True)

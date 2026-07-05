import streamlit as st
import pandas as pd
import joblib

# ----------------------------
# Load saved files
# ----------------------------
model = joblib.load("SVM.pkl")
scaler = joblib.load("scaler.pkl")
columns = joblib.load("columns.pkl")

# Numerical columns used during scaling
numerical_cols = [
    "Age",
    "RestingBP",
    "Cholesterol",
    "MaxHR",
    "Oldpeak"
]

# ----------------------------
# Streamlit Page
# ----------------------------
st.set_page_config(page_title="Heart Disease Predictor", page_icon="❤️")

st.title("❤️ Heart Disease Prediction")
st.write("Enter the patient's details below and click **Predict**.")

# ----------------------------
# User Inputs
# ----------------------------
age = st.slider("Age", 18, 100, 40)

sex = st.selectbox(
    "Sex",
    ["Male", "Female"]
)

chest_pain = st.selectbox(
    "Chest Pain Type",
    ["ASY", "ATA", "NAP", "TA"]
)

resting_bp = st.number_input(
    "Resting Blood Pressure",
    min_value=80,
    max_value=250,
    value=120
)

cholesterol = st.number_input(
    "Cholesterol",
    min_value=0,
    max_value=700,
    value=200
)

fasting_bs = st.selectbox(
    "Fasting Blood Sugar > 120 mg/dL",
    [0, 1]
)

resting_ecg = st.selectbox(
    "Resting ECG",
    ["LVH", "Normal", "ST"]
)

max_hr = st.slider(
    "Maximum Heart Rate",
    60,
    220,
    150
)

exercise_angina = st.selectbox(
    "Exercise Induced Angina",
    ["No", "Yes"]
)

oldpeak = st.slider(
    "Oldpeak",
    0.0,
    6.5,
    1.0,
    step=0.1
)

st_slope = st.selectbox(
    "ST Slope",
    ["Down", "Flat", "Up"]
)

# ----------------------------
# Prediction
# ----------------------------
if st.button("Predict"):

    # Create dictionary with every feature initialized to 0
    data = {col: 0 for col in columns}

    # Numerical values
    data["Age"] = age
    data["RestingBP"] = resting_bp
    data["Cholesterol"] = cholesterol
    data["FastingBS"] = fasting_bs
    data["MaxHR"] = max_hr
    data["Oldpeak"] = oldpeak

    # Categorical Encoding
    # Base Categories:
    # Female
    # ASY
    # LVH
    # No
    # Down

    if sex == "Male":
        data["Sex_M"] = 1

    if chest_pain == "ATA":
        data["ChestPainType_ATA"] = 1
    elif chest_pain == "NAP":
        data["ChestPainType_NAP"] = 1
    elif chest_pain == "TA":
        data["ChestPainType_TA"] = 1

    if resting_ecg == "Normal":
        data["RestingECG_Normal"] = 1
    elif resting_ecg == "ST":
        data["RestingECG_ST"] = 1

    if exercise_angina == "Yes":
        data["ExerciseAngina_Y"] = 1

    if st_slope == "Flat":
        data["ST_Slope_Flat"] = 1
    elif st_slope == "Up":
        data["ST_Slope_Up"] = 1

    # Create DataFrame
    input_df = pd.DataFrame([data])

    # Scale ONLY numerical columns
    input_df[numerical_cols] = scaler.transform(
        input_df[numerical_cols]
    )

    # Prediction
    prediction = model.predict(input_df)[0]

    # Probability (if available)
    try:
        probability = model.predict_proba(input_df)[0][1]
    except:
        probability = None

    st.divider()

    if prediction == 1:
        st.error("⚠️ High Risk of Heart Disease")
    else:
        st.success("✅ Low Risk of Heart Disease")

    if probability is not None:
        st.write(f"Prediction Confidence: **{probability*100:.2f}%**")

    with st.expander("Show Processed Input"):
        st.dataframe(input_df)
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(
    page_title="Titanic Survival Predictor",
    page_icon="🚢"
)

# Load the trained model
@st.cache_resource
def load_model():
    model_path = Path(__file__).parent / "model.joblib"
    return joblib.load(model_path)

model = load_model()
# Application heading
st.title("🚢 Titanic Survival Predictor")

st.write(
    "Enter passenger details to predict "
    "the possibility of survival."
)

st.divider()

# Passenger inputs
st.subheader("Passenger Information")

pclass = st.selectbox(
    "Passenger Class",
    [1, 2, 3]
)

gender = st.radio(
    "Gender",
    ["Female", "Male"]
)

age = st.slider(
    "Age",
    1, 80, 30
)

fare = st.slider(
    "Ticket Fare",
    0, 500, 30
)

# Prediction
if st.button("Predict Survival"):

    sex = 1 if gender == "Female" else 0

    input_data = pd.DataFrame(
        [[pclass, sex, age, fare]],
        columns=["pclass", "sex", "age", "fare"]
    )

    prediction = model.predict(input_data)[0]

    probabilities = model.predict_proba(input_data)[0]
    survival_index = list(model.classes_).index(1)

    probability = probabilities[survival_index]

    st.subheader("Prediction Result")

    st.metric(
        "Survival Probability",
        f"{probability * 100:.2f}%"
    )

    if prediction == 1:
        st.success("Prediction: Likely to Survive")
    else:
        st.warning("Prediction: Unlikely to Survive")

    st.progress(float(probability))

    st.write("Passenger details:")
    st.dataframe(input_data)

st.divider()

st.caption(
    "Educational project using historical Titanic data. "
    "Predictions are estimates, not guaranteed outcomes."
)

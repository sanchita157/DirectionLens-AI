
import streamlit as st
import joblib
import pandas as pd

# Load ML Model
model = joblib.load("directionlens_model.pkl")

# Page Configuration
st.set_page_config(
    page_title="DirectionLens AI",
    page_icon="🎯",
    layout="centered"
)

# Application Title
st.title("🎯 DirectionLens AI")

st.subheader("Behavioural & Career Direction Clarity Explorer")

st.write(
    "Explore how different personal and social factors "
    "relate to direction clarity."
)

st.info(
    "This is an educational research tool. "
    "It does not provide psychological diagnosis or career advice."
)

st.write("### Enter Your Scores")

# User Inputs
self_awareness = st.slider("Self Awareness", 1.0, 5.0, 3.0, 0.25)
patience = st.slider("Patience", 1.0, 5.0, 3.0, 0.25)
parental = st.slider("Parental Expectations", 1.0, 5.0, 3.0, 0.25)
cultural = st.slider("Cultural & Family Background", 1.0, 5.0, 3.0, 0.25)
distraction = st.slider("Distraction", 1.0, 5.0, 3.0, 0.25)

# Prediction Button
if st.button("Explore Direction Clarity"):

    input_data = pd.DataFrame([{
        "Self_Awareness_Score": self_awareness,
        "Patience_Score": patience,
        "Parental_Expectations_Score": parental,
        "Cultural_Family_Score": cultural,
        "Distraction_Score": distraction
    }])

    prediction = model.predict(input_data)[0]

    prediction = max(1.0, min(5.0, prediction))

    st.success(f"Estimated Direction Clarity Score: {prediction:.2f} / 5")

    st.caption(
        "This is a model-generated estimate based on survey patterns, "
        "not an assessment of an individual's abilities or future."
    )

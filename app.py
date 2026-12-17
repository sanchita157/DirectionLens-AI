



import streamlit as st
import joblib
import pandas as pd
import os

# Page Configuration
st.set_page_config(
    page_title="DirectionLens AI",
    page_icon="🎯",
    layout="centered"
)

# Load ML Model with Caching
@st.cache_resource
def load_model():

    if not os.path.exists("directionlens_model.pkl"):
        raise FileNotFoundError("Model file not found.")

    return joblib.load("directionlens_model.pkl")


# Application Title
st.title("🎯 DirectionLens AI")

st.subheader(
    "Behavioural & Career Direction Clarity Explorer"
)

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
self_awareness = st.slider(
    "Self Awareness", 1.0, 5.0, 3.0, 0.25
)

patience = st.slider(
    "Patience", 1.0, 5.0, 3.0, 0.25
)

parental = st.slider(
    "Parental Expectations", 1.0, 5.0, 3.0, 0.25
)

cultural = st.slider(
    "Cultural & Family Background", 1.0, 5.0, 3.0, 0.25
)

distraction = st.slider(
    "Distraction", 1.0, 5.0, 3.0, 0.25
)

# Prediction Button
if st.button("Explore Direction Clarity"):

    try:

        # Input Validation
        input_values = [
            self_awareness,
            patience,
            parental,
            cultural,
            distraction
        ]

        if not all(
            1.0 <= value <= 5.0
            for value in input_values
        ):

            st.error(
                "Please enter scores between 1 and 5."
            )

        else:

            # Prepare Input Data
            input_data = pd.DataFrame([{
                "Self_Awareness_Score": self_awareness,
                "Patience_Score": patience,
                "Parental_Expectations_Score": parental,
                "Cultural_Family_Score": cultural,
                "Distraction_Score": distraction
            }])

            # Load Model
            model = load_model()

            # Make Prediction
            prediction = model.predict(input_data)[0]

            # Keep score within expected scale
            prediction = max(
                1.0,
                min(5.0, prediction)
            )

            # Display Result
            st.success(
                f"Estimated Direction Clarity Score: "
                f"{prediction:.2f} / 5"
            )

            st.caption(
                "This is a model-generated estimate based "
                "on survey patterns. It is not an assessment "
                "of an individual's abilities or future."
            )

    except FileNotFoundError:

        st.error(
            "Model file is missing. "
            "Please check your GitHub repository."
        )

    except Exception as e:

        st.exception(e)

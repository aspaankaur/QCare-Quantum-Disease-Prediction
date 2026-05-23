# app.py — Streamlit UI: input form, dashboard, and prediction pipeline wiring

import warnings

import streamlit as st
import plotly.graph_objects as go
import matplotlib.pyplot as plt

from preprocess import preprocess
from model import load_model, predict_proba
from quantum_model import quantum_predict

# Feature names in the fixed order matching the feature vector produced by preprocess.py
FEATURE_NAMES = [
    "age",
    "chest_pain",
    "difficulty_breathing",
    "fever_cough",
    "sleep_hours",
    "stress_level",
    "physical_activity",
    "bmi",
    "smoking",
    "alcohol",
]


def get_risk_category(risk_score: float) -> tuple[str, str]:
    """
    Map a risk score in [0.0, 1.0] to a (category_label, color_hex) tuple.

    Thresholds:
        [0.00, 0.33)  → "Low Risk",    "#2ecc71"  (green)
        [0.33, 0.66]  → "Medium Risk", "#f39c12"  (yellow)
        (0.66, 1.00]  → "High Risk",   "#e74c3c"  (red)

    Args:
        risk_score: float in [0.0, 1.0]

    Returns:
        Tuple of (category_label, color_hex).
    """
    if risk_score < 0.33:
        return ("Low Risk", "#2ecc71")
    elif risk_score <= 0.66:
        return ("Medium Risk", "#f39c12")
    else:
        return ("High Risk", "#e74c3c")


def get_top_features(model, feature_names: list[str]) -> dict[str, float]:
    """
    Extract the top 3 most important features from a trained Random Forest model.

    Args:
        model: A fitted RandomForestClassifier with a `feature_importances_` attribute.
        feature_names: List of feature name strings, in the same order as the model
                       was trained on (length 10).

    Returns:
        A dict mapping feature name → importance value for the top 3 features,
        ordered by importance descending.
    """
    importances = model.feature_importances_
    paired = sorted(zip(feature_names, importances), key=lambda x: x[1], reverse=True)
    top3 = paired[:3]
    return {name: importance for name, importance in top3}


def generate_explanation(top_features: dict[str, float]) -> str:
    """
    Generate a natural-language sentence naming the top contributing risk factors.

    Args:
        top_features: Dict mapping feature name → importance value (top features).
                      May contain 1, 2, or 3+ entries.

    Returns:
        A sentence like:
            "The primary risk factors are: age, chest_pain, and bmi."
        Handles fewer than 3 features gracefully.
    """
    names = list(top_features.keys())

    if len(names) == 0:
        return "No significant risk factors were identified."
    elif len(names) == 1:
        return f"The primary risk factor is: {names[0]}."
    elif len(names) == 2:
        return f"The primary risk factors are: {names[0]} and {names[1]}."
    else:
        # 3 or more — use the first three
        return (
            f"The primary risk factors are: {names[0]}, {names[1]}, and {names[2]}."
        )


# --- Task 9.1: load_resources ---

def load_resources():
    """
    Load the trained model at startup.

    Returns:
        The loaded RandomForestClassifier.

    Side effects:
        Calls st.error() and st.stop() if the model file is not found.
    """
    try:
        model = load_model("models/trained_model.pkl")
        return model
    except FileNotFoundError:
        st.error("Model not found. Run: python model.py train")
        st.stop()


# --- Task 9.2: load_css ---

def load_css() -> None:
    """
    Inject custom CSS from assets/styles.css into the Streamlit app.

    If the file is not found, logs a warning and continues without custom styles.
    """
    try:
        with open("assets/styles.css", "r") as f:
            css = f.read()
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        warnings.warn("assets/styles.css not found — continuing without custom styles.")


# --- Task 9.3: render_input_form ---

def render_input_form() -> dict | None:
    """
    Render the patient input form and return a patient dict on valid submission.

    Returns:
        A dict with patient data if the form was submitted with a valid name,
        or None if the form has not been submitted yet.
    """
    with st.form("patient_form"):
        # Vitals section
        st.subheader("Vitals")
        name = st.text_input("Patient Name")
        age = st.number_input("Age", min_value=1, max_value=120, value=30, step=1)
        chest_pain = st.selectbox("Chest Pain", ["No", "Yes"])
        difficulty_breathing = st.selectbox("Difficulty Breathing", ["No", "Yes"])
        fever_cough = st.selectbox("Fever or Cough", ["No", "Yes"])

        # Lifestyle section
        st.subheader("Lifestyle")
        sleep_hours = st.slider("Sleep Duration (hours/night)", 1.0, 24.0, 7.0, 0.5)
        stress_level = st.slider("Stress Level (1-10)", 1, 10, 5)
        physical_activity = st.selectbox(
            "Physical Activity Level", ["low", "medium", "high"]
        )
        bmi = st.number_input(
            "BMI", min_value=10.0, max_value=60.0, value=22.0, step=0.1
        )
        smoking = st.selectbox("Smoking", ["No", "Yes"])
        alcohol = st.selectbox("Alcohol Consumption", ["No", "Yes"])

        submitted = st.form_submit_button("Predict Risk")

    if submitted:
        if not name.strip():
            st.warning("Please enter a patient name before submitting.")
            return None

        return {
            "name": name.strip(),
            "age": int(age),
            "chest_pain": chest_pain == "Yes",
            "difficulty_breathing": difficulty_breathing == "Yes",
            "fever_cough": fever_cough == "Yes",
            "sleep_hours": float(sleep_hours),
            "stress_level": int(stress_level),
            "physical_activity": physical_activity,
            "bmi": float(bmi),
            "smoking": smoking == "Yes",
            "alcohol": alcohol == "Yes",
        }

    return None


# --- Task 9.4: render_dashboard ---

def render_dashboard(
    patient_name: str,
    risk_score: float,
    risk_category: str,
    risk_color: str,
    top_features: dict[str, float],
    explanation: str,
) -> None:
    """
    Render the prediction results dashboard.

    Args:
        patient_name: Display name for the patient.
        risk_score: Float in [0.0, 1.0].
        risk_category: One of "Low Risk", "Medium Risk", "High Risk".
        risk_color: Hex color string matching the risk category.
        top_features: Dict of {feature_name: importance_value} for top 3 features.
        explanation: Natural-language summary of top contributing factors.
    """
    st.subheader(f"Results for {patient_name}")

    # Risk category badge
    st.markdown(
        f'<div style="background-color:{risk_color};padding:10px;border-radius:8px;'
        f'text-align:center;"><h2 style="color:white;margin:0;">{risk_category}</h2></div>',
        unsafe_allow_html=True,
    )

    # Risk score metric
    st.metric("Risk Score", f"{risk_score * 100:.1f}%")

    # Plotly gauge chart
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=risk_score * 100,
            domain={"x": [0, 1], "y": [0, 1]},
            title={"text": "Risk Score (%)"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": risk_color},
                "steps": [
                    {"range": [0, 33], "color": "#d5f5e3"},
                    {"range": [33, 66], "color": "#fef9e7"},
                    {"range": [66, 100], "color": "#fadbd8"},
                ],
            },
        )
    )
    st.plotly_chart(fig, use_container_width=True)

    # Top contributing features bar chart
    st.subheader("Top Contributing Factors")
    feat_fig = go.Figure(
        go.Bar(
            x=list(top_features.values()),
            y=list(top_features.keys()),
            orientation="h",
            marker_color=risk_color,
        )
    )
    feat_fig.update_layout(xaxis_title="Importance", yaxis_title="Feature")
    st.plotly_chart(feat_fig, use_container_width=True)

    # Natural-language explanation
    st.info(explanation)


# --- Task 9.5: Streamlit App Entry Point ---

st.set_page_config(
    page_title="QCare — Quantum Disease Risk Predictor",
    page_icon="🏥",
    layout="wide",
)

load_css()
model = load_resources()

st.title("🏥 QCare — Quantum Disease Risk Predictor")
st.markdown("Enter patient vitals and lifestyle data to predict disease risk.")

patient = render_input_form()

if patient is not None:
    try:
        with st.spinner("Running quantum-classical prediction..."):
            feature_vector = preprocess(patient)
            classical_prob = predict_proba(model, feature_vector)
            risk_score = quantum_predict(feature_vector, classical_prob)
            risk_category, risk_color = get_risk_category(risk_score)
            top_features = get_top_features(model, FEATURE_NAMES)
            explanation = generate_explanation(top_features)
        render_dashboard(
            patient_name=patient["name"] or "Patient",
            risk_score=risk_score,
            risk_category=risk_category,
            risk_color=risk_color,
            top_features=top_features,
            explanation=explanation,
        )
    except Exception as e:
        st.error(f"Prediction failed: {e}")
        if st.button("Try Again"):
            st.rerun()

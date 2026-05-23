"""Final integration tests for the quantum-disease-predictor."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from preprocess import preprocess
from model import load_model, predict_proba
from quantum_model import quantum_predict, build_circuit

# ── preprocess tests ──────────────────────────────────────────

VALID_PATIENT = {
    "age": 45, "chest_pain": True, "difficulty_breathing": False,
    "fever_cough": True, "sleep_hours": 6.0, "stress_level": 7,
    "physical_activity": "low", "bmi": 28.5, "smoking": True, "alcohol": False,
}

def test_preprocess_returns_length_10():
    assert len(preprocess(VALID_PATIENT)) == 10

def test_preprocess_all_in_unit_interval():
    fv = preprocess(VALID_PATIENT)
    assert all(0.0 <= v <= 1.0 for v in fv)

def test_preprocess_age_normalization():
    p = {**VALID_PATIENT, "age": 25}
    fv = preprocess(p)
    expected = (25 - 1) / (120 - 1)
    assert abs(fv[0] - expected) < 1e-9

def test_preprocess_physical_activity_encoding():
    for level, expected in [("low", 0.0), ("medium", 0.5), ("high", 1.0)]:
        p = {**VALID_PATIENT, "physical_activity": level}
        assert preprocess(p)[6] == expected

def test_preprocess_missing_field_raises():
    p = {k: v for k, v in VALID_PATIENT.items() if k != "age"}
    with pytest.raises(ValueError):
        preprocess(p)

def test_preprocess_age_out_of_range_raises():
    with pytest.raises(ValueError):
        preprocess({**VALID_PATIENT, "age": 0})

def test_preprocess_bmi_out_of_range_raises():
    with pytest.raises(ValueError):
        preprocess({**VALID_PATIENT, "bmi": 5.0})

# ── model tests ───────────────────────────────────────────────

def test_load_model_succeeds():
    model = load_model("models/trained_model.pkl")
    assert model is not None

def test_predict_proba_returns_valid_probability():
    model = load_model("models/trained_model.pkl")
    fv = preprocess(VALID_PATIENT)
    prob = predict_proba(model, fv)
    assert 0.0 <= prob <= 1.0

def test_load_model_missing_raises():
    with pytest.raises(FileNotFoundError):
        load_model("models/nonexistent.pkl")

# ── quantum model tests ───────────────────────────────────────

def test_build_circuit_returns_bounded_value():
    fv = preprocess(VALID_PATIENT)
    result = float(build_circuit(fv))
    assert -1.0 <= result <= 1.0

def test_quantum_predict_returns_valid_probability():
    fv = preprocess(VALID_PATIENT)
    model = load_model("models/trained_model.pkl")
    classical_prob = predict_proba(model, fv)
    risk_score = quantum_predict(fv, classical_prob)
    assert 0.0 <= risk_score <= 1.0

# ── app logic tests ───────────────────────────────────────────

def get_risk_category(risk_score):
    if risk_score < 0.33:
        return ("Low Risk", "#2ecc71")
    elif risk_score <= 0.66:
        return ("Medium Risk", "#f39c12")
    else:
        return ("High Risk", "#e74c3c")

def test_risk_category_low():
    assert get_risk_category(0.1)[0] == "Low Risk"

def test_risk_category_medium():
    assert get_risk_category(0.5)[0] == "Medium Risk"

def test_risk_category_high():
    assert get_risk_category(0.9)[0] == "High Risk"

def test_risk_category_boundary_low_medium():
    assert get_risk_category(0.33)[0] == "Medium Risk"

def test_risk_category_boundary_medium_high():
    assert get_risk_category(0.66)[0] == "Medium Risk"
    assert get_risk_category(0.67)[0] == "High Risk"

# ── end-to-end test ───────────────────────────────────────────

def test_full_pipeline():
    fv = preprocess(VALID_PATIENT)
    model = load_model("models/trained_model.pkl")
    classical_prob = predict_proba(model, fv)
    risk_score = quantum_predict(fv, classical_prob)
    category, color = get_risk_category(risk_score)
    assert 0.0 <= risk_score <= 1.0
    assert category in ("Low Risk", "Medium Risk", "High Risk")
    assert color.startswith("#")

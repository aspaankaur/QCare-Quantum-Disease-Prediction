# Implementation Plan: QCare Quantum Disease Predictor

## Overview

Implement the quantum-classical hybrid disease risk predictor as a Streamlit application.
Tasks follow the pipeline order: project setup → dataset → preprocessing → classical model →
quantum layer → Streamlit UI → styles and docs. Each task is independently implementable and
builds on the previous ones.

---

## Tasks

- [x] 1. Project setup and dependencies
  - Create the folder structure: `dataset/`, `models/`, `assets/`, `tests/`
  - Create `requirements.txt` with pinned versions:
    ```
    streamlit==1.35.0
    scikit-learn==1.5.0
    pennylane==0.36.0
    pandas==2.2.2
    numpy==1.26.4
    matplotlib==3.9.0
    plotly==5.22.0
    joblib==1.4.2
    hypothesis==6.103.1
    pytest==8.2.2
    ```
  - Create empty placeholder files: `app.py`, `preprocess.py`, `model.py`, `quantum_model.py`
  - _Requirements: 7.1, 7.2_

- [x] 2. Generate synthetic dataset
  - [x] 2.1 Implement dataset generation script
    - Write a script (or function in `model.py`) that generates 1200 rows of synthetic patient
      data using NumPy random generators
    - Columns: `age`, `chest_pain`, `difficulty_breathing`, `fever_cough`, `sleep_hours`,
      `stress_level`, `physical_activity`, `bmi`, `smoking`, `alcohol` (all pre-normalized
      to [0,1]), plus `risk_label` (0 or 1)
    - Derive `risk_label` from a weighted sum of risk factors:
      `score = 0.2*chest_pain + 0.15*difficulty_breathing + 0.15*fever_cough + 0.1*smoking + 0.1*(1-sleep_hours) + 0.1*stress_level + 0.1*bmi + 0.1*(1-physical_activity)`
      then `risk_label = 1 if score + noise > 0.45 else 0`
    - Save to `dataset/disease_data.csv`
    - _Requirements: 3.1, 3.2_

  - [ ]* 2.2 Write smoke tests for dataset
    - Verify CSV has >= 1000 rows
    - Verify all required columns are present
    - Verify `risk_label` contains only 0 and 1
    - _Requirements: 3.1, 3.2_

- [x] 3. Implement `preprocess.py`
  - [x] 3.1 Implement the `preprocess()` function
    - Encode binary fields (`chest_pain`, `difficulty_breathing`, `fever_cough`, `smoking`,
      `alcohol`) as 1/0
    - Encode `physical_activity` as ordinal: low=0.0, medium=0.5, high=1.0
    - Apply min-max normalization to `age` (range 1–120), `sleep_hours` (1–24),
      `stress_level` (1–10), `bmi` (10–60)
    - Return a `list[float]` of length 10 in the fixed order defined in the design
    - Raise `ValueError` with a descriptive message for any missing or out-of-range field
    - _Requirements: 2.1, 2.2, 2.3, 2.4, 2.5_

  - [ ]* 3.2 Write property test: normalized features are always in range
    - **Property 2: Normalized features are always in range**
    - **Validates: Requirements 2.3, 2.4**
    - Use `hypothesis` `@given` with a strategy that generates valid patient dicts
    - Assert every element of the returned vector is in [0.0, 1.0]
    - `# Feature: quantum-disease-predictor, Property 2: normalized features in [0,1]`

  - [ ]* 3.3 Write property test: feature vector has fixed length
    - **Property 3: Feature vector has fixed length**
    - **Validates: Requirements 2.4**
    - Use `hypothesis` `@given` with valid patient dicts
    - Assert `len(result) == 10` for all inputs
    - `# Feature: quantum-disease-predictor, Property 3: feature vector length == 10`

  - [ ]* 3.4 Write property test: invalid inputs are always rejected
    - **Property 1: Invalid inputs are always rejected**
    - **Validates: Requirements 2.5, 1.4**
    - Use `hypothesis` `@given` with strategies that produce dicts with one field out of range
      (e.g., `age` < 1 or > 120, `bmi` < 10 or > 60, `stress_level` < 1 or > 10)
    - Assert `pytest.raises(ValueError)` for all such inputs
    - `# Feature: quantum-disease-predictor, Property 1: invalid inputs raise ValueError`

  - [ ]* 3.5 Write unit tests for `preprocess.py`
    - Test specific encoding: `age=25` → expected normalized value ≈ 0.2017
    - Test all three physical activity levels map to 0.0, 0.5, 1.0
    - Test `chest_pain=True` → 1, `chest_pain=False` → 0
    - Test missing field raises `ValueError`
    - _Requirements: 2.1, 2.2, 2.3_

- [x] 4. Checkpoint — preprocess tests pass
  - Ensure all tests pass, ask the user if questions arise.

- [x] 5. Implement `model.py`
  - [x] 5.1 Implement `train_and_save()`
    - Load `dataset/disease_data.csv` with Pandas
    - Split into features (10 columns) and target (`risk_label`)
    - Train `RandomForestClassifier(n_estimators=100, random_state=42)` with 80/20 split
    - Print accuracy and AUC on the test split
    - Serialize model to `models/trained_model.pkl` using `joblib.dump()`
    - Raise `FileNotFoundError` with the missing path if CSV is not found
    - _Requirements: 3.3, 3.4, 4.1, 4.2_

  - [x] 5.2 Implement `load_model()` and `predict_proba()`
    - `load_model(model_path)`: load with `joblib.load()`, raise `FileNotFoundError` if missing
    - `predict_proba(model, feature_vector)`: call `model.predict_proba([feature_vector])[0][1]`
      and return the float
    - _Requirements: 4.3, 4.4, 4.5_

  - [ ]* 5.3 Write property test: classical model output is a valid probability
    - **Property 4: Classical model output is a valid probability**
    - **Validates: Requirements 4.4**
    - Train a small model on synthetic data in the test fixture
    - Use `hypothesis` `@given` with strategies generating length-10 float arrays in [0,1]
    - Assert `0.0 <= predict_proba(model, fv) <= 1.0` for all inputs
    - `# Feature: quantum-disease-predictor, Property 4: classical prob in [0,1]`

  - [ ]* 5.4 Write unit tests for `model.py`
    - Test `load_model` raises `FileNotFoundError` for a non-existent path
    - Test `train_and_save` raises `FileNotFoundError` for a missing CSV
    - Test `predict_proba` returns a float for a known feature vector
    - _Requirements: 3.4, 4.3, 4.5_

- [x] 6. Implement `quantum_model.py`
  - [x] 6.1 Implement `build_circuit()` as a PennyLane QNode
    - Create a `default.qubit` device with 4 wires
    - Decorate with `@qml.qnode(dev)`
    - Encode `feature_vector[0:4]` as `qml.RY(np.pi * f[i], wires=i)` for i in 0..3
    - Apply CNOT gates: `qml.CNOT(wires=[0,1])`, `[1,2]`, `[2,3]`
    - Return `qml.expval(qml.PauliZ(0))`
    - _Requirements: 5.1, 5.2, 5.3, 5.4_

  - [x] 6.2 Implement `quantum_predict()`
    - Call `build_circuit(feature_vector)` inside a try/except block
    - On success: `quantum_signal = (expectation + 1.0) / 2.0`
    - Combine: `risk_score = 0.6 * classical_prob + 0.4 * quantum_signal`
    - On exception: log a warning and return `classical_prob` as fallback
    - Clamp final result to [0.0, 1.0] with `max(0.0, min(1.0, risk_score))`
    - _Requirements: 5.5, 5.6_

  - [ ]* 6.3 Write property test: quantum expectation value is bounded
    - **Property 5: Quantum expectation value is bounded**
    - **Validates: Requirements 5.4**
    - Use `hypothesis` `@given` with strategies generating length-10 float arrays in [0,1]
    - Assert `-1.0 <= build_circuit(fv) <= 1.0` for all inputs
    - `# Feature: quantum-disease-predictor, Property 5: quantum expectation in [-1,1]`

  - [ ]* 6.4 Write property test: combined risk score is a valid probability
    - **Property 6: Combined risk score is a valid probability**
    - **Validates: Requirements 5.5**
    - Use `hypothesis` `@given` with strategies generating (classical_prob ∈ [0,1],
      feature_vector of length 10 in [0,1]) pairs
    - Assert `0.0 <= quantum_predict(fv, cp) <= 1.0` for all inputs
    - `# Feature: quantum-disease-predictor, Property 6: combined score in [0,1]`

  - [ ]* 6.5 Write unit test: fallback on circuit exception
    - Mock `build_circuit` to raise `Exception`
    - Assert `quantum_predict(fv, 0.7)` returns `0.7`
    - _Requirements: 5.6_

- [x] 7. Checkpoint — model and quantum tests pass
  - Ensure all tests pass, ask the user if questions arise.

- [x] 8. Implement `app.py` — core logic functions
  - [x] 8.1 Implement `get_risk_category()`
    - Return `("Low Risk", "#2ecc71")` for score < 0.33
    - Return `("Medium Risk", "#f39c12")` for 0.33 ≤ score ≤ 0.66
    - Return `("High Risk", "#e74c3c")` for score > 0.66
    - _Requirements: 6.1, 6.4_

  - [x] 8.2 Implement `get_top_features()`
    - Extract `model.feature_importances_` from the Random Forest
    - Zip with the 10 feature names defined in the design
    - Return the top 3 as a `dict[str, float]` sorted by importance descending
    - _Requirements: 6.3_

  - [x] 8.3 Implement `generate_explanation()`
    - Accept `top_features: dict[str, float]`
    - Return a sentence like:
      `"The primary risk factors are: {feature1}, {feature2}, and {feature3}."`
    - _Requirements: 6.5_

  - [ ]* 8.4 Write property test: risk category thresholds are exhaustive
    - **Property 7: Risk category thresholds are exhaustive and consistent**
    - **Validates: Requirements 6.1**
    - Use `hypothesis` `@given(st.floats(min_value=0.0, max_value=1.0))`
    - Assert result is one of the three valid labels
    - Assert score < 0.33 → "Low Risk", 0.33–0.66 → "Medium Risk", > 0.66 → "High Risk"
    - `# Feature: quantum-disease-predictor, Property 7: category thresholds exhaustive`

  - [ ]* 8.5 Write property test: top-3 feature selection is consistent
    - **Property 8: Top-3 feature selection is consistent**
    - **Validates: Requirements 6.3**
    - Use `hypothesis` `@given` with strategies generating importance dicts with ≥ 3 entries
    - Assert exactly 3 entries are returned
    - Assert every returned value ≥ every non-returned value
    - `# Feature: quantum-disease-predictor, Property 8: top-3 selection consistent`

  - [ ]* 8.6 Write property test: explanation references top features
    - **Property 9: Explanation always references top features**
    - **Validates: Requirements 6.5**
    - Use `hypothesis` `@given` with strategies generating non-empty feature name/value dicts
    - Assert returned string is non-empty
    - Assert at least one feature name from the input appears in the explanation string
    - `# Feature: quantum-disease-predictor, Property 9: explanation references features`

  - [ ]* 8.7 Write unit tests for app logic
    - Test `get_risk_category(0.1)` → "Low Risk"
    - Test `get_risk_category(0.5)` → "Medium Risk"
    - Test `get_risk_category(0.9)` → "High Risk"
    - Test `generate_explanation` returns non-empty string
    - _Requirements: 6.1, 6.4, 6.5_

- [x] 9. Implement `app.py` — Streamlit UI
  - [x] 9.1 Implement `load_resources()`
    - Call `model.load_model("models/trained_model.pkl")`
    - On `FileNotFoundError`: call `st.error("Model not found. Run: python model.py train")`
      then `st.stop()`
    - _Requirements: 4.3, 4.5, 7.1_

  - [x] 9.2 Implement CSS loader
    - Read `assets/styles.css` and inject with `st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)`
    - Wrap in try/except; on `FileNotFoundError` log a warning and continue
    - _Requirements: 7.2, 7.3_

  - [x] 9.3 Implement `render_input_form()`
    - Set page config: `st.set_page_config(page_title="QCare — Quantum Disease Risk Predictor")`
    - Display heading: `st.title("QCare — Quantum Disease Risk Predictor")`
    - Render vitals section: Name (text_input), Age (number_input 1–120), Chest Pain
      (selectbox yes/no), Difficulty Breathing (selectbox yes/no), Fever/Cough (selectbox yes/no)
    - Render lifestyle section: Sleep Duration (slider 1.0–24.0), Stress Level (slider 1–10),
      Physical Activity (selectbox low/medium/high), BMI (number_input 10.0–60.0),
      Smoking (selectbox yes/no), Alcohol (selectbox yes/no)
    - On submit: validate all fields, show `st.warning` for any validation error, return
      patient dict or None
    - _Requirements: 1.1, 1.2, 1.3, 1.4, 7.4_

  - [x] 9.4 Implement `render_dashboard()`
    - Display patient name as subheader
    - Display risk category badge using `st.markdown` with inline color styling
    - Display risk score as `f"{risk_score * 100:.1f}%"`
    - Display a Plotly gauge chart for the risk score
    - Display top-3 features as a horizontal bar chart using Matplotlib or Plotly
    - Display the natural-language explanation
    - _Requirements: 6.1, 6.2, 6.3, 6.4, 6.5, 6.6_

  - [x] 9.5 Wire the prediction pipeline in `app.py` main block
    - Call `load_resources()` at startup
    - Call `render_input_form()` to get patient dict
    - On valid submission: show `st.spinner("Predicting...")` while running:
      1. `preprocess(patient_dict)` → feature_vector
      2. `predict_proba(model, feature_vector)` → classical_prob
      3. `quantum_predict(feature_vector, classical_prob)` → risk_score
      4. `get_risk_category(risk_score)` → category, color
      5. `get_top_features(model, feature_names)` → top_features
      6. `generate_explanation(top_features)` → explanation
    - Wrap entire prediction block in try/except; on exception show `st.error` + "Try Again"
      button
    - Call `render_dashboard(...)` with results
    - _Requirements: 1.3, 1.5, 7.5_

- [x] 10. Checkpoint — end-to-end prediction works
  - Ensure all tests pass, ask the user if questions arise.

- [x] 11. Create `assets/styles.css`
  - Write CSS targeting Streamlit's default class names to:
    - Set a clean white/light-grey background
    - Style the form container with a subtle card shadow
    - Style the risk badge (`.risk-badge`) with bold text and rounded corners
    - Style the page heading with the QCare brand color (`#1a73e8`)
  - _Requirements: 7.2_

- [x] 12. Write `README.md`
  - Include sections: Project Overview, Tech Stack, Folder Structure, Setup Instructions,
    How to Generate Dataset, How to Train the Model, How to Run the App, Testing
  - Setup instructions:
    ```bash
    pip install -r requirements.txt
    python model.py generate   # generates dataset/disease_data.csv
    python model.py train      # trains and saves models/trained_model.pkl
    streamlit run app.py
    ```
  - Testing instructions:
    ```bash
    pytest tests/ -v
    ```
  - _Requirements: all_

- [x] 13. Final checkpoint — all tests pass
  - Run `pytest tests/ -v` and ensure all tests pass.
  - Ensure all tests pass, ask the user if questions arise.

---

## Notes

- Tasks marked with `*` are optional and can be skipped for a faster MVP
- Each task references specific requirements for traceability
- Property tests use `hypothesis` with `@given` decorators and run 100+ iterations automatically
- The quantum circuit uses `default.qubit` (CPU simulator) — no quantum hardware required
- Run `python model.py generate` then `python model.py train` before `streamlit run app.py`

## Task Dependency Graph

```json
{
  "waves": [
    {
      "wave": 1,
      "tasks": ["1"]
    },
    {
      "wave": 2,
      "tasks": ["2", "3", "6", "8"]
    },
    {
      "wave": 3,
      "tasks": ["4", "5"]
    },
    {
      "wave": 4,
      "tasks": ["7", "9"]
    },
    {
      "wave": 5,
      "tasks": ["10", "11", "12"]
    },
    {
      "wave": 6,
      "tasks": ["13"]
    }
  ]
}
```

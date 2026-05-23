# Requirements Document

## Introduction

QCare Quantum Disease Predictor is a Streamlit-based web application that classifies patients as
Low Risk, Medium Risk, or High Risk for disease using a quantum-classical hybrid pipeline. A user
fills in a patient input form with vitals and lifestyle data; the app preprocesses the inputs,
runs a classical scikit-learn model, enhances the prediction through a PennyLane variational
quantum circuit, and displays a risk score (0–100%), a risk category, and the top contributing
factors on an interactive dashboard.

---

## Glossary

- **App**: The Streamlit web application (`app.py`) that serves the patient input form and
  prediction dashboard.
- **Preprocessor**: The data preprocessing module (`preprocess.py`) that cleans, encodes, and
  normalizes patient inputs into a feature vector.
- **Classical_Model**: The scikit-learn machine learning model (`model.py`) that produces an
  initial probability estimate from the feature vector.
- **Quantum_Layer**: The PennyLane variational quantum circuit module (`quantum_model.py`) that
  refines the classical probability into a final risk score.
- **Feature_Vector**: A fixed-length numerical array derived from patient inputs, ready for
  model inference.
- **Risk_Score**: A float in [0.0, 1.0] representing the patient's predicted disease risk,
  displayed as a percentage.
- **Risk_Category**: One of three labels — Low Risk, Medium Risk, or High Risk — derived from
  the Risk_Score.
- **Dataset**: The synthetic CSV file (`dataset/disease_data.csv`) used to train the
  Classical_Model.
- **Trained_Model**: The serialized scikit-learn model artifact (`models/trained_model.pkl`).

---

## Requirements

### Requirement 1: Patient Input Form

**User Story:** As a healthcare user, I want to enter patient vitals and lifestyle data through a
web form, so that I can submit a patient profile for disease risk prediction.

#### Acceptance Criteria

1. THE App SHALL display a patient input form with the following vitals fields: Name (text),
   Age (integer, 1–120), Chest Pain (yes/no), Difficulty Breathing (yes/no), Fever or Cough
   (yes/no).
2. THE App SHALL display the following lifestyle fields: Sleep Duration (float, hours per night,
   1–24), Stress Level (integer, 1–10), Physical Activity (low / medium / high), BMI (float,
   10.0–60.0), Smoking (yes/no), Alcohol (yes/no, optional).
3. WHEN a user submits the form with all required fields filled, THE App SHALL pass the collected
   inputs to the Preprocessor.
4. IF a required field is missing or out of range, THEN THE App SHALL display a validation error
   message and prevent form submission.
5. WHEN the form is submitted successfully, THE App SHALL display a loading indicator while
   prediction is in progress.

---

### Requirement 2: Data Preprocessing

**User Story:** As a developer, I want patient inputs to be cleaned and normalized automatically,
so that the model always receives a consistent, well-formed feature vector.

#### Acceptance Criteria

1. WHEN the Preprocessor receives patient inputs, THE Preprocessor SHALL encode binary yes/no
   fields as 1 and 0 respectively.
2. WHEN the Preprocessor receives patient inputs, THE Preprocessor SHALL encode the Physical
   Activity field as an ordinal integer (low=0, medium=1, high=2).
3. WHEN the Preprocessor receives patient inputs, THE Preprocessor SHALL apply min-max
   normalization to all numerical fields (Age, Sleep Duration, Stress Level, BMI) to produce
   values in [0.0, 1.0].
4. THE Preprocessor SHALL return a Feature_Vector of fixed length 10 containing all encoded and
   normalized features in a defined, consistent order.
5. IF any numerical input is outside its valid range, THEN THE Preprocessor SHALL raise a
   ValueError with a descriptive message identifying the offending field.

---

### Requirement 3: Dataset Generation and Loading

**User Story:** As a developer, I want a synthetic training dataset to be available, so that the
Classical_Model can be trained without requiring real patient data.

#### Acceptance Criteria

1. THE Dataset SHALL contain at least 1000 rows of synthetic patient records with the same
   feature columns produced by the Preprocessor.
2. THE Dataset SHALL include a binary target column named `risk_label` where 0 represents
   Low/Medium Risk and 1 represents High Risk.
3. WHEN the training script is run, THE Classical_Model training code SHALL load the Dataset
   from `dataset/disease_data.csv` using Pandas.
4. IF the Dataset file is not found at the expected path, THEN THE Classical_Model training code
   SHALL raise a FileNotFoundError with the missing path.

---

### Requirement 4: Classical ML Training and Inference

**User Story:** As a developer, I want a trained scikit-learn model to produce an initial risk
probability, so that the quantum layer has a meaningful signal to refine.

#### Acceptance Criteria

1. THE Classical_Model SHALL be trained on the Dataset using a Random Forest or Logistic
   Regression classifier from scikit-learn.
2. WHEN training completes, THE Classical_Model SHALL be serialized and saved to
   `models/trained_model.pkl` using joblib.
3. WHEN the App starts, THE Classical_Model SHALL be loaded from `models/trained_model.pkl`.
4. WHEN the Classical_Model receives a Feature_Vector, THE Classical_Model SHALL return a
   probability estimate in [0.0, 1.0] representing the likelihood of High Risk.
5. IF `models/trained_model.pkl` is not found at startup, THEN THE App SHALL display an error
   message instructing the user to run the training script.

---

### Requirement 5: Quantum Layer Enhancement

**User Story:** As a developer, I want a PennyLane variational quantum circuit to refine the
classical probability, so that the final risk score benefits from quantum feature processing.

#### Acceptance Criteria

1. THE Quantum_Layer SHALL implement a variational quantum circuit using PennyLane with at least
   4 qubits.
2. WHEN the Quantum_Layer receives a Feature_Vector, THE Quantum_Layer SHALL encode the first 4
   features as rotation angles using RY gates on each qubit.
3. THE Quantum_Layer SHALL apply at least one layer of CNOT entanglement gates between adjacent
   qubits after the encoding layer.
4. WHEN the Quantum_Layer circuit is executed, THE Quantum_Layer SHALL return the expectation
   value of the PauliZ observable on the first qubit as a float in [-1.0, 1.0].
5. THE Quantum_Layer SHALL combine the classical probability and the quantum expectation value
   using a weighted average to produce the final Risk_Score in [0.0, 1.0].
6. IF the Quantum_Layer circuit execution raises an exception, THEN THE Quantum_Layer SHALL fall
   back to returning the classical probability as the Risk_Score and log a warning.

---

### Requirement 6: Risk Score Output and Dashboard

**User Story:** As a healthcare user, I want to see a clear risk category, score, and explanation
after submitting patient data, so that I can quickly understand the patient's disease risk.

#### Acceptance Criteria

1. WHEN a prediction is complete, THE App SHALL display the Risk_Category as one of: "Low Risk"
   (Risk_Score < 0.33), "Medium Risk" (Risk_Score 0.33–0.66), or "High Risk"
   (Risk_Score > 0.66).
2. WHEN a prediction is complete, THE App SHALL display the Risk_Score as a percentage rounded
   to one decimal place (e.g., "72.4%").
3. WHEN a prediction is complete, THE App SHALL display the top 3 contributing features by name
   and their relative importance values.
4. THE App SHALL render the risk output using a color-coded indicator: green for Low Risk,
   yellow for Medium Risk, red for High Risk.
5. WHEN a prediction is complete, THE App SHALL display a simple natural-language explanation
   summarizing the top contributing factors (e.g., "High stress level and smoking are the
   primary risk factors.").
6. THE App SHALL display a bar chart or gauge visualization of the Risk_Score using Matplotlib
   or Plotly.

---

### Requirement 7: Application Startup and Configuration

**User Story:** As a developer, I want the application to start cleanly and handle missing
dependencies gracefully, so that users see helpful errors rather than stack traces.

#### Acceptance Criteria

1. WHEN the App starts, THE App SHALL load the Trained_Model from `models/trained_model.pkl`
   before rendering the input form.
2. THE App SHALL apply custom CSS styles from `assets/styles.css` to the Streamlit interface.
3. IF `assets/styles.css` is not found, THEN THE App SHALL continue loading without custom
   styles and log a warning.
4. THE App SHALL display a page title of "QCare — Quantum Disease Risk Predictor" in the
   browser tab and as a heading on the page.
5. WHEN the App encounters an unhandled exception during prediction, THE App SHALL display a
   user-friendly error message and a "Try Again" button without crashing the session.

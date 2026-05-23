# Design Document: QCare Quantum Disease Predictor

## Overview

QCare Quantum Disease Predictor is a Streamlit web application that accepts patient vitals and
lifestyle inputs, preprocesses them into a normalized feature vector, runs a scikit-learn
classifier for an initial probability estimate, refines that estimate through a PennyLane
variational quantum circuit (VQC), and displays a risk category (Low / Medium / High), a
percentage risk score, and the top contributing factors on an interactive dashboard.

The implementation lives in five Python files plus supporting assets:

| File | Role |
|---|---|
| `app.py` | Streamlit UI — input form, dashboard, wiring |
| `preprocess.py` | Feature encoding and normalization |
| `model.py` | scikit-learn training, serialization, inference |
| `quantum_model.py` | PennyLane VQC encoding and execution |
| `dataset/disease_data.csv` | Synthetic training data |
| `models/trained_model.pkl` | Serialized trained classifier |
| `assets/styles.css` | Custom Streamlit CSS |

---

## Architecture

```mermaid
graph LR
    A[Patient Input Form<br/>app.py] --> B[Preprocessor<br/>preprocess.py]
    B --> C[Classical Model<br/>model.py]
    C --> D[Quantum Layer<br/>quantum_model.py]
    D --> E[Risk Score + Category]
    E --> F[Prediction Dashboard<br/>app.py]

    G[disease_data.csv] --> H[Training Script<br/>model.py train]
    H --> I[trained_model.pkl]
    I --> C
```

### Data Flow

1. User fills the Streamlit form in `app.py` and clicks **Predict**.
2. `app.py` calls `preprocess.py → preprocess(patient_dict)` → returns a `Feature_Vector`
   (length-10 float array).
3. `app.py` calls `model.py → predict_proba(feature_vector)` → returns `classical_prob` ∈ [0, 1].
4. `app.py` calls `quantum_model.py → quantum_predict(feature_vector, classical_prob)` →
   returns `risk_score` ∈ [0, 1].
5. `app.py` maps `risk_score` to a `Risk_Category` and renders the dashboard.

---

## Components and Interfaces

### Component 1: `preprocess.py` — Feature Preprocessor

**Purpose**: Convert a raw patient dictionary into a fixed-length normalized feature vector.

**Public interface**:
```python
def preprocess(patient: dict) -> list[float]:
    """
    Encode and normalize patient inputs.

    Args:
        patient: dict with keys:
            age (int), chest_pain (bool), difficulty_breathing (bool),
            fever_cough (bool), sleep_hours (float), stress_level (int),
            physical_activity (str: 'low'|'medium'|'high'),
            bmi (float), smoking (bool), alcohol (bool)

    Returns:
        Feature vector of length 10, all values in [0.0, 1.0].

    Raises:
        ValueError: if any field is missing or out of its valid range.
    """
```

**Encoding rules**:

| Feature | Encoding |
|---|---|
| `age` | min-max: (age − 1) / (120 − 1) |
| `chest_pain` | bool → 1 / 0 |
| `difficulty_breathing` | bool → 1 / 0 |
| `fever_cough` | bool → 1 / 0 |
| `sleep_hours` | min-max: (hours − 1) / (24 − 1) |
| `stress_level` | min-max: (level − 1) / (10 − 1) |
| `physical_activity` | ordinal: low=0, medium=0.5, high=1.0 |
| `bmi` | min-max: (bmi − 10) / (60 − 10) |
| `smoking` | bool → 1 / 0 |
| `alcohol` | bool → 1 / 0 |

Feature vector order is fixed as listed above (indices 0–9).

---

### Component 2: `model.py` — Classical ML Model

**Purpose**: Train a Random Forest classifier on the synthetic dataset and expose a
`predict_proba` function for inference.

**Public interface**:
```python
def train_and_save(dataset_path: str, model_path: str) -> None:
    """Load CSV, train RandomForestClassifier, save to model_path with joblib."""

def load_model(model_path: str) -> RandomForestClassifier:
    """Load and return the serialized model. Raises FileNotFoundError if missing."""

def predict_proba(model: RandomForestClassifier, feature_vector: list[float]) -> float:
    """Return P(High Risk) in [0.0, 1.0] for the given feature vector."""
```

**Training details**:
- Classifier: `RandomForestClassifier(n_estimators=100, random_state=42)`
- Train/test split: 80/20
- Target column: `risk_label` (0 = Low/Medium, 1 = High)
- Feature columns: same 10 features produced by `preprocess.py`

---

### Component 3: `quantum_model.py` — Quantum Layer

**Purpose**: Encode the feature vector into a 4-qubit PennyLane circuit, execute it, and combine
the quantum expectation value with the classical probability to produce the final risk score.

**Public interface**:
```python
def quantum_predict(feature_vector: list[float], classical_prob: float) -> float:
    """
    Run the VQC and return the combined risk score in [0.0, 1.0].

    Falls back to classical_prob if circuit execution raises an exception.
    """

def build_circuit(feature_vector: list[float]) -> float:
    """
    PennyLane QNode: encode first 4 features as RY angles, apply CNOT
    entanglement, return PauliZ expectation value on qubit 0.
    """
```

**Circuit architecture** (4 qubits, `default.qubit` device):
```
q0: ──RY(π·f[0])──●──────────────── H ──M(Z)
q1: ──RY(π·f[1])──X──●─────────────────
q2: ──RY(π·f[2])─────X──●──────────────
q3: ──RY(π·f[3])────────X───────────────
```

**Score combination**:
```
quantum_signal = (expectation_value + 1.0) / 2.0   # map [-1,1] → [0,1]
risk_score = 0.6 * classical_prob + 0.4 * quantum_signal
```

---

### Component 4: `app.py` — Streamlit Application

**Purpose**: Render the patient input form, orchestrate the prediction pipeline, and display the
risk dashboard.

**Key functions**:
```python
def load_resources() -> RandomForestClassifier:
    """Load model at startup. Show error and stop if pkl missing."""

def render_input_form() -> dict | None:
    """Render form, validate inputs, return patient dict or None."""

def render_dashboard(patient_name: str, risk_score: float,
                     risk_category: str, feature_importances: dict) -> None:
    """Display risk category badge, score gauge, top-3 features, explanation."""

def get_risk_category(risk_score: float) -> tuple[str, str]:
    """Return (category_label, color_hex) based on score thresholds."""

def get_top_features(model: RandomForestClassifier,
                     feature_names: list[str]) -> dict[str, float]:
    """Return top-3 features by Random Forest feature importance."""

def generate_explanation(top_features: dict[str, float]) -> str:
    """Return a natural-language sentence naming the top contributing factors."""
```

**Risk category thresholds**:

| Score range | Category | Color |
|---|---|---|
| [0.00, 0.33) | Low Risk | `#2ecc71` (green) |
| [0.33, 0.66] | Medium Risk | `#f39c12` (yellow) |
| (0.66, 1.00] | High Risk | `#e74c3c` (red) |

---

### Component 5: Dataset Generator (inline script in `model.py` or separate `generate_dataset.py`)

**Purpose**: Generate `dataset/disease_data.csv` with 1000+ synthetic rows for training.

**Schema**:

| Column | Type | Range |
|---|---|---|
| `age` | float | [0, 1] normalized |
| `chest_pain` | int | 0 or 1 |
| `difficulty_breathing` | int | 0 or 1 |
| `fever_cough` | int | 0 or 1 |
| `sleep_hours` | float | [0, 1] normalized |
| `stress_level` | float | [0, 1] normalized |
| `physical_activity` | float | 0, 0.5, or 1.0 |
| `bmi` | float | [0, 1] normalized |
| `smoking` | int | 0 or 1 |
| `alcohol` | int | 0 or 1 |
| `risk_label` | int | 0 or 1 |

`risk_label` is derived from a weighted sum of risk factors with added noise so the dataset is
realistic but not trivially separable.

---

## Data Models

### PatientInput

```python
@dataclass
class PatientInput:
    name: str                        # display only, not used in model
    age: int                         # 1–120
    chest_pain: bool
    difficulty_breathing: bool
    fever_cough: bool
    sleep_hours: float               # 1.0–24.0
    stress_level: int                # 1–10
    physical_activity: str           # 'low' | 'medium' | 'high'
    bmi: float                       # 10.0–60.0
    smoking: bool
    alcohol: bool                    # optional, defaults to False
```

### FeatureVector

```python
# A plain list[float] of length 10, all values in [0.0, 1.0].
# Index mapping:
# 0: age, 1: chest_pain, 2: difficulty_breathing, 3: fever_cough,
# 4: sleep_hours, 5: stress_level, 6: physical_activity,
# 7: bmi, 8: smoking, 9: alcohol
FeatureVector = list[float]
```

### PredictionResult

```python
@dataclass
class PredictionResult:
    patient_name: str
    risk_score: float                # [0.0, 1.0]
    risk_category: str               # 'Low Risk' | 'Medium Risk' | 'High Risk'
    risk_color: str                  # hex color string
    classical_prob: float            # raw classical model output
    quantum_signal: float            # quantum expectation mapped to [0,1]
    top_features: dict[str, float]   # {feature_name: importance_value}, top 3
    explanation: str                 # natural-language summary
```

---

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of
a system — essentially, a formal statement about what the system should do. Properties serve as
the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: Invalid inputs are always rejected

*For any* patient dictionary where at least one required field is missing or contains a value
outside its valid range, `preprocess()` SHALL raise a `ValueError`.

**Validates: Requirements 2.5, 1.4**

---

### Property 2: Normalized features are always in range

*For any* valid patient dictionary, every element of the feature vector returned by
`preprocess()` SHALL be in [0.0, 1.0].

**Validates: Requirements 2.3, 2.4**

---

### Property 3: Feature vector has fixed length

*For any* valid patient dictionary, the feature vector returned by `preprocess()` SHALL have
exactly 10 elements.

**Validates: Requirements 2.4**

---

### Property 4: Classical model output is a valid probability

*For any* feature vector of length 10 with all values in [0.0, 1.0], `predict_proba()` SHALL
return a float in [0.0, 1.0].

**Validates: Requirements 4.4**

---

### Property 5: Quantum expectation value is bounded

*For any* feature vector of length 10 with all values in [0.0, 1.0], `build_circuit()` SHALL
return a float in [-1.0, 1.0].

**Validates: Requirements 5.4**

---

### Property 6: Combined risk score is a valid probability

*For any* classical probability in [0.0, 1.0] and quantum expectation value in [-1.0, 1.0],
`quantum_predict()` SHALL return a risk score in [0.0, 1.0].

**Validates: Requirements 5.5**

---

### Property 7: Risk category thresholds are exhaustive and consistent

*For any* risk score in [0.0, 1.0], `get_risk_category()` SHALL return exactly one of
"Low Risk", "Medium Risk", or "High Risk", and the returned category SHALL match the defined
threshold rules (< 0.33 → Low, 0.33–0.66 → Medium, > 0.66 → High).

**Validates: Requirements 6.1**

---

### Property 8: Top-3 feature selection is consistent

*For any* feature importance dictionary with at least 3 entries, `get_top_features()` SHALL
return exactly 3 entries, and every returned entry SHALL have an importance value greater than
or equal to every non-returned entry.

**Validates: Requirements 6.3**

---

### Property 9: Explanation always references top features

*For any* non-empty top-features dictionary, `generate_explanation()` SHALL return a non-empty
string that contains at least one of the feature names from the input dictionary.

**Validates: Requirements 6.5**

---

## Error Handling

| Scenario | Location | Behavior |
|---|---|---|
| `trained_model.pkl` missing at startup | `app.py → load_resources()` | `st.error()` + `st.stop()` |
| Field missing or out of range in form | `app.py → render_input_form()` | `st.warning()`, form not submitted |
| `ValueError` from `preprocess()` | `app.py` prediction block | `st.error()` with message, no crash |
| `FileNotFoundError` loading dataset | `model.py → train_and_save()` | Re-raise with descriptive message |
| Quantum circuit execution error | `quantum_model.py → quantum_predict()` | Log warning, return `classical_prob` |
| `assets/styles.css` missing | `app.py` startup | Log warning, continue without styles |
| Unhandled exception during prediction | `app.py` try/except block | `st.error()` + "Try Again" button |

All exceptions are caught at the `app.py` boundary so the Streamlit session never crashes
silently. Internal modules raise typed exceptions (`ValueError`, `FileNotFoundError`) that
`app.py` catches and converts to user-facing messages.

---

## Testing Strategy

### Dual Testing Approach

Unit tests cover specific examples, edge cases, and error conditions. Property-based tests
verify universal invariants across randomly generated inputs. Both are needed for comprehensive
coverage.

### Property-Based Testing

**Library**: `hypothesis` (Python)
**Minimum iterations**: 100 per property test
**Tag format**: `# Feature: quantum-disease-predictor, Property N: <property_text>`

Each correctness property above maps to one `@given`-decorated test:

| Property | Test file | What varies |
|---|---|---|
| P1: Invalid inputs rejected | `tests/test_preprocess.py` | Random dicts with one field out of range |
| P2: Normalized features in range | `tests/test_preprocess.py` | Random valid patient dicts |
| P3: Feature vector length == 10 | `tests/test_preprocess.py` | Random valid patient dicts |
| P4: Classical prob in [0,1] | `tests/test_model.py` | Random length-10 float arrays |
| P5: Quantum expectation in [-1,1] | `tests/test_quantum.py` | Random length-10 float arrays |
| P6: Combined score in [0,1] | `tests/test_quantum.py` | Random (prob, expectation) pairs |
| P7: Category thresholds exhaustive | `tests/test_app.py` | Random floats in [0,1] |
| P8: Top-3 selection consistent | `tests/test_app.py` | Random importance dicts (≥3 entries) |
| P9: Explanation references features | `tests/test_app.py` | Random feature name/value dicts |

### Unit Tests

- `test_preprocess.py`: specific encoding examples (e.g., `age=25` → expected normalized value),
  all three physical activity levels, missing field raises `ValueError`.
- `test_model.py`: model loads without error, `predict_proba` returns float, missing pkl raises
  `FileNotFoundError`.
- `test_quantum.py`: fallback to classical prob when circuit raises exception.
- `test_app.py`: color mapping for each category, explanation is non-empty, risk score formatted
  to one decimal place.

### Integration Tests

- End-to-end: valid patient dict → `preprocess` → `predict_proba` → `quantum_predict` →
  risk score in [0, 1] and category is one of the three valid labels.
- Dataset loading: generated CSV loads correctly and has expected schema.

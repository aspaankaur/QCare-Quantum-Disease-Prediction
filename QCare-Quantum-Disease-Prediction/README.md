# QCare — Quantum Disease Risk Predictor

A hybrid quantum-classical web application that predicts disease risk (**Low / Medium / High**) from patient vitals and lifestyle data. Built with Streamlit for the UI, scikit-learn for classical machine learning, and PennyLane for the variational quantum circuit layer.

---

## Project Overview

QCare combines a classical Random Forest / Logistic Regression model with a PennyLane Variational Quantum Circuit (VQC) to produce a final risk score (0–100%). A patient's vitals and lifestyle inputs are preprocessed into a normalized feature vector, passed through the classical ML model for an initial probability estimate, then refined by the quantum layer. The result is displayed on an interactive dashboard with a risk category, score, top contributing factors, and a color-coded visualization.

---

## Tech Stack

| Library | Purpose |
|---|---|
| [Streamlit](https://streamlit.io/) `1.35.0` | Web UI and interactive dashboard |
| [scikit-learn](https://scikit-learn.org/) `1.5.0` | Classical ML model (Random Forest / Logistic Regression) |
| [PennyLane](https://pennylane.ai/) `0.36.0` | Variational quantum circuit layer |
| [Pandas](https://pandas.pydata.org/) `2.2.2` | Dataset loading and manipulation |
| [NumPy](https://numpy.org/) `1.26.4` | Numerical operations |
| [Matplotlib](https://matplotlib.org/) `3.9.0` | Risk score visualizations |
| [Plotly](https://plotly.com/python/) `5.22.0` | Interactive charts and gauges |
| [joblib](https://joblib.readthedocs.io/) `1.4.2` | Model serialization |
| [pytest](https://pytest.org/) `8.2.2` | Unit and integration testing |
| [hypothesis](https://hypothesis.readthedocs.io/) `6.103.1` | Property-based testing |

---

## Folder Structure

```
quantum-disease-predictor/
├── app.py                 # Main Streamlit app
├── model.py               # Classical ML model (scikit-learn)
├── quantum_model.py       # Quantum circuit logic (PennyLane)
├── preprocess.py          # Data preprocessing
├── requirements.txt
├── README.md
├── dataset/
│   └── disease_data.csv
├── models/
│   └── trained_model.pkl
├── assets/
│   └── styles.css
└── tests/
```

---

## Setup Instructions

1. Clone the repository and navigate to the project root:

```bash
git clone <your-repo-url>
cd quantum-disease-predictor
```

2. (Optional) Create and activate a virtual environment:

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

3. Install all dependencies:

```bash
pip install -r requirements.txt
```

---

## How to Generate Dataset

Generates a synthetic dataset of at least 1000 patient records and saves it to `dataset/disease_data.csv`:

```bash
python model.py generate
```

---

## How to Train the Model

Trains the classical ML model on the generated dataset and saves the serialized artifact to `models/trained_model.pkl`:

```bash
python model.py train
```

> **Note:** You must generate the dataset before training. If `dataset/disease_data.csv` is not found, the script will raise a `FileNotFoundError`.

---

## How to Run the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`. If `models/trained_model.pkl` is missing, the app will display an error instructing you to run the training script first.

---

## Patient Inputs

### Vitals

| Field | Type | Range / Options |
|---|---|---|
| Name | Text | Any string |
| Age | Integer | 1 – 120 |
| Chest Pain | Boolean | Yes / No |
| Difficulty Breathing | Boolean | Yes / No |
| Fever or Cough | Boolean | Yes / No |

### Lifestyle

| Field | Type | Range / Options |
|---|---|---|
| Sleep Duration | Float | 1 – 24 hours per night |
| Stress Level | Integer | 1 – 10 |
| Physical Activity | Categorical | Low / Medium / High |
| BMI | Float | 10.0 – 60.0 |
| Smoking | Boolean | Yes / No |
| Alcohol | Boolean | Yes / No (optional) |

---

## Pipeline

```
Patient Input
     │
     ▼
Preprocessing
  • Binary encode Yes/No fields (1 / 0)
  • Ordinal encode Physical Activity (low=0, medium=1, high=2)
  • Min-max normalize Age, Sleep Duration, Stress Level, BMI → [0.0, 1.0]
  • Output: Feature Vector (length 10)
     │
     ▼
Classical ML (scikit-learn)
  • Random Forest / Logistic Regression
  • Output: Initial probability estimate ∈ [0.0, 1.0]
     │
     ▼
Quantum Layer (PennyLane VQC)
  • Encode first 4 features as RY rotation angles (4 qubits)
  • Apply CNOT entanglement between adjacent qubits
  • Measure PauliZ expectation value on qubit 0 ∈ [-1.0, 1.0]
  • Weighted average with classical probability → Risk Score ∈ [0.0, 1.0]
     │
     ▼
Risk Score & Dashboard
  • Risk Category: Low (<33%) | Medium (33–66%) | High (>66%)
  • Color-coded indicator: 🟢 Green | 🟡 Yellow | 🔴 Red
  • Top 3 contributing features with importance values
  • Natural-language explanation of primary risk factors
  • Bar chart / gauge visualization
```

---

## Testing

Run the full test suite with verbose output:

```bash
pytest tests/ -v
```

The test suite includes:
- **Unit tests** — validate preprocessing, model inference, quantum layer, and risk score logic
- **Property-based tests** (via Hypothesis) — verify invariants hold across a wide range of generated inputs

---

## Deployment

### Streamlit Cloud

1. Push your repository to GitHub (ensure `requirements.txt` is committed).
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with your GitHub account.
3. Click **New app**, select your repository, branch, and set the main file path to `app.py`.
4. Click **Deploy**. Streamlit Cloud will install dependencies and launch the app automatically.

> **Tip:** Add `dataset/disease_data.csv` and `models/trained_model.pkl` to your repository (or generate/train them as part of a startup script) so the deployed app has everything it needs on first launch.

---

## License

This project is for educational and research purposes. See `LICENSE` for details.

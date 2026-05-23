# 📁 QCare Project Structure

```
QCare-Quantum-Disease-Prediction/
│
├── 📄 Core Application Files
│   ├── app.py                          # Main Streamlit application (500+ lines)
│   ├── model.py                        # ML models for 5 diseases (200+ lines)
│   ├── quantum.py                      # Quantum circuit implementation
│   └── utils.py                        # Helper functions & recommendations (150+ lines)
│
├── 📊 Data Files
│   └── data/
│       ├── heart_disease_data.csv      # 200 samples
│       ├── diabetes_data.csv           # 200 samples
│       ├── cancer_data.csv             # 200 samples
│       ├── blood_pressure_data.csv     # 200 samples
│       └── hormonal_data.csv           # 200 samples
│
├── 🔧 Utility Scripts
│   ├── generate_data.py                # Generate training datasets
│   └── test_models.py                  # Test all prediction models
│
├── 📚 Documentation
│   ├── README.md                       # Main documentation
│   ├── QUICKSTART.md                   # Quick start guide
│   ├── FEATURES.md                     # Complete feature list
│   ├── ENHANCEMENTS.md                 # Enhancement summary
│   └── PROJECT_STRUCTURE.md            # This file
│
├── ⚙️ Configuration Files
│   ├── requirements.txt                # Python dependencies
│   ├── .gitignore                      # Git ignore rules
│   └── QCare-Quantum-Disease-Prediction.code-workspace
│
└── 💾 Auto-Generated (Runtime)
    ├── users.json                      # User credentials (encrypted)
    ├── user_logs/                      # Health assessment logs
    │   └── {username}_logs.json        # Per-user logs
    └── __pycache__/                    # Python cache

```

---

## 📄 File Descriptions

### Core Application Files

#### `app.py` (Main Application)
**Purpose**: Streamlit web application with complete UI
**Key Components**:
- Authentication system (login/signup)
- Multi-disease assessment forms
- Result visualization
- Health history tracking
- Navigation and routing

**Main Functions**:
- `login_page()` - User authentication
- `main_app()` - Main application logic
- `show_home()` - Home page
- `show_assessment()` - Health assessment page
- `show_logs()` - Health history page
- `show_about()` - About page
- `display_results()` - Results visualization
- `show_fact()` - Educational pop-ups

#### `model.py` (Prediction Models)
**Purpose**: Machine learning models for disease prediction
**Key Components**:
- 5 Random Forest classifiers
- Training data loading
- Prediction functions
- Quantum integration

**Models**:
1. `predict_heart_disease()` - Heart disease risk
2. `predict_diabetes()` - Diabetes risk
3. `predict_cancer()` - Cancer risk
4. `predict_blood_pressure()` - BP risk
5. `predict_hormonal_imbalance()` - Hormonal risk

#### `quantum.py` (Quantum Computing)
**Purpose**: Quantum circuit for enhanced predictions
**Key Components**:
- PennyLane quantum device
- 2-qubit quantum circuit
- Rotation and CNOT gates
- Expectation value measurement

#### `utils.py` (Helper Functions)
**Purpose**: Utility functions and recommendations
**Key Components**:
- Health facts database
- Recommendation engine
- User log management
- Data persistence functions

**Main Functions**:
- `get_health_facts()` - Random health facts
- `get_recommendations()` - Personalized advice
- `save_user_log()` - Save assessment
- `load_user_logs()` - Load history

---

## 📊 Data Files

### Training Datasets (CSV Format)

Each dataset contains 200 samples with realistic distributions:

#### `heart_disease_data.csv`
**Columns**: age, bmi, chest_pain, shortness_breath, heart_rate, family_history, smoking, risk_level
**Risk Distribution**: Low (43), Medium (80), High (77)

#### `diabetes_data.csv`
**Columns**: age, bmi, frequent_urination, excessive_thirst, family_history, fatigue, risk_level
**Risk Distribution**: Low (39), Medium (61), High (100)

#### `cancer_data.csv`
**Columns**: age, family_history, tobacco_use, alcohol_consumption, risk_level
**Risk Distribution**: Low (76), Medium (70), High (54)

#### `blood_pressure_data.csv`
**Columns**: systolic, diastolic, age, bmi, salt_intake, risk_level
**Risk Distribution**: Low (45), Medium (48), High (107)

#### `hormonal_data.csv`
**Columns**: age, gender, irregular_periods, mood_swings, sleep_issues, risk_level
**Risk Distribution**: Low (96), Medium (65), High (39)

---

## 🔧 Utility Scripts

### `generate_data.py`
**Purpose**: Generate comprehensive training datasets
**Features**:
- Realistic data generation
- Correlation-based features
- Balanced risk distributions
- Statistical summaries

**Usage**:
```bash
python generate_data.py
```

### `test_models.py`
**Purpose**: Test all prediction models
**Features**:
- Tests all 5 disease models
- Tests quantum circuit
- Displays risk predictions
- Verifies system readiness

**Usage**:
```bash
python test_models.py
```

---

## 📚 Documentation Files

### `README.md`
- Project overview
- Features list
- Installation instructions
- Technology stack
- Usage guide
- Disclaimer

### `QUICKSTART.md`
- Step-by-step setup
- First-time usage guide
- Feature overview
- Troubleshooting
- Tips for best results

### `FEATURES.md`
- Complete feature list (50+)
- Detailed descriptions
- Technical specifications
- UI components
- Future enhancements

### `ENHANCEMENTS.md`
- Before/after comparison
- New features added
- Technical improvements
- Statistics and metrics
- Achievement summary

### `PROJECT_STRUCTURE.md`
- This file
- Project organization
- File descriptions
- Data flow
- Architecture overview

---

## ⚙️ Configuration Files

### `requirements.txt`
**Dependencies**:
```
streamlit==1.31.0
pandas==2.1.4
numpy==1.26.3
scikit-learn==1.4.0
pennylane==0.35.0
plotly==5.18.0
```

### `.gitignore`
**Ignored Files**:
- Python cache (`__pycache__/`)
- User data (`users.json`, `user_logs/`)
- IDE files (`.vscode/`, `.idea/`)
- OS files (`.DS_Store`, `Thumbs.db`)

---

## 💾 Runtime Files (Auto-Generated)

### `users.json`
**Purpose**: Store user credentials
**Format**:
```json
{
  "username": "hashed_password_sha256"
}
```

### `user_logs/{username}_logs.json`
**Purpose**: Store user health assessments
**Format**:
```json
[
  {
    "age": 30,
    "gender": "Male",
    "bmi": 24.5,
    "heart_risk": "Low",
    "diabetes_risk": "Low",
    "timestamp": "2026-05-23 17:30:00"
  }
]
```

---

## 🔄 Data Flow

```
User Input
    ↓
[app.py] - Collect data from forms
    ↓
[model.py] - Process through ML models
    ↓
[quantum.py] - Enhance with quantum circuits
    ↓
[utils.py] - Generate recommendations
    ↓
[app.py] - Display results & visualizations
    ↓
[utils.py] - Save to user logs
```

---

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────┐
│         Streamlit Frontend              │
│  (app.py - User Interface)              │
└─────────────┬───────────────────────────┘
              │
              ↓
┌─────────────────────────────────────────┐
│      Application Logic Layer            │
│  - Authentication                       │
│  - Form Handling                        │
│  - Navigation                           │
└─────────────┬───────────────────────────┘
              │
              ↓
┌─────────────────────────────────────────┐
│      Prediction Engine                  │
│  (model.py - ML Models)                 │
│  - Random Forest Classifiers            │
│  - Feature Processing                   │
└─────────────┬───────────────────────────┘
              │
              ↓
┌─────────────────────────────────────────┐
│      Quantum Enhancement                │
│  (quantum.py - Quantum Circuits)        │
│  - PennyLane Integration                │
│  - Quantum Measurements                 │
└─────────────┬───────────────────────────┘
              │
              ↓
┌─────────────────────────────────────────┐
│      Recommendation Engine              │
│  (utils.py - Helper Functions)          │
│  - Personalized Advice                  │
│  - Health Facts                         │
└─────────────┬───────────────────────────┘
              │
              ↓
┌─────────────────────────────────────────┐
│      Data Persistence Layer             │
│  - User Credentials (users.json)        │
│  - Health Logs (user_logs/)             │
│  - Training Data (data/*.csv)           │
└─────────────────────────────────────────┘
```

---

## 📊 Component Interaction

```
┌──────────┐     ┌──────────┐     ┌──────────┐
│  User    │────▶│  Login   │────▶│   Home   │
└──────────┘     └──────────┘     └──────────┘
                                        │
                                        ↓
                              ┌──────────────────┐
                              │   Assessment     │
                              └────────┬─────────┘
                                       │
                    ┌──────────────────┼──────────────────┐
                    ↓                  ↓                  ↓
              ┌──────────┐      ┌──────────┐      ┌──────────┐
              │  Heart   │      │ Diabetes │      │  Cancer  │
              └──────────┘      └──────────┘      └──────────┘
                    │                  │                  │
                    └──────────────────┼──────────────────┘
                                       ↓
                              ┌──────────────────┐
                              │   Predictions    │
                              └────────┬─────────┘
                                       │
                                       ↓
                              ┌──────────────────┐
                              │  Visualizations  │
                              └────────┬─────────┘
                                       │
                                       ↓
                              ┌──────────────────┐
                              │ Recommendations  │
                              └────────┬─────────┘
                                       │
                                       ↓
                              ┌──────────────────┐
                              │   Save Logs      │
                              └──────────────────┘
```

---

## 🎯 Key Design Principles

1. **Modularity**: Separate concerns (UI, logic, data)
2. **Scalability**: Easy to add new diseases
3. **Maintainability**: Clear code structure
4. **Security**: Encrypted passwords, local storage
5. **User-Friendly**: Intuitive navigation
6. **Educational**: Learning integrated throughout
7. **Professional**: Production-ready code

---

**Total Files**: 18 files
**Total Lines of Code**: ~1500+ lines
**Total Data Points**: 1000+ samples
**Total Features**: 50+ features

🏥 **QCare - Professional Health Assessment Platform** ✨

from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.preprocessing import StandardScaler
import numpy as np
import pandas as pd
from quantum import quantum_circuit

# Load training data from CSV files
def load_training_data():
    """Load training data from CSV files"""
    try:
        heart_data = pd.read_csv('data/heart_disease_data.csv')
        diabetes_data = pd.read_csv('data/diabetes_data.csv')
        cancer_data = pd.read_csv('data/cancer_data.csv')
        bp_data = pd.read_csv('data/blood_pressure_data.csv')
        hormonal_data = pd.read_csv('data/hormonal_data.csv')
        return heart_data, diabetes_data, cancer_data, bp_data, hormonal_data
    except FileNotFoundError:
        # Return None if files don't exist, will use default training data
        return None, None, None, None, None

# Heart Disease Model
def train_heart_model():
    """Train heart disease prediction model"""
    # Default training data
    X = np.array([
        [45, 28.5, 1, 1, 85, 1, 1],  # age, bmi, chest_pain, breath, heart_rate, family_history, smoking
        [35, 22.0, 0, 0, 70, 0, 0],
        [60, 32.0, 1, 1, 95, 1, 1],
        [50, 26.5, 1, 0, 80, 1, 0],
        [40, 24.0, 0, 0, 72, 0, 0],
        [55, 30.0, 1, 1, 90, 1, 1],
        [30, 21.0, 0, 0, 68, 0, 0],
        [65, 33.0, 1, 1, 100, 1, 1],
        [42, 25.0, 0, 1, 75, 0, 0],
        [58, 31.0, 1, 1, 92, 1, 1]
    ])
    
    y = np.array([1, 0, 2, 1, 0, 2, 0, 2, 1, 2])  # 0: Low, 1: Medium, 2: High
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    return model

heart_model = train_heart_model()

def predict_heart_disease(age, bmi, chest_pain, shortness_breath, heart_rate, family_history, smoking):
    """Predict heart disease risk"""
    data = np.array([[age, bmi, chest_pain, shortness_breath, heart_rate, family_history, smoking]])
    
    prediction = heart_model.predict(data)[0]
    probability = heart_model.predict_proba(data)[0]
    
    # Quantum enhancement
    quantum_score = quantum_circuit(chest_pain, shortness_breath)
    adjusted_score = (probability[prediction] + abs(quantum_score)) / 2
    
    risk_level = "Low" if prediction == 0 else "Medium" if prediction == 1 else "High"
    return risk_level, adjusted_score

# Diabetes Model
def train_diabetes_model():
    """Train diabetes prediction model"""
    X = np.array([
        [55, 32.0, 1, 1, 1, 1],  # age, bmi, frequent_urination, thirst, family_history, fatigue
        [30, 22.0, 0, 0, 0, 0],
        [65, 35.0, 1, 1, 1, 1],
        [45, 28.0, 1, 0, 1, 1],
        [35, 24.0, 0, 0, 0, 0],
        [60, 33.0, 1, 1, 1, 1],
        [28, 21.0, 0, 0, 0, 0],
        [70, 36.0, 1, 1, 1, 1],
        [40, 26.0, 0, 1, 0, 1],
        [58, 31.0, 1, 1, 1, 1]
    ])
    
    y = np.array([2, 0, 2, 1, 0, 2, 0, 2, 1, 2])
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    return model

diabetes_model = train_diabetes_model()

def predict_diabetes(age, bmi, frequent_urination, excessive_thirst, family_history, fatigue):
    """Predict diabetes risk"""
    data = np.array([[age, bmi, frequent_urination, excessive_thirst, family_history, fatigue]])
    
    prediction = diabetes_model.predict(data)[0]
    probability = diabetes_model.predict_proba(data)[0]
    
    # Quantum enhancement
    quantum_score = quantum_circuit(frequent_urination, excessive_thirst)
    adjusted_score = (probability[prediction] + abs(quantum_score)) / 2
    
    risk_level = "Low" if prediction == 0 else "Medium" if prediction == 1 else "High"
    return risk_level, adjusted_score

# Cancer Risk Model
def train_cancer_model():
    """Train cancer risk prediction model"""
    X = np.array([
        [60, 1, 1, 1],  # age, family_history, tobacco, alcohol
        [30, 0, 0, 0],
        [70, 1, 1, 1],
        [50, 1, 1, 0],
        [35, 0, 0, 0],
        [65, 1, 1, 1],
        [28, 0, 0, 0],
        [75, 1, 1, 1],
        [45, 0, 1, 0],
        [68, 1, 1, 1]
    ])
    
    y = np.array([2, 0, 2, 1, 0, 2, 0, 2, 1, 2])
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    return model

cancer_model = train_cancer_model()

def predict_cancer(age, family_history, tobacco_use, alcohol_consumption):
    """Predict cancer risk"""
    data = np.array([[age, family_history, tobacco_use, alcohol_consumption]])
    
    prediction = cancer_model.predict(data)[0]
    probability = cancer_model.predict_proba(data)[0]
    
    # Quantum enhancement
    quantum_score = quantum_circuit(tobacco_use, alcohol_consumption)
    adjusted_score = (probability[prediction] + abs(quantum_score)) / 2
    
    risk_level = "Low" if prediction == 0 else "Medium" if prediction == 1 else "High"
    return risk_level, adjusted_score

# Blood Pressure Model
def train_bp_model():
    """Train blood pressure prediction model"""
    X = np.array([
        [140, 95, 55, 32.0, 1],  # systolic, diastolic, age, bmi, salt_intake
        [110, 70, 30, 22.0, 0],
        [160, 105, 65, 35.0, 1],
        [130, 85, 45, 28.0, 1],
        [115, 75, 35, 24.0, 0],
        [150, 100, 60, 33.0, 1],
        [105, 68, 28, 21.0, 0],
        [170, 110, 70, 36.0, 1],
        [125, 80, 40, 26.0, 0],
        [155, 102, 62, 31.0, 1]
    ])
    
    y = np.array([2, 0, 2, 1, 0, 2, 0, 2, 1, 2])
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    return model

bp_model = train_bp_model()

def predict_blood_pressure(systolic, diastolic, age, bmi, salt_intake):
    """Predict blood pressure risk"""
    data = np.array([[systolic, diastolic, age, bmi, salt_intake]])
    
    prediction = bp_model.predict(data)[0]
    probability = bp_model.predict_proba(data)[0]
    
    # Quantum enhancement
    bp_normalized = (systolic - 120) / 40  # Normalize around 120
    quantum_score = quantum_circuit(min(1, max(0, bp_normalized)), salt_intake)
    adjusted_score = (probability[prediction] + abs(quantum_score)) / 2
    
    risk_level = "Low" if prediction == 0 else "Medium" if prediction == 1 else "High"
    return risk_level, adjusted_score

# Hormonal Imbalance Model
def train_hormonal_model():
    """Train hormonal imbalance prediction model"""
    X = np.array([
        [35, 1, 1, 1, 1],  # age, gender(1=female), irregular_periods, mood_swings, sleep_issues
        [25, 1, 0, 0, 0],
        [45, 1, 1, 1, 1],
        [30, 0, 0, 1, 1],
        [28, 1, 0, 0, 0],
        [50, 1, 1, 1, 1],
        [22, 1, 0, 0, 0],
        [55, 1, 1, 1, 1],
        [32, 0, 0, 1, 0],
        [48, 1, 1, 1, 1]
    ])
    
    y = np.array([2, 0, 2, 1, 0, 2, 0, 2, 1, 2])
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    return model

hormonal_model = train_hormonal_model()

def predict_hormonal_imbalance(age, gender, irregular_periods, mood_swings, sleep_issues):
    """Predict hormonal imbalance risk"""
    gender_encoded = 1 if gender == "Female" else 0
    data = np.array([[age, gender_encoded, irregular_periods, mood_swings, sleep_issues]])
    
    prediction = hormonal_model.predict(data)[0]
    probability = hormonal_model.predict_proba(data)[0]
    
    # Quantum enhancement
    quantum_score = quantum_circuit(mood_swings, sleep_issues)
    adjusted_score = (probability[prediction] + abs(quantum_score)) / 2
    
    risk_level = "Low" if prediction == 0 else "Medium" if prediction == 1 else "High"
    return risk_level, adjusted_score

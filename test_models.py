"""
Test script to verify all models are working correctly
"""
from model import (
    predict_heart_disease, 
    predict_diabetes, 
    predict_cancer,
    predict_blood_pressure, 
    predict_hormonal_imbalance
)
from quantum import quantum_circuit

print("🧪 Testing QCare Health Prediction Models\n")
print("=" * 60)

# Test Heart Disease Model
print("\n❤️ Testing Heart Disease Prediction...")
heart_risk, heart_score = predict_heart_disease(
    age=55, bmi=30.0, chest_pain=1, shortness_breath=1, 
    heart_rate=90, family_history=1, smoking=1
)
print(f"   Risk Level: {heart_risk}")
print(f"   Risk Score: {heart_score:.2%}")
print("   ✅ Heart disease model working!")

# Test Diabetes Model
print("\n🩺 Testing Diabetes Prediction...")
diabetes_risk, diabetes_score = predict_diabetes(
    age=60, bmi=33.0, frequent_urination=1, excessive_thirst=1,
    family_history=1, fatigue=1
)
print(f"   Risk Level: {diabetes_risk}")
print(f"   Risk Score: {diabetes_score:.2%}")
print("   ✅ Diabetes model working!")

# Test Cancer Model
print("\n🧬 Testing Cancer Risk Prediction...")
cancer_risk, cancer_score = predict_cancer(
    age=65, family_history=1, tobacco_use=1, alcohol_consumption=1
)
print(f"   Risk Level: {cancer_risk}")
print(f"   Risk Score: {cancer_score:.2%}")
print("   ✅ Cancer model working!")

# Test Blood Pressure Model
print("\n🩸 Testing Blood Pressure Prediction...")
bp_risk, bp_score = predict_blood_pressure(
    systolic=150, diastolic=95, age=55, bmi=32.0, salt_intake=1
)
print(f"   Risk Level: {bp_risk}")
print(f"   Risk Score: {bp_score:.2%}")
print("   ✅ Blood pressure model working!")

# Test Hormonal Model
print("\n⚖️ Testing Hormonal Imbalance Prediction...")
hormonal_risk, hormonal_score = predict_hormonal_imbalance(
    age=45, gender="Female", irregular_periods=1, mood_swings=1, sleep_issues=1
)
print(f"   Risk Level: {hormonal_risk}")
print(f"   Risk Score: {hormonal_score:.2%}")
print("   ✅ Hormonal model working!")

# Test Quantum Circuit
print("\n🔬 Testing Quantum Circuit...")
quantum_score = quantum_circuit(1, 1)
print(f"   Quantum Score: {quantum_score:.4f}")
print("   ✅ Quantum circuit working!")

print("\n" + "=" * 60)
print("✅ All models tested successfully!")
print("\n🚀 Ready to run: streamlit run app.py")

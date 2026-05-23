"""
Script to generate comprehensive dummy health data for training models
"""
import pandas as pd
import numpy as np

np.random.seed(42)

def generate_heart_disease_data(n_samples=200):
    """Generate heart disease dataset"""
    data = []
    for _ in range(n_samples):
        age = np.random.randint(25, 80)
        bmi = np.random.uniform(18, 40)
        chest_pain = np.random.choice([0, 1], p=[0.6, 0.4])
        shortness_breath = np.random.choice([0, 1], p=[0.7, 0.3])
        heart_rate = np.random.randint(60, 110)
        family_history = np.random.choice([0, 1], p=[0.7, 0.3])
        smoking = np.random.choice([0, 1], p=[0.7, 0.3])
        
        # Calculate risk based on factors
        risk_score = (
            (age > 50) * 0.3 +
            (bmi > 30) * 0.2 +
            chest_pain * 0.2 +
            shortness_breath * 0.15 +
            (heart_rate > 90) * 0.1 +
            family_history * 0.15 +
            smoking * 0.2
        )
        
        if risk_score > 0.6:
            risk_level = 2  # High
        elif risk_score > 0.3:
            risk_level = 1  # Medium
        else:
            risk_level = 0  # Low
        
        data.append([age, bmi, chest_pain, shortness_breath, heart_rate, 
                    family_history, smoking, risk_level])
    
    df = pd.DataFrame(data, columns=['age', 'bmi', 'chest_pain', 'shortness_breath',
                                     'heart_rate', 'family_history', 'smoking', 'risk_level'])
    return df

def generate_diabetes_data(n_samples=200):
    """Generate diabetes dataset"""
    data = []
    for _ in range(n_samples):
        age = np.random.randint(20, 75)
        bmi = np.random.uniform(18, 42)
        frequent_urination = np.random.choice([0, 1], p=[0.65, 0.35])
        excessive_thirst = np.random.choice([0, 1], p=[0.65, 0.35])
        family_history = np.random.choice([0, 1], p=[0.6, 0.4])
        fatigue = np.random.choice([0, 1], p=[0.6, 0.4])
        
        risk_score = (
            (age > 45) * 0.25 +
            (bmi > 30) * 0.3 +
            frequent_urination * 0.2 +
            excessive_thirst * 0.2 +
            family_history * 0.25 +
            fatigue * 0.15
        )
        
        if risk_score > 0.6:
            risk_level = 2
        elif risk_score > 0.35:
            risk_level = 1
        else:
            risk_level = 0
        
        data.append([age, bmi, frequent_urination, excessive_thirst, 
                    family_history, fatigue, risk_level])
    
    df = pd.DataFrame(data, columns=['age', 'bmi', 'frequent_urination', 
                                     'excessive_thirst', 'family_history', 
                                     'fatigue', 'risk_level'])
    return df

def generate_cancer_data(n_samples=200):
    """Generate cancer risk dataset"""
    data = []
    for _ in range(n_samples):
        age = np.random.randint(25, 85)
        family_history = np.random.choice([0, 1], p=[0.75, 0.25])
        tobacco_use = np.random.choice([0, 1], p=[0.7, 0.3])
        alcohol_consumption = np.random.choice([0, 1], p=[0.65, 0.35])
        
        risk_score = (
            (age > 55) * 0.35 +
            family_history * 0.3 +
            tobacco_use * 0.25 +
            alcohol_consumption * 0.2
        )
        
        if risk_score > 0.55:
            risk_level = 2
        elif risk_score > 0.3:
            risk_level = 1
        else:
            risk_level = 0
        
        data.append([age, family_history, tobacco_use, alcohol_consumption, risk_level])
    
    df = pd.DataFrame(data, columns=['age', 'family_history', 'tobacco_use', 
                                     'alcohol_consumption', 'risk_level'])
    return df

def generate_blood_pressure_data(n_samples=200):
    """Generate blood pressure dataset"""
    data = []
    for _ in range(n_samples):
        age = np.random.randint(25, 75)
        bmi = np.random.uniform(18, 40)
        salt_intake = np.random.choice([0, 1], p=[0.6, 0.4])
        
        # Generate BP based on risk factors
        base_systolic = 110 + (age - 25) * 0.5 + (bmi - 22) * 1.5 + salt_intake * 15
        base_diastolic = 70 + (age - 25) * 0.3 + (bmi - 22) * 0.8 + salt_intake * 8
        
        systolic = int(base_systolic + np.random.normal(0, 5))
        diastolic = int(base_diastolic + np.random.normal(0, 3))
        
        # Ensure realistic ranges
        systolic = max(90, min(180, systolic))
        diastolic = max(60, min(120, diastolic))
        
        if systolic >= 140 or diastolic >= 90:
            risk_level = 2
        elif systolic >= 130 or diastolic >= 85:
            risk_level = 1
        else:
            risk_level = 0
        
        data.append([systolic, diastolic, age, bmi, salt_intake, risk_level])
    
    df = pd.DataFrame(data, columns=['systolic', 'diastolic', 'age', 'bmi', 
                                     'salt_intake', 'risk_level'])
    return df

def generate_hormonal_data(n_samples=200):
    """Generate hormonal imbalance dataset"""
    data = []
    for _ in range(n_samples):
        age = np.random.randint(20, 60)
        gender = np.random.choice([0, 1], p=[0.3, 0.7])  # 0: Male, 1: Female
        irregular_periods = np.random.choice([0, 1], p=[0.7, 0.3]) if gender == 1 else 0
        mood_swings = np.random.choice([0, 1], p=[0.6, 0.4])
        sleep_issues = np.random.choice([0, 1], p=[0.6, 0.4])
        
        risk_score = (
            (age > 40) * 0.2 +
            irregular_periods * 0.3 +
            mood_swings * 0.25 +
            sleep_issues * 0.25
        )
        
        if risk_score > 0.5:
            risk_level = 2
        elif risk_score > 0.25:
            risk_level = 1
        else:
            risk_level = 0
        
        data.append([age, gender, irregular_periods, mood_swings, sleep_issues, risk_level])
    
    df = pd.DataFrame(data, columns=['age', 'gender', 'irregular_periods', 
                                     'mood_swings', 'sleep_issues', 'risk_level'])
    return df

if __name__ == "__main__":
    print("Generating comprehensive health datasets...")
    
    # Generate datasets
    heart_df = generate_heart_disease_data(200)
    diabetes_df = generate_diabetes_data(200)
    cancer_df = generate_cancer_data(200)
    bp_df = generate_blood_pressure_data(200)
    hormonal_df = generate_hormonal_data(200)
    
    # Save to CSV
    heart_df.to_csv('data/heart_disease_data.csv', index=False)
    diabetes_df.to_csv('data/diabetes_data.csv', index=False)
    cancer_df.to_csv('data/cancer_data.csv', index=False)
    bp_df.to_csv('data/blood_pressure_data.csv', index=False)
    hormonal_df.to_csv('data/hormonal_data.csv', index=False)
    
    print("✅ Heart Disease Data: 200 samples")
    print("✅ Diabetes Data: 200 samples")
    print("✅ Cancer Risk Data: 200 samples")
    print("✅ Blood Pressure Data: 200 samples")
    print("✅ Hormonal Data: 200 samples")
    print("\nAll datasets generated successfully!")
    
    # Display statistics
    print("\n📊 Dataset Statistics:")
    print(f"\nHeart Disease Risk Distribution:")
    print(heart_df['risk_level'].value_counts().sort_index())
    print(f"\nDiabetes Risk Distribution:")
    print(diabetes_df['risk_level'].value_counts().sort_index())
    print(f"\nCancer Risk Distribution:")
    print(cancer_df['risk_level'].value_counts().sort_index())
    print(f"\nBlood Pressure Risk Distribution:")
    print(bp_df['risk_level'].value_counts().sort_index())
    print(f"\nHormonal Risk Distribution:")
    print(hormonal_df['risk_level'].value_counts().sort_index())

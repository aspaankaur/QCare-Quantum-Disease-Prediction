import json
import os
from datetime import datetime
import random

def get_health_facts(category):
    """Return health facts for different categories"""
    facts = {
        'heart': [
            "💓 Your heart beats about 100,000 times per day!",
            "🏃 Regular exercise can reduce heart disease risk by 35%",
            "🥗 A Mediterranean diet can lower heart disease risk by 30%",
            "😴 Getting 7-8 hours of sleep is crucial for heart health"
        ],
        'diabetes': [
            "🍎 Eating fiber-rich foods can help regulate blood sugar",
            "💪 30 minutes of daily exercise can reduce diabetes risk by 50%",
            "💧 Staying hydrated helps your kidneys flush out excess sugar",
            "🥦 Green leafy vegetables are excellent for blood sugar control"
        ],
        'cancer': [
            "🌞 Vitamin D from sunlight may help prevent certain cancers",
            "🥕 Colorful fruits and vegetables contain cancer-fighting antioxidants",
            "🚭 Quitting smoking reduces cancer risk within just 5 years",
            "🏋️ Regular exercise can reduce cancer risk by up to 40%"
        ],
        'blood_pressure': [
            "🧘 Meditation can lower blood pressure by 5-10 mmHg",
            "🍌 Potassium-rich foods help balance sodium and lower BP",
            "🚶 A 30-minute daily walk can reduce BP by 4-9 mmHg",
            "☕ Limiting caffeine can help maintain healthy blood pressure"
        ],
        'hormonal': [
            "😴 Sleep regulates hormone production and balance",
            "🧘 Stress management is key to hormonal health",
            "🥑 Healthy fats support hormone production",
            "💪 Strength training helps balance hormones naturally"
        ]
    }
    
    return random.choice(facts.get(category, ["Stay healthy!"]))

def get_recommendations(disease_type, risk_level, user_data):
    """Generate personalized recommendations based on risk assessment"""
    recommendations = []
    
    if disease_type == 'heart':
        if risk_level == 'High':
            recommendations.extend([
                "🚨 Consult a cardiologist immediately for comprehensive evaluation",
                "💊 Discuss medication options with your doctor",
                "🏃 Start a supervised cardiac rehabilitation program",
                "📊 Monitor blood pressure and cholesterol regularly"
            ])
        elif risk_level == 'Medium':
            recommendations.extend([
                "🩺 Schedule a cardiac checkup within the next month",
                "🥗 Adopt a heart-healthy diet (Mediterranean or DASH diet)",
                "🚶 Aim for 150 minutes of moderate exercise per week",
                "🧘 Practice stress management techniques"
            ])
        else:
            recommendations.extend([
                "✅ Maintain your healthy lifestyle habits",
                "🏃 Continue regular physical activity",
                "🥗 Keep eating a balanced, nutritious diet",
                "📅 Get annual health checkups"
            ])
    
    elif disease_type == 'diabetes':
        if risk_level == 'High':
            recommendations.extend([
                "🚨 Get HbA1c and fasting glucose tests immediately",
                "👨‍⚕️ Consult an endocrinologist for diabetes management",
                "📊 Start monitoring blood glucose levels daily",
                "🥗 Work with a dietitian for meal planning"
            ])
        elif risk_level == 'Medium':
            recommendations.extend([
                "🩺 Get glucose tolerance test within 2-3 months",
                "🍎 Reduce sugar and refined carbohydrate intake",
                "💪 Exercise 30 minutes daily to improve insulin sensitivity",
                "⚖️ Aim for gradual weight loss if overweight"
            ])
        else:
            recommendations.extend([
                "✅ Maintain healthy blood sugar levels",
                "🥗 Continue balanced diet with complex carbs",
                "🏃 Stay physically active",
                "📅 Annual diabetes screening recommended"
            ])
    
    elif disease_type == 'cancer':
        if risk_level == 'High':
            recommendations.extend([
                "🚨 Schedule comprehensive cancer screening immediately",
                "👨‍⚕️ Consult an oncologist for risk assessment",
                "🧬 Consider genetic counseling if family history present",
                "🚭 Quit smoking/tobacco use immediately with professional help"
            ])
        elif risk_level == 'Medium':
            recommendations.extend([
                "🩺 Follow age-appropriate cancer screening guidelines",
                "🥗 Eat plenty of fruits, vegetables, and whole grains",
                "🚭 Avoid tobacco and limit alcohol consumption",
                "☀️ Protect skin from excessive sun exposure"
            ])
        else:
            recommendations.extend([
                "✅ Continue healthy lifestyle choices",
                "🥗 Maintain diet rich in antioxidants",
                "🏃 Stay physically active",
                "📅 Follow routine screening schedules"
            ])
    
    elif disease_type == 'blood_pressure':
        if risk_level == 'High':
            recommendations.extend([
                "🚨 Seek immediate medical attention for hypertension",
                "💊 Discuss antihypertensive medication with doctor",
                "🧂 Reduce sodium intake to less than 1,500mg daily",
                "📊 Monitor blood pressure twice daily"
            ])
        elif risk_level == 'Medium':
            recommendations.extend([
                "🩺 Check blood pressure weekly",
                "🧂 Limit salt intake to 2,300mg sodium per day",
                "🏃 Regular aerobic exercise (walking, swimming, cycling)",
                "😌 Practice relaxation techniques to reduce stress"
            ])
        else:
            recommendations.extend([
                "✅ Maintain healthy blood pressure levels",
                "🥗 Continue balanced, low-sodium diet",
                "🏃 Stay active with regular exercise",
                "📅 Annual BP monitoring recommended"
            ])
    
    elif disease_type == 'hormonal':
        if risk_level == 'High':
            recommendations.extend([
                "🚨 Consult an endocrinologist for hormone testing",
                "💊 Discuss hormone therapy options if appropriate",
                "😴 Prioritize 7-9 hours of quality sleep nightly",
                "🧘 Implement stress reduction strategies"
            ])
        elif risk_level == 'Medium':
            recommendations.extend([
                "🩺 Get comprehensive hormone panel testing",
                "🥑 Eat healthy fats to support hormone production",
                "💪 Include strength training in exercise routine",
                "😴 Maintain consistent sleep schedule"
            ])
        else:
            recommendations.extend([
                "✅ Maintain hormonal balance with healthy habits",
                "🥗 Continue balanced nutrition",
                "😴 Keep regular sleep patterns",
                "🧘 Manage stress effectively"
            ])
    
    # Add BMI-specific recommendations
    if 'bmi' in user_data:
        bmi = user_data['bmi']
        if bmi > 30:
            recommendations.append("⚖️ Consider weight management program - obesity increases multiple health risks")
        elif bmi > 25:
            recommendations.append("⚖️ Gradual weight loss of 5-10% can significantly improve health")
        elif bmi < 18.5:
            recommendations.append("⚖️ Consult nutritionist about healthy weight gain strategies")
    
    return recommendations

def save_user_log(username, data):
    """Save user health assessment log"""
    log_dir = 'user_logs'
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    log_file = os.path.join(log_dir, f'{username}_logs.json')
    
    logs = []
    if os.path.exists(log_file):
        with open(log_file, 'r') as f:
            logs = json.load(f)
    
    logs.append(data)
    
    with open(log_file, 'w') as f:
        json.dump(logs, f, indent=2)

def load_user_logs(username):
    """Load user health assessment logs"""
    log_file = os.path.join('user_logs', f'{username}_logs.json')
    
    if os.path.exists(log_file):
        with open(log_file, 'r') as f:
            return json.load(f)
    
    return []

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import json
import os
from model import (
    predict_heart_disease, predict_diabetes, predict_cancer,
    predict_blood_pressure, predict_hormonal_imbalance
)
from quantum import quantum_circuit
from utils import get_health_facts, get_recommendations, save_user_log, load_user_logs
import hashlib

# Page configuration
st.set_page_config(
    page_title="QCare - Quantum Health Prediction",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        padding: 20px;
    }
    .fact-popup {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 15px;
        margin: 10px 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .risk-card {
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .recommendation-box {
        background-color: #f0f8ff;
        padding: 15px;
        border-left: 5px solid #667eea;
        border-radius: 5px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'username' not in st.session_state:
    st.session_state.username = None
if 'current_question' not in st.session_state:
    st.session_state.current_question = 0
if 'user_data' not in st.session_state:
    st.session_state.user_data = {}

# Authentication functions
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def load_users():
    if os.path.exists('users.json'):
        with open('users.json', 'r') as f:
            return json.load(f)
    return {}

def save_users(users):
    with open('users.json', 'w') as f:
        json.dump(users, f)

def login_page():
    st.markdown('<h1 class="main-header">🏥 QCare - Quantum Health Prediction</h1>', unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["Login", "Sign Up"])
    
    with tab1:
        st.subheader("Login to Your Account")
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")
        
        if st.button("Login", key="login_btn"):
            users = load_users()
            if username in users and users[username] == hash_password(password):
                st.session_state.logged_in = True
                st.session_state.username = username
                st.rerun()
            else:
                st.error("Invalid username or password")
    
    with tab2:
        st.subheader("Create New Account")
        new_username = st.text_input("Username", key="signup_username")
        new_password = st.text_input("Password", type="password", key="signup_password")
        confirm_password = st.text_input("Confirm Password", type="password", key="confirm_password")
        
        if st.button("Sign Up", key="signup_btn"):
            if new_password != confirm_password:
                st.error("Passwords don't match!")
            elif len(new_password) < 6:
                st.error("Password must be at least 6 characters long")
            else:
                users = load_users()
                if new_username in users:
                    st.error("Username already exists")
                else:
                    users[new_username] = hash_password(new_password)
                    save_users(users)
                    st.success("Account created successfully! Please login.")

def main_app():
    st.markdown('<h1 class="main-header">🏥 QCare - Quantum Health Prediction</h1>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.image("https://img.icons8.com/fluency/96/000000/health-graph.png", width=100)
        st.title(f"Welcome, {st.session_state.username}!")
        
        menu = st.radio("Navigation", ["🏠 Home", "📊 New Assessment", "📜 My Health Logs", "ℹ️ About"])
        
        if st.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.username = None
            st.rerun()
    
    if menu == "🏠 Home":
        show_home()
    elif menu == "📊 New Assessment":
        show_assessment()
    elif menu == "📜 My Health Logs":
        show_logs()
    elif menu == "ℹ️ About":
        show_about()

def show_home():
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="risk-card" style="background-color: #ffe6e6;">
            <h3>❤️ Heart Health</h3>
            <p>Assess your cardiovascular risk factors</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="risk-card" style="background-color: #e6f3ff;">
            <h3>🩺 Diabetes Risk</h3>
            <p>Evaluate blood sugar and metabolic health</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="risk-card" style="background-color: #f0e6ff;">
            <h3>🧬 Cancer Screening</h3>
            <p>Early detection risk assessment</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.subheader("🌟 Why Choose QCare?")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        - 🔬 **Quantum-Enhanced Predictions**: Leveraging quantum computing for advanced analysis
        - 📊 **Multi-Disease Assessment**: Comprehensive health screening
        - 💡 **Personalized Recommendations**: Tailored lifestyle advice
        - 📈 **Track Your Progress**: Monitor health trends over time
        """)
    
    with col2:
        st.markdown("""
        - 🎯 **Skip What You Don't Need**: Flexible questionnaire
        - 🧠 **AI-Powered Insights**: Machine learning predictions
        - 🔒 **Secure & Private**: Your data stays protected
        - 📱 **Easy to Use**: Simple, intuitive interface
        """)

def show_assessment():
    st.header("📊 Health Risk Assessment")
    st.write("Select the health areas you'd like to assess. You can skip any section.")
    
    # Disease selection
    st.subheader("Select Assessment Areas")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        assess_heart = st.checkbox("❤️ Heart Disease", value=True)
        assess_diabetes = st.checkbox("🩺 Diabetes", value=True)
    
    with col2:
        assess_cancer = st.checkbox("🧬 Cancer Risk", value=False)
        assess_bp = st.checkbox("🩸 Blood Pressure", value=True)
    
    with col3:
        assess_hormonal = st.checkbox("⚖️ Hormonal Balance", value=False)
    
    st.markdown("---")
    
    # Basic Information
    st.subheader("📋 Basic Information")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        age = st.number_input("Age", min_value=1, max_value=120, value=30)
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    
    with col2:
        height = st.number_input("Height (cm)", min_value=50, max_value=250, value=170)
        weight = st.number_input("Weight (kg)", min_value=20, max_value=300, value=70)
    
    with col3:
        bmi = weight / ((height/100) ** 2)
        st.metric("BMI", f"{bmi:.1f}")
        if bmi < 18.5:
            st.caption("Underweight")
        elif bmi < 25:
            st.caption("Normal")
        elif bmi < 30:
            st.caption("Overweight")
        else:
            st.caption("Obese")
    
    # Heart Disease Assessment
    if assess_heart:
        st.markdown("---")
        st.subheader("❤️ Heart Disease Assessment")
        
        col1, col2 = st.columns(2)
        with col1:
            chest_pain = st.selectbox("Chest Pain", ["None", "Mild", "Moderate", "Severe"])
            if chest_pain != "None":
                show_fact("💡 Chest pain can indicate various heart conditions. Always consult a doctor for persistent chest pain.")
            
            shortness_breath = st.selectbox("Shortness of Breath", ["Never", "Occasionally", "Frequently", "Always"])
            heart_rate = st.number_input("Resting Heart Rate (bpm)", min_value=40, max_value=200, value=70)
        
        with col2:
            family_history_heart = st.selectbox("Family History of Heart Disease", ["No", "Yes"])
            if family_history_heart == "Yes":
                show_fact("🧬 Family history increases heart disease risk by 40-60%. Regular checkups are crucial!")
            
            smoking = st.selectbox("Smoking Status", ["Never", "Former", "Current"])
            exercise_frequency = st.selectbox("Exercise Frequency", ["Never", "1-2 times/week", "3-4 times/week", "5+ times/week"])
    
    # Diabetes Assessment
    if assess_diabetes:
        st.markdown("---")
        st.subheader("🩺 Diabetes Risk Assessment")
        
        col1, col2 = st.columns(2)
        with col1:
            frequent_urination = st.selectbox("Frequent Urination", ["No", "Yes"])
            excessive_thirst = st.selectbox("Excessive Thirst", ["No", "Yes"])
            if excessive_thirst == "Yes":
                show_fact("💧 Excessive thirst (polydipsia) is a classic diabetes symptom. Your body tries to flush out excess sugar through urine.")
            
            unexplained_weight_loss = st.selectbox("Unexplained Weight Loss", ["No", "Yes"])
        
        with col2:
            family_history_diabetes = st.selectbox("Family History of Diabetes", ["No", "Yes"])
            if family_history_diabetes == "Yes":
                show_fact("👨‍👩‍👧 Having a parent with type 2 diabetes increases your risk by 40%!")
            
            fatigue = st.selectbox("Chronic Fatigue", ["No", "Yes"])
            blurred_vision = st.selectbox("Blurred Vision", ["No", "Yes"])
    
    # Cancer Risk Assessment
    if assess_cancer:
        st.markdown("---")
        st.subheader("🧬 Cancer Risk Assessment")
        
        col1, col2 = st.columns(2)
        with col1:
            family_history_cancer = st.selectbox("Family History of Cancer", ["No", "Yes"])
            if family_history_cancer == "Yes":
                show_fact("🧬 5-10% of cancers are hereditary. Genetic counseling can help assess your risk.")
            
            tobacco_use = st.selectbox("Tobacco Use", ["Never", "Former", "Current"])
            alcohol_consumption = st.selectbox("Alcohol Consumption", ["None", "Moderate", "Heavy"])
        
        with col2:
            unexplained_lumps = st.selectbox("Unexplained Lumps", ["No", "Yes"])
            persistent_cough = st.selectbox("Persistent Cough (>3 weeks)", ["No", "Yes"])
            unexplained_bleeding = st.selectbox("Unexplained Bleeding", ["No", "Yes"])
    
    # Blood Pressure Assessment
    if assess_bp:
        st.markdown("---")
        st.subheader("🩸 Blood Pressure Assessment")
        
        col1, col2 = st.columns(2)
        with col1:
            systolic_bp = st.number_input("Systolic BP (mmHg)", min_value=70, max_value=200, value=120)
            diastolic_bp = st.number_input("Diastolic BP (mmHg)", min_value=40, max_value=130, value=80)
            
            if systolic_bp > 140 or diastolic_bp > 90:
                show_fact("⚠️ Blood pressure above 140/90 is considered hypertension. Consult your doctor!")
        
        with col2:
            headaches = st.selectbox("Frequent Headaches", ["No", "Yes"])
            dizziness = st.selectbox("Dizziness", ["No", "Yes"])
            salt_intake = st.selectbox("Salt Intake", ["Low", "Moderate", "High"])
            if salt_intake == "High":
                show_fact("🧂 High salt intake can raise blood pressure. Aim for less than 2,300mg sodium per day!")
    
    # Hormonal Imbalance Assessment
    if assess_hormonal:
        st.markdown("---")
        st.subheader("⚖️ Hormonal Balance Assessment")
        
        col1, col2 = st.columns(2)
        with col1:
            irregular_periods = st.selectbox("Irregular Menstrual Cycles (if applicable)", ["N/A", "No", "Yes"])
            mood_swings = st.selectbox("Mood Swings", ["Rarely", "Sometimes", "Frequently"])
            sleep_issues = st.selectbox("Sleep Issues", ["No", "Yes"])
        
        with col2:
            hair_loss = st.selectbox("Unusual Hair Loss", ["No", "Yes"])
            if hair_loss == "Yes":
                show_fact("💇 Hair loss can indicate thyroid issues, stress, or hormonal imbalances.")
            
            skin_changes = st.selectbox("Skin Changes (acne, dryness)", ["No", "Yes"])
            energy_levels = st.selectbox("Energy Levels", ["Normal", "Low", "Very Low"])
    
    # Submit Assessment
    st.markdown("---")
    if st.button("🔍 Analyze My Health", type="primary", use_container_width=True):
        with st.spinner("🧬 Running Quantum-Enhanced Analysis..."):
            results = {}
            
            # Collect all data
            user_data = {
                'age': age,
                'gender': gender,
                'height': height,
                'weight': weight,
                'bmi': bmi,
                'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            # Heart Disease Prediction
            if assess_heart:
                heart_risk, heart_score = predict_heart_disease(
                    age, bmi, 
                    1 if chest_pain in ["Moderate", "Severe"] else 0,
                    1 if shortness_breath in ["Frequently", "Always"] else 0,
                    heart_rate,
                    1 if family_history_heart == "Yes" else 0,
                    1 if smoking == "Current" else 0
                )
                results['heart'] = {'risk': heart_risk, 'score': heart_score}
                user_data['heart_risk'] = heart_risk
            
            # Diabetes Prediction
            if assess_diabetes:
                diabetes_risk, diabetes_score = predict_diabetes(
                    age, bmi,
                    1 if frequent_urination == "Yes" else 0,
                    1 if excessive_thirst == "Yes" else 0,
                    1 if family_history_diabetes == "Yes" else 0,
                    1 if fatigue == "Yes" else 0
                )
                results['diabetes'] = {'risk': diabetes_risk, 'score': diabetes_score}
                user_data['diabetes_risk'] = diabetes_risk
            
            # Cancer Risk Prediction
            if assess_cancer:
                cancer_risk, cancer_score = predict_cancer(
                    age,
                    1 if family_history_cancer == "Yes" else 0,
                    1 if tobacco_use == "Current" else 0,
                    1 if alcohol_consumption == "Heavy" else 0
                )
                results['cancer'] = {'risk': cancer_risk, 'score': cancer_score}
                user_data['cancer_risk'] = cancer_risk
            
            # Blood Pressure Assessment
            if assess_bp:
                bp_risk, bp_score = predict_blood_pressure(
                    systolic_bp, diastolic_bp, age, bmi,
                    1 if salt_intake == "High" else 0
                )
                results['blood_pressure'] = {'risk': bp_risk, 'score': bp_score}
                user_data['bp_risk'] = bp_risk
            
            # Hormonal Imbalance
            if assess_hormonal:
                hormonal_risk, hormonal_score = predict_hormonal_imbalance(
                    age, gender,
                    1 if irregular_periods == "Yes" else 0,
                    1 if mood_swings == "Frequently" else 0,
                    1 if sleep_issues == "Yes" else 0
                )
                results['hormonal'] = {'risk': hormonal_risk, 'score': hormonal_score}
                user_data['hormonal_risk'] = hormonal_risk
            
            # Save log
            save_user_log(st.session_state.username, user_data)
            
            # Display Results
            display_results(results, user_data)

def show_fact(fact_text):
    st.markdown(f"""
    <div class="fact-popup">
        {fact_text}
    </div>
    """, unsafe_allow_html=True)

def display_results(results, user_data):
    st.markdown("---")
    st.header("📊 Your Health Analysis Results")
    
    # Create visualization
    categories = []
    scores = []
    colors = []
    
    for key, value in results.items():
        categories.append(key.replace('_', ' ').title())
        scores.append(value['score'] * 100)
        
        if value['risk'] == 'Low':
            colors.append('#28a745')
        elif value['risk'] == 'Medium':
            colors.append('#ffc107')
        else:
            colors.append('#dc3545')
    
    # Radar Chart
    fig = go.Figure(data=go.Scatterpolar(
        r=scores,
        theta=categories,
        fill='toself',
        line=dict(color='#667eea', width=2),
        fillcolor='rgba(102, 126, 234, 0.3)'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 100])
        ),
        showlegend=False,
        title="Health Risk Profile",
        height=500
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Individual Results
    st.subheader("Detailed Analysis")
    
    for key, value in results.items():
        col1, col2 = st.columns([2, 3])
        
        with col1:
            risk_color = '#28a745' if value['risk'] == 'Low' else '#ffc107' if value['risk'] == 'Medium' else '#dc3545'
            
            st.markdown(f"""
            <div class="risk-card" style="background-color: {risk_color}20; border-left: 5px solid {risk_color};">
                <h3>{key.replace('_', ' ').title()}</h3>
                <h2 style="color: {risk_color};">{value['risk']} Risk</h2>
                <p>Risk Score: {value['score']*100:.1f}%</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            recommendations = get_recommendations(key, value['risk'], user_data)
            st.markdown("**Recommendations:**")
            for rec in recommendations:
                st.markdown(f"<div class='recommendation-box'>✓ {rec}</div>", unsafe_allow_html=True)
    
    # Overall Health Score
    avg_score = sum(scores) / len(scores)
    st.markdown("---")
    st.subheader("Overall Health Score")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=100 - avg_score,
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "Health Score"},
            gauge={
                'axis': {'range': [None, 100]},
                'bar': {'color': "#667eea"},
                'steps': [
                    {'range': [0, 33], 'color': "#ffcccc"},
                    {'range': [33, 66], 'color': "#fff4cc"},
                    {'range': [66, 100], 'color': "#ccffcc"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 90
                }
            }
        ))
        
        fig_gauge.update_layout(height=300)
        st.plotly_chart(fig_gauge, use_container_width=True)

def show_logs():
    st.header("📜 My Health History")
    
    logs = load_user_logs(st.session_state.username)
    
    if not logs:
        st.info("No health assessments yet. Take your first assessment to start tracking your health!")
        return
    
    # Convert to DataFrame
    df = pd.DataFrame(logs)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df = df.sort_values('timestamp', ascending=False)
    
    # Display summary
    st.subheader("Assessment History")
    st.dataframe(df, use_container_width=True)
    
    # Trend Analysis
    if len(df) > 1:
        st.subheader("Health Trends")
        
        # BMI Trend
        if 'bmi' in df.columns:
            fig_bmi = px.line(df, x='timestamp', y='bmi', title='BMI Trend', markers=True)
            fig_bmi.update_layout(xaxis_title="Date", yaxis_title="BMI")
            st.plotly_chart(fig_bmi, use_container_width=True)
        
        # Risk Trends
        risk_columns = [col for col in df.columns if '_risk' in col]
        if risk_columns:
            st.write("Risk Level Changes Over Time")
            for col in risk_columns:
                st.write(f"**{col.replace('_risk', '').title()}**: {df[col].iloc[0]}")

def show_about():
    st.header("ℹ️ About QCare")
    
    st.markdown("""
    ### Quantum-Enhanced Health Prediction System
    
    QCare combines cutting-edge quantum computing with machine learning to provide 
    comprehensive health risk assessments across multiple disease categories.
    
    #### 🔬 Technology Stack
    - **Quantum Computing**: PennyLane quantum circuits for enhanced pattern recognition
    - **Machine Learning**: Random Forest and ensemble methods for accurate predictions
    - **Visualization**: Plotly for interactive, beautiful charts
    - **Data Security**: Encrypted password storage and secure session management
    
    #### 🎯 Assessment Areas
    1. **Heart Disease**: Cardiovascular risk factors and symptoms
    2. **Diabetes**: Blood sugar and metabolic health indicators
    3. **Cancer**: Early detection risk factors
    4. **Blood Pressure**: Hypertension assessment
    5. **Hormonal Balance**: Endocrine system health
    
    #### ⚠️ Important Disclaimer
    This tool is for educational and informational purposes only. It does NOT replace 
    professional medical advice, diagnosis, or treatment. Always consult qualified 
    healthcare providers for medical concerns.
    
    #### 📞 Emergency
    If you're experiencing a medical emergency, call your local emergency number immediately.
    
    ---
    
    **Version**: 2.0.0  
    **Powered by**: Quantum Computing & AI
    """)

# Main execution
if __name__ == "__main__":
    if not st.session_state.logged_in:
        login_page()
    else:
        main_app()

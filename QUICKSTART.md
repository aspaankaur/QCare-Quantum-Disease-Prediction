# 🚀 Quick Start Guide

## Installation & Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Generate Training Data (Optional)
Run this to create comprehensive dummy datasets:
```bash
python generate_data.py
```

### Step 3: Launch the Application
```bash
streamlit run app.py
```

### Step 4: Access the App
Open your browser and go to: **http://localhost:8501**

## First Time Usage

### 1. Create an Account
- Click on the **Sign Up** tab
- Enter a username and password (minimum 6 characters)
- Click **Sign Up**

### 2. Login
- Enter your credentials
- Click **Login**

### 3. Take Your First Assessment
- Click **📊 New Assessment** in the sidebar
- Select which health areas you want to assess
- Fill in your basic information (age, gender, height, weight)
- Answer questions for each selected health area
- Read the educational pop-ups that appear
- Click **🔍 Analyze My Health**

### 4. View Your Results
- See your health risk profile in a beautiful radar chart
- Review individual risk assessments for each category
- Read personalized recommendations
- Check your overall health score

### 5. Track Your Progress
- Click **📜 My Health Logs** to see your assessment history
- View trends over time
- Monitor changes in your health metrics

## Features Overview

### 🎯 Assessment Areas
- **Heart Disease**: Chest pain, shortness of breath, heart rate, family history
- **Diabetes**: Frequent urination, thirst, fatigue, family history
- **Cancer Risk**: Family history, tobacco use, alcohol consumption
- **Blood Pressure**: Systolic/diastolic readings, salt intake
- **Hormonal Balance**: Irregular periods, mood swings, sleep issues

### 💡 Educational Pop-ups
As you answer questions, you'll see interesting health facts like:
- "💓 Your heart beats about 100,000 times per day!"
- "🧬 Family history increases heart disease risk by 40-60%"
- "💧 Excessive thirst is a classic diabetes symptom"

### 📊 Visualizations
- **Radar Chart**: Multi-dimensional health profile
- **Gauge Chart**: Overall health score (0-100)
- **Risk Cards**: Color-coded (green/yellow/red)
- **Trend Charts**: Track BMI and risk levels over time

### 🎨 Personalized Recommendations
Based on your risk level, you'll receive:
- **High Risk**: Immediate medical consultation advice
- **Medium Risk**: Lifestyle modification suggestions
- **Low Risk**: Maintenance and prevention tips

## Tips for Best Results

1. **Be Honest**: Accurate answers lead to better predictions
2. **Skip What Doesn't Apply**: Use checkboxes to skip irrelevant sections
3. **Regular Assessments**: Take assessments periodically to track trends
4. **Read the Facts**: Educational pop-ups provide valuable health information
5. **Follow Recommendations**: Act on the personalized advice provided

## Troubleshooting

### App won't start?
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version (3.8+ recommended)

### Can't login?
- Make sure you've created an account first
- Password is case-sensitive
- Try signing up with a new username

### No data in logs?
- Take at least one assessment first
- Logs are saved automatically after each assessment

### Visualizations not showing?
- Make sure plotly is installed: `pip install plotly`
- Try refreshing the page

## Sample Test Account

For testing purposes, you can create:
- **Username**: testuser
- **Password**: test123

## Need Help?

- Check the **ℹ️ About** section in the app
- Read the full README.md
- Review the code documentation

## Important Reminder

⚠️ **This is NOT a medical diagnostic tool!**
- Always consult healthcare professionals
- Use for educational purposes only
- In emergencies, call your local emergency number

---

**Enjoy exploring your health with QCare! 🏥✨**

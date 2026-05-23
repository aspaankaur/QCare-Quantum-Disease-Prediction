# 🏥 QCare - Quantum-Enhanced Health Prediction System

A comprehensive, AI-powered health risk assessment platform that combines quantum computing with machine learning to predict multiple disease risks and provide personalized health recommendations.

## ✨ Features

### 🔐 User Authentication
- Secure login and registration system
- Password encryption using SHA-256
- Personalized user profiles

### 📊 Multi-Disease Assessment
Assess your risk for multiple health conditions:
- ❤️ **Heart Disease** - Cardiovascular risk factors
- 🩺 **Diabetes** - Blood sugar and metabolic health
- 🧬 **Cancer Risk** - Early detection screening
- 🩸 **Blood Pressure** - Hypertension assessment
- ⚖️ **Hormonal Balance** - Endocrine system health

### 🎯 Smart Questionnaire
- **Flexible Assessment**: Choose which health areas to evaluate
- **Skip Options**: Skip sections that don't apply to you
- **Educational Pop-ups**: Learn health facts as you answer questions
- **Categorized Questions**: Questions organized by disease type

### 🧬 Quantum-Enhanced Predictions
- Leverages PennyLane quantum circuits for advanced pattern recognition
- Combines quantum computing with Random Forest machine learning
- More accurate risk predictions through hybrid quantum-classical approach

### 📈 Beautiful Visualizations
- **Radar Charts**: Multi-dimensional health risk profile
- **Gauge Charts**: Overall health score visualization
- **Risk Cards**: Color-coded risk levels (Low/Medium/High)
- **Trend Analysis**: Track health metrics over time

### 💡 Personalized Recommendations
- Tailored lifestyle advice based on your risk profile
- Immediate action items for high-risk conditions
- Preventive measures for medium-risk areas
- Maintenance tips for low-risk categories

### 📜 Health History Tracking
- Save all your health assessments
- View historical data and trends
- Track BMI changes over time
- Monitor risk level progression

## 🚀 Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/QCare-Quantum-Disease-Prediction.git
cd QCare-Quantum-Disease-Prediction
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
streamlit run app.py
```

4. **Access the app**
Open your browser and navigate to `http://localhost:8501`

## 📁 Project Structure

```
QCare-Quantum-Disease-Prediction/
│
├── app.py                  # Main Streamlit application
├── model.py                # ML models for disease prediction
├── quantum.py              # Quantum circuit implementation
├── utils.py                # Helper functions and recommendations
├── requirements.txt        # Python dependencies
│
├── data/                   # Training datasets
│   ├── heart_disease_data.csv
│   ├── diabetes_data.csv
│   ├── cancer_data.csv
│   ├── blood_pressure_data.csv
│   └── hormonal_data.csv
│
├── user_logs/             # User health assessment logs (auto-generated)
└── users.json             # User credentials (auto-generated)
```

## 🔬 Technology Stack

- **Frontend**: Streamlit
- **Machine Learning**: scikit-learn (Random Forest Classifier)
- **Quantum Computing**: PennyLane
- **Data Visualization**: Plotly
- **Data Processing**: Pandas, NumPy

## 📊 How It Works

1. **User Registration/Login**: Secure authentication system
2. **Health Assessment**: Answer questions about your health
3. **Data Processing**: Input data is processed through ML models
4. **Quantum Enhancement**: Quantum circuits analyze symptom patterns
5. **Risk Calculation**: Hybrid quantum-classical prediction
6. **Visualization**: Results displayed in interactive charts
7. **Recommendations**: Personalized health advice generated
8. **History Tracking**: Assessment saved for future reference

## 🎨 UI Features

- **Gradient Headers**: Beautiful color gradients
- **Fact Pop-ups**: Educational health facts with gradient backgrounds
- **Risk Cards**: Color-coded cards (green/yellow/red) for risk levels
- **Recommendation Boxes**: Styled boxes with actionable advice
- **Responsive Design**: Works on desktop and mobile devices

## ⚠️ Important Disclaimer

**This application is for educational and informational purposes only.**

- NOT a substitute for professional medical advice
- NOT a diagnostic tool
- Always consult qualified healthcare providers
- In case of emergency, call your local emergency number

## 🔒 Privacy & Security

- Passwords are hashed using SHA-256
- User data stored locally
- No data transmitted to external servers
- Session-based authentication

## 📈 Future Enhancements

- [ ] Integration with wearable devices
- [ ] More disease categories
- [ ] Advanced quantum algorithms
- [ ] Mobile app version
- [ ] Multi-language support
- [ ] Export health reports as PDF
- [ ] Integration with healthcare providers

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Created with ❤️ using Quantum Computing and AI

## 🙏 Acknowledgments

- PennyLane for quantum computing framework
- Streamlit for the amazing web framework
- scikit-learn for machine learning tools
- Plotly for beautiful visualizations

---

**Remember**: Your health is your wealth. Stay informed, stay healthy! 🌟

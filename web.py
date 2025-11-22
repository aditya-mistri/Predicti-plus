import os
import pickle #pre trained model loading
import streamlit as st #web app
from streamlit_option_menu import option_menu
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import pandas as pd
from fpdf import FPDF
import io
from datetime import datetime


st.set_page_config(
    page_title='PredictiMed - Intelligent Health Monitoring', 
    layout='wide', 
    page_icon='🏥',
    initial_sidebar_state='collapsed'
)

# Dark Theme Medical Dashboard with Top Navigation
st.markdown("""
<style>
    /* Global Dark Theme */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        color: #e0e0e0;
    }
    
    /* Hide Sidebar Completely */
    [data-testid="stSidebar"] {
        display: none;
    }
    
    /* Top Navigation Bar */
    .top-nav {
        background: linear-gradient(90deg, #1a1a2e 0%, #16213e 100%);
        padding: 20px 40px;
        border-radius: 15px;
        margin-bottom: 30px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .brand-title {
        font-size: 2.2rem;
        font-weight: 700;
        background: linear-gradient(120deg, #00d4ff 0%, #ff00ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-family: 'Poppins', sans-serif;
        margin: 0;
        text-align: center;
    }
    
    .brand-subtitle {
        font-size: 0.9rem;
        color: #9ca3af;
        text-align: center;
        margin-top: 5px;
        font-family: 'Poppins', sans-serif;
    }
    
    /* Tab Navigation Cards */
    .nav-card {
        background: linear-gradient(135deg, #1e3a8a 0%, #312e81 100%);
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        cursor: pointer;
        transition: all 0.3s ease;
        border: 2px solid transparent;
        margin: 10px 0;
        font-family: 'Poppins', sans-serif;
    }
    
    .nav-card:hover {
        background: linear-gradient(135deg, #2563eb 0%, #4f46e5 100%);
        transform: translateY(-3px);
        border-color: #00d4ff;
        box-shadow: 0 8px 25px rgba(0, 212, 255, 0.3);
    }
    
    .nav-card.active {
        background: linear-gradient(135deg, #00d4ff 0%, #0891b2 100%);
        border-color: #00d4ff;
        box-shadow: 0 8px 25px rgba(0, 212, 255, 0.4);
    }
    
    /* Main Header */
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(120deg, #00d4ff 0%, #ff00ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 1rem;
        font-family: 'Poppins', sans-serif;
        letter-spacing: -0.5px;
    }
    
    .sub-header {
        font-size: 1.2rem;
        color: #9ca3af;
        text-align: center;
        margin-bottom: 1.5rem;
        font-weight: 300;
        font-family: 'Poppins', sans-serif;
    }
    
    /* Info Banner - Dark */
    .info-banner {
        background: linear-gradient(135deg, #1e3a8a 0%, #312e81 100%);
        color: #e0e0e0;
        padding: 18px;
        border-radius: 12px;
        text-align: center;
        margin-bottom: 25px;
        border: 1px solid rgba(0, 212, 255, 0.3);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
        font-family: 'Poppins', sans-serif;
    }
    
    /* Risk Score Cards - Dark Theme */
    .risk-box {
        padding: 25px;
        border-radius: 16px;
        margin: 15px 0;
        text-align: center;
        font-size: 1.6rem;
        font-weight: 700;
        box-shadow: 0 10px 30px rgba(0,0,0,0.5);
        transition: transform 0.3s ease;
        font-family: 'Poppins', sans-serif;
        border: 2px solid rgba(255, 255, 255, 0.1);
    }
    
    .risk-box:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow: 0 15px 40px rgba(0,0,0,0.6);
    }
    
    .low-risk {
        background: linear-gradient(135deg, #065f46 0%, #047857 100%);
        color: #d1fae5;
        border-color: #10b981;
    }
    
    .medium-risk {
        background: linear-gradient(135deg, #92400e 0%, #b45309 100%);
        color: #fef3c7;
        border-color: #f59e0b;
    }
    
    .high-risk {
        background: linear-gradient(135deg, #991b1b 0%, #b91c1c 100%);
        color: #fee2e2;
        border-color: #ef4444;
    }
    
    /* Recommendation Cards - Dark */
    .recommendation-box {
        background: rgba(30, 58, 138, 0.4);
        backdrop-filter: blur(10px);
        padding: 18px;
        border-radius: 12px;
        border-left: 5px solid #00d4ff;
        margin: 12px 0;
        color: #e0e0e0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        font-family: 'Poppins', sans-serif;
        transition: all 0.3s ease;
    }
    
    .recommendation-box:hover {
        transform: translateX(8px);
        border-left-color: #ff00ff;
        background: rgba(30, 58, 138, 0.6);
        box-shadow: 0 6px 20px rgba(0, 212, 255, 0.2);
    }
    
    /* Form Styling - Dark */
    .stForm {
        background: rgba(26, 26, 46, 0.6);
        backdrop-filter: blur(10px);
        padding: 25px;
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    }
    
    /* Input Fields - Dark */
    .stNumberInput input, .stTextInput input, .stSelectbox select {
        background-color: #1a1a2e !important;
        color: #e0e0e0 !important;
        border: 1px solid rgba(0, 212, 255, 0.3) !important;
        border-radius: 8px !important;
    }
    
    /* Button Styling - Dark */
    .stButton>button {
        background: linear-gradient(135deg, #00d4ff 0%, #0891b2 100%) !important;
        color: #0f0c29 !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 12px 30px !important;
        font-size: 1.1rem !important;
        font-weight: 700 !important;
        box-shadow: 0 5px 20px rgba(0, 212, 255, 0.4) !important;
        transition: all 0.3s ease !important;
        font-family: 'Poppins', sans-serif !important;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 30px rgba(0, 212, 255, 0.6) !important;
        background: linear-gradient(135deg, #0ea5e9 0%, #06b6d4 100%) !important;
    }
    
    /* Section Headers - Dark */
    h3 {
        color: #00d4ff !important;
        font-family: 'Poppins', sans-serif !important;
        font-weight: 600 !important;
        margin-top: 20px !important;
    }
    
    /* Metric Cards - Dark */
    [data-testid="metric-container"] {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        border-radius: 12px;
        padding: 15px;
        border: 1px solid rgba(0, 212, 255, 0.2);
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
    }
    
    [data-testid="metric-container"] label {
        color: #9ca3af !important;
    }
    
    [data-testid="metric-container"] [data-testid="stMetricValue"] {
        color: #00d4ff !important;
    }
    
    /* Radio Buttons - Dark */
    .stRadio > label {
        color: #e0e0e0 !important;
    }
    
    /* Labels - Dark */
    label {
        color: #9ca3af !important;
        font-family: 'Poppins', sans-serif !important;
    }
</style>
""", unsafe_allow_html=True)

model_path = os.path.join(os.getcwd(), "saved-models", "diabetes_model.sav")
diabetes_model = pickle.load(open(model_path, 'rb'))
model_path = os.path.join(os.getcwd(), "saved-models", "parkinsons_model.sav")
parkinsons_model = pickle.load(open(model_path, 'rb'))

model_path = os.path.join(os.getcwd(), "saved-models", "hearts_model.sav")
hearts_model = pickle.load(open(model_path, 'rb'))

# Load original datasets for visualization
data_dir = os.path.join(os.getcwd(), "datasets")
try:
    diabetes_df = pd.read_csv(os.path.join(data_dir, "diabetes.csv"))
except Exception:
    diabetes_df = None
try:
    heart_df = pd.read_csv(os.path.join(data_dir, "heart.csv"))
except Exception:
    heart_df = None
try:
    parkinsons_df = pd.read_csv(os.path.join(data_dir, "parkinsons.csv"))
except Exception:
    parkinsons_df = None


def generate_pdf(title: str, inputs: dict, risk_text: str, recommendations: list) -> bytes:
    """Generate a simple PDF report and return bytes."""
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, title, ln=True, align='C')
    pdf.set_font("Arial", size=10)
    pdf.ln(4)
    pdf.cell(0, 8, f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True)
    pdf.ln(6)
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 8, "Input Parameters:", ln=True)
    pdf.set_font("Arial", size=10)
    for k, v in inputs.items():
        pdf.cell(0, 7, f"- {k}: {v}", ln=True)
    pdf.ln(4)
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 8, f"Risk: {risk_text}", ln=True)
    pdf.ln(4)
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 8, "Recommendations:", ln=True)
    pdf.set_font("Arial", size=10)
    for r in recommendations:
        # wrap long lines
        pdf.multi_cell(0, 6, f"- {r}")
    bio = io.BytesIO()
    pdf.output(bio)
    return bio.getvalue()

# Top Navigation Bar
st.markdown("""
<div class="top-nav">
    <h1 class="brand-title">🏥 PredictiMed</h1>
    <p class="brand-subtitle">Intelligent Health Monitoring</p>
</div>
""", unsafe_allow_html=True)

# Horizontal Tab Navigation
st.markdown("### 🎯 Select Analysis Module")
col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("🩸 Diabetes Analysis", use_container_width=True, key="btn_diabetes"):
        st.session_state['selected_module'] = 'diabetes'
with col2:
    if st.button("❤️ Heart Disease", use_container_width=True, key="btn_heart"):
        st.session_state['selected_module'] = 'heart'
with col3:
    if st.button("🧠 Parkinson's", use_container_width=True, key="btn_parkinsons"):
        st.session_state['selected_module'] = 'parkinsons'
with col4:
    if st.button("🌍 Outbreak Monitor", use_container_width=True, key="btn_outbreak"):
        st.session_state['selected_module'] = 'outbreak'

# Initialize session state
if 'selected_module' not in st.session_state:
    st.session_state['selected_module'] = 'diabetes'

selected_module = st.session_state['selected_module']


#diabetes
def diabetes_prediction():
    st.markdown('<p class="main-header">🩸 Diabetes Risk Assessment</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Advanced AI-Powered Diabetes Screening</p>', unsafe_allow_html=True)
    st.markdown('<div class="info-banner">📊 Enter your health parameters for comprehensive diabetes risk analysis</div>', unsafe_allow_html=True)
    with st.form("diabetes_form"):
        col1,col2 = st.columns(2)
        with col1:
            Pregnancies = st.number_input("Number of Pregnancies (Normal: 0-10)", min_value=0, step=1)
            BloodPressure = st.number_input("Blood Pressure (Normal: 80-120 mmHg)", min_value=0.0)
            Insulin = st.number_input("Insulin Level (Normal: 15-276 µU/mL)", min_value=0.0)
            DiabetesPedigreeFunction = st.number_input("Diabetes Pedigree Function (Normal: 0.0-2.5)", min_value=0.0)
        with col2:
            Glucose = st.number_input("Glucose Level (Normal: 70-140 mg/dL)", min_value=0.0)
            SkinThickness = st.number_input("Skin Thickness (Normal: 10-50 mm)", min_value=0.0)
            BMI = st.number_input("Body Mass Index (BMI, Normal: 18.5-24.9)", min_value=0.0)
            Age = st.number_input("Age (Normal: 1-100 years)", min_value=1, step=1)

        submitted = st.form_submit_button("🔍 Analyze Diabetes Risk", use_container_width=True)
        if submitted:
            with st.spinner("🧬 Analyzing your health data..."):
                user_input = [Pregnancies,Glucose,BloodPressure,SkinThickness,Insulin,BMI,DiabetesPedigreeFunction,Age]
                
                # Get probability prediction
                diab_prediction = diabetes_model.predict([user_input])
                try:
                    diab_proba = diabetes_model.predict_proba([user_input])[0]
                    risk_percentage = diab_proba[1] * 100  # Probability of diabetes
                except:
                    # If model doesn't support predict_proba, use binary output
                    risk_percentage = 85.0 if diab_prediction[0] == 1 else 15.0
                
                # Display results
                st.markdown("---")
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    # Risk gauge chart
                    fig = go.Figure(go.Indicator(
                        mode = "gauge+number+delta",
                        value = risk_percentage,
                        domain = {'x': [0, 1], 'y': [0, 1]},
                        title = {'text': "Diabetes Risk Score", 'font': {'size': 24}},
                        delta = {'reference': 50, 'increasing': {'color': "red"}},
                        gauge = {
                            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
                            'bar': {'color': "darkblue"},
                            'bgcolor': "white",
                            'borderwidth': 2,
                            'bordercolor': "gray",
                            'steps': [
                                {'range': [0, 30], 'color': '#d4edda'},
                                {'range': [30, 70], 'color': '#fff3cd'},
                                {'range': [70, 100], 'color': '#f8d7da'}],
                            'threshold': {
                                'line': {'color': "red", 'width': 4},
                                'thickness': 0.75,
                                'value': 70}}))
                    
                    fig.update_layout(height=300, margin=dict(l=20, r=20, t=50, b=20))
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    # Risk level determination
                    if risk_percentage < 30:
                        risk_level = "LOW RISK"
                        risk_class = "low-risk"
                        emoji = "✅"
                        message = "Your diabetes risk is low. Keep maintaining a healthy lifestyle!"
                    elif risk_percentage < 70:
                        risk_level = "MODERATE RISK"
                        risk_class = "medium-risk"
                        emoji = "⚠️"
                        message = "You have moderate diabetes risk. Consider lifestyle modifications."
                    else:
                        risk_level = "HIGH RISK"
                        risk_class = "high-risk"
                        emoji = "�"
                        message = "High diabetes risk detected. Please consult a healthcare provider."
                    
                    st.markdown(f'<div class="risk-box {risk_class}">{emoji} {risk_level}<br>{risk_percentage:.1f}%</div>', unsafe_allow_html=True)
                    st.info(message)
                
                # Dataset Comparison Visualization
                if diabetes_df is not None:
                    st.markdown("---")
                    st.markdown("### 📊 Input vs Population Distribution")
                    vcol1, vcol2 = st.columns(2)
                    with vcol1:
                        fig_g = px.histogram(diabetes_df, x='Glucose', nbins=30, title='Glucose Distribution')
                        fig_g.add_vline(x=Glucose, line_dash="dash", line_color="red", annotation_text="Your Value")
                        st.plotly_chart(fig_g, use_container_width=True)
                    with vcol2:
                        fig_b = px.histogram(diabetes_df, x='BMI', nbins=30, title='BMI Distribution')
                        fig_b.add_vline(x=BMI, line_dash="dash", line_color="red", annotation_text="Your Value")
                        st.plotly_chart(fig_b, use_container_width=True)
                
                # Personalized Recommendations
                st.markdown("---")
                st.markdown("### 💡 AI-Generated Health Insights")
                recommendations = []
                
                if Glucose > 140:
                    recommendations.append("🔴 **High Glucose Alert**: Your glucose level is elevated. Monitor blood sugar regularly and reduce sugar intake.")
                if BMI > 25:
                    recommendations.append("🟡 **Weight Management**: BMI is above normal range. Consider a balanced diet and regular exercise.")
                if BloodPressure > 120:
                    recommendations.append("🔴 **Blood Pressure**: Elevated blood pressure detected. Reduce sodium intake and manage stress.")
                if Age > 45:
                    recommendations.append("� **Age Factor**: Get regular health check-ups as diabetes risk increases with age.")
                if DiabetesPedigreeFunction > 0.5:
                    recommendations.append("🔴 **Family History**: Strong family history of diabetes. Regular screening recommended.")
                
                if not recommendations:
                    recommendations.append("✅ **Good Health Status**: Most parameters are within normal range. Continue healthy habits!")
                    recommendations.append("💪 **Preventive Care**: Regular exercise (30 min/day) and balanced diet recommended.")
                
                for rec in recommendations:
                    st.markdown(f'<div class="recommendation-box">{rec}</div>', unsafe_allow_html=True)

                # Prepare PDF report
                report_inputs = {
                    "Age": age,
                    "Sex": sex,
                    "ChestPainType": cp,
                    "RestingBP": trestbps,
                    "Cholesterol": chol,
                    "FastingBS": fbs,
                    "RestECG": restecg,
                    "MaxHR": thalach,
                    "ExerciseAngina": exang,
                    "Oldpeak": oldpeak,
                    "Slope": slope,
                    "CA": ca,
                    "Thal": thal
                }
                pdf_bytes = generate_pdf("PredictiMed - Heart Report", report_inputs, f"{risk_percentage:.1f}%", recommendations)
                st.download_button("📄 Download PDF Report", data=pdf_bytes, file_name=f"PredictiMed_Heart_{datetime.now().strftime('%Y%m%d')}.pdf", mime='application/pdf')

                # Prepare PDF report
                report_inputs = {
                    "Pregnancies": Pregnancies,
                    "Glucose": Glucose,
                    "BloodPressure": BloodPressure,
                    "SkinThickness": SkinThickness,
                    "Insulin": Insulin,
                    "BMI": BMI,
                    "DiabetesPedigreeFunction": DiabetesPedigreeFunction,
                    "Age": Age
                }
                pdf_bytes = generate_pdf("PredictiMed - Diabetes Report", report_inputs, f"{risk_percentage:.1f}%", recommendations)
                st.download_button("📄 Download PDF Report", data=pdf_bytes, file_name=f"PredictiMed_Diabetes_{datetime.now().strftime('%Y%m%d')}.pdf", mime='application/pdf')


#hearts disease
def heart_disease_prediction():
    st.markdown('<p class="main-header">❤️ Cardiovascular Risk Assessment</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">AI-Driven Heart Disease Prediction System</p>', unsafe_allow_html=True)
    st.markdown('<div class="info-banner">💓 Comprehensive cardiovascular health evaluation using machine learning</div>', unsafe_allow_html=True)
    with st.form("heart_form"):
        col1, col2 = st.columns(2)
        with col1:
            age = st.number_input("Age (Normal: 1-100 years)", min_value=1, step=1)
            sex = st.radio("Gender (Male/Female)", ["Male", "Female"])
            cp = st.number_input("Chest Pain Type (cp, Normal: 0-3)", min_value=0, max_value=3)
            trestbps = st.number_input("Resting Blood Pressure (Normal: 80-120 mmHg)", min_value=0)
            chol = st.number_input("Cholesterol Level (Normal: <200 mg/dL)", min_value=0)
            slope = st.number_input("Slope (Normal: 0-2)")
            thal = st.number_input("Thal (Normal: 0-3)")
        with col2:
            fbs = st.radio("Fasting Blood Sugar > 120 mg/dl (Yes/No)", ["Yes", "No"])
            restecg = st.number_input("Resting ECG Results (Normal: 0-2)", min_value=0, max_value=2)
            thalach = st.number_input("Maximum Heart Rate Achieved (Normal: 60-100 bpm)", min_value=0)
            exang = st.radio("Exercise Induced Angina (Yes/No)", ["Yes", "No"])
            oldpeak = st.number_input("ST Depression (Normal: 0.0-2.0)", min_value=0.0)
            ca = st.number_input("ca (Normal: 0-4)")

        submitted = st.form_submit_button("🔍 Analyze Heart Risk", use_container_width=True)
        if submitted:
            with st.spinner("❤️ Analyzing cardiovascular health..."):
                user_input = [age, 1 if sex == "Male" else 0, cp, trestbps, chol, 1 if fbs == "Yes" else 0, restecg, thalach, 1 if exang == "Yes" else 0, oldpeak, slope, ca, thal]
                
                # Get probability prediction
                hearts_prediction = hearts_model.predict([user_input])
                try:
                    hearts_proba = hearts_model.predict_proba([user_input])[0]
                    risk_percentage = hearts_proba[1] * 100  # Probability of heart disease
                except:
                    risk_percentage = 82.0 if hearts_prediction[0] == 1 else 18.0
                
                # Display results
                st.markdown("---")
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    # Risk gauge chart
                    fig = go.Figure(go.Indicator(
                        mode = "gauge+number+delta",
                        value = risk_percentage,
                        domain = {'x': [0, 1], 'y': [0, 1]},
                        title = {'text': "Heart Disease Risk Score", 'font': {'size': 24}},
                        delta = {'reference': 50, 'increasing': {'color': "red"}},
                        gauge = {
                            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkred"},
                            'bar': {'color': "darkred"},
                            'bgcolor': "white",
                            'borderwidth': 2,
                            'bordercolor': "gray",
                            'steps': [
                                {'range': [0, 30], 'color': '#d4edda'},
                                {'range': [30, 70], 'color': '#fff3cd'},
                                {'range': [70, 100], 'color': '#f8d7da'}],
                            'threshold': {
                                'line': {'color': "red", 'width': 4},
                                'thickness': 0.75,
                                'value': 70}}))
                    
                    fig.update_layout(height=300, margin=dict(l=20, r=20, t=50, b=20))
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    # Risk level determination
                    if risk_percentage < 30:
                        risk_level = "LOW RISK"
                        risk_class = "low-risk"
                        emoji = "✅"
                        message = "Your cardiovascular risk is low. Maintain your heart-healthy habits!"
                    elif risk_percentage < 70:
                        risk_level = "MODERATE RISK"
                        risk_class = "medium-risk"
                        emoji = "⚠️"
                        message = "Moderate heart disease risk detected. Consider preventive measures."
                    else:
                        risk_level = "HIGH RISK"
                        risk_class = "high-risk"
                        emoji = "🚨"
                        message = "High cardiovascular risk. Please consult a cardiologist immediately."
                    
                    st.markdown(f'<div class="risk-box {risk_class}">{emoji} {risk_level}<br>{risk_percentage:.1f}%</div>', unsafe_allow_html=True)
                    st.info(message)
                
                # Dataset Comparison Visualization
                if heart_df is not None:
                    st.markdown("---")
                    st.markdown("### 📊 Input vs Population Distribution")
                    vcol1, vcol2 = st.columns(2)
                    with vcol1:
                        fig_age = px.histogram(heart_df, x='age', nbins=30, title='Age Distribution')
                        fig_age.add_vline(x=age, line_dash="dash", line_color="red", annotation_text="Your Value")
                        st.plotly_chart(fig_age, use_container_width=True)
                    with vcol2:
                        fig_chol = px.histogram(heart_df, x='chol', nbins=30, title='Cholesterol Distribution')
                        fig_chol.add_vline(x=chol, line_dash="dash", line_color="red", annotation_text="Your Value")
                        st.plotly_chart(fig_chol, use_container_width=True)
                
                # Personalized Recommendations
                st.markdown("---")
                st.markdown("### 💡 Personalized Cardiovascular Insights")
                recommendations = []
                
                if cp >= 2:
                    recommendations.append("🔴 **Chest Pain Alert**: Significant chest pain reported. Seek immediate medical evaluation.")
                if trestbps > 120:
                    recommendations.append("🔴 **High Blood Pressure**: Hypertension detected. Reduce sodium, manage stress, and monitor regularly.")
                if chol > 200:
                    recommendations.append("🟡 **High Cholesterol**: Elevated cholesterol levels. Adopt a heart-healthy diet low in saturated fats.")
                if exang == "Yes":
                    recommendations.append("🔴 **Exercise-Induced Angina**: Chest pain during exercise is concerning. Consult a cardiologist.")
                if thalach < 60 or thalach > 100:
                    recommendations.append("🟡 **Heart Rate**: Abnormal heart rate. Regular cardiovascular exercise recommended.")
                if age > 55 and sex == "Male":
                    recommendations.append("� **Age & Gender Factor**: Higher risk demographic. Annual heart health check-ups advised.")
                if oldpeak > 2.0:
                    recommendations.append("🔴 **ECG Abnormality**: ST depression indicates potential heart issues. Medical consultation needed.")
                
                if not recommendations:
                    recommendations.append("✅ **Good Cardiovascular Health**: Heart parameters are within normal range!")
                    recommendations.append("💪 **Prevention Tips**: Continue regular exercise, balanced diet, and stress management.")
                
                for rec in recommendations:
                    st.markdown(f'<div class="recommendation-box">{rec}</div>', unsafe_allow_html=True)


#parkinsons
def parkinsons_prediction():
    st.markdown('<p class="main-header">🧠 Parkinson\'s Disease Risk Assessment</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Voice Biomarker Analysis Platform</p>', unsafe_allow_html=True)
    st.markdown('<div class="info-banner">🎤 Advanced voice analysis using 22+ vocal biomarkers for Parkinson\'s detection</div>', unsafe_allow_html=True)
    with st.form("parkinsons_form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            MDVPFo = st.number_input('MDVP:Fo(Hz) (Normal: 85-255 Hz):')
            MDVPJitter = st.number_input('MDVP:Jitter(%) (Normal: <1%):')
            MDVPPPQ = st.number_input('MDVP:PPQ (Normal: <0.1):')
            MDVPShimmerdb = st.number_input('MDVP:Shimmer(dB) (Normal: <0.35 dB):')
            MDVPAPQ = st.number_input('MDVP:APQ (Normal: <0.02):')
            HNR = st.number_input('HNR (Normal: >20):')
            spread1 = st.number_input('spread1 (Normal: -6 to -1):')
            PPE = st.number_input('PPE (Normal: <0.5):')
        with col2:
            MDVPFhi = st.number_input('MDVP:Fhi(Hz) (Normal: 100-300 Hz):')
            MDVPJitterAbs = st.number_input('MDVP:Jitter(Abs) (Normal: <0.0001):')
            JitterDDP = st.number_input('Jitter:DDP (Normal: <0.02):')
            ShimmerAPQ3 = st.number_input('Shimmer:APQ3 (Normal: <0.02):')
            ShimmerDDA = st.number_input('Shimmer:DDA (Normal: <0.02):')
            RPDE = st.number_input('RPDE (Normal: 0.2-0.6):')
            spread2 = st.number_input('spread2 (Normal: -7 to -2):')
        with col3:
            MDVPFlo = st.number_input('MDVP:Flo(Hz) (Normal: 75-250 Hz):')
            MDVPRAP = st.number_input('MDVP:RAP (Normal: <0.01):')
            MDVPShimmer = st.number_input('MDVP:Shimmer (Normal: <0.03):')
            ShimmerAPQ5 = st.number_input('Shimmer:APQ5 (Normal: <0.02):')
            NHR = st.number_input('NHR (Normal: <0.1):')
            DFA = st.number_input('DFA (Normal: 0.5-0.7):')
            D2 = st.number_input('D2 (Normal: 1.5-3.5):')

        submitted = st.form_submit_button("🔍 Analyze Parkinson's Risk", use_container_width=True)
        if submitted:
            with st.spinner("🧠 Analyzing voice biomarkers..."):
                user_input = [MDVPFo,MDVPFhi,MDVPFlo,MDVPJitter,MDVPJitterAbs,MDVPRAP,MDVPPPQ,JitterDDP,MDVPShimmer,MDVPShimmerdb,ShimmerAPQ3,ShimmerAPQ5,MDVPAPQ,ShimmerDDA,NHR,HNR,RPDE,DFA,spread1,spread2,D2,PPE]
                user_input = [float(x) for x in user_input]
                
                # Get probability prediction
                park_prediction = parkinsons_model.predict([user_input])
                try:
                    park_proba = parkinsons_model.predict_proba([user_input])[0]
                    risk_percentage = park_proba[1] * 100  # Probability of Parkinson's
                except:
                    risk_percentage = 88.0 if park_prediction[0] == 1 else 12.0
                
                # Display results
                st.markdown("---")
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    # Risk gauge chart
                    fig = go.Figure(go.Indicator(
                        mode = "gauge+number+delta",
                        value = risk_percentage,
                        domain = {'x': [0, 1], 'y': [0, 1]},
                        title = {'text': "Parkinson's Risk Score", 'font': {'size': 24}},
                        delta = {'reference': 50, 'increasing': {'color': "red"}},
                        gauge = {
                            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkgreen"},
                            'bar': {'color': "darkgreen"},
                            'bgcolor': "white",
                            'borderwidth': 2,
                            'bordercolor': "gray",
                            'steps': [
                                {'range': [0, 30], 'color': '#d4edda'},
                                {'range': [30, 70], 'color': '#fff3cd'},
                                {'range': [70, 100], 'color': '#f8d7da'}],
                            'threshold': {
                                'line': {'color': "red", 'width': 4},
                                'thickness': 0.75,
                                'value': 70}}))
                    
                    fig.update_layout(height=300, margin=dict(l=20, r=20, t=50, b=20))
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    # Risk level determination
                    if risk_percentage < 30:
                        risk_level = "LOW RISK"
                        risk_class = "low-risk"
                        emoji = "✅"
                        message = "Voice biomarkers indicate low Parkinson's risk. Continue monitoring."
                    elif risk_percentage < 70:
                        risk_level = "MODERATE RISK"
                        risk_class = "medium-risk"
                        emoji = "⚠️"
                        message = "Moderate risk detected. Consider neurological consultation for assessment."
                    else:
                        risk_level = "HIGH RISK"
                        risk_class = "high-risk"
                        emoji = "�"
                        message = "High Parkinson's risk indicated. Please consult a neurologist urgently."
                    
                    st.markdown(f'<div class="risk-box {risk_class}">{emoji} {risk_level}<br>{risk_percentage:.1f}%</div>', unsafe_allow_html=True)
                    st.info(message)
                
                # Personalized Recommendations
                st.markdown("---")
                st.markdown("### 💡 Clinical Recommendations & Next Steps")
                recommendations = []
                
                if MDVPJitter > 0.01 or MDVPJitterAbs > 0.0001:
                    recommendations.append("🔴 **Voice Jitter Alert**: Abnormal voice frequency variation detected. May indicate vocal cord instability.")
                if MDVPShimmer > 0.03 or MDVPShimmerdb > 0.35:
                    recommendations.append("🔴 **Voice Amplitude Variation**: Increased shimmer suggests voice control issues.")
                if HNR < 20:
                    recommendations.append("🟡 **Harmonics-to-Noise Ratio**: Lower than normal. Consider speech therapy evaluation.")
                if NHR > 0.1:
                    recommendations.append("🔴 **Noise Level**: Elevated noise in voice signal. Common in Parkinson's patients.")
                if DFA < 0.5 or DFA > 0.7:
                    recommendations.append("🟡 **Nonlinear Dynamics**: Voice pattern complexity outside normal range.")
                if PPE > 0.5:
                    recommendations.append("� **Pitch Period Entropy**: High vocal irregularity detected.")
                
                if not recommendations:
                    recommendations.append("✅ **Healthy Voice Parameters**: Voice biomarkers are within normal range!")
                    recommendations.append("💪 **Preventive Care**: Regular exercise, balanced diet, and voice health maintenance recommended.")
                else:
                    recommendations.append("🏥 **Next Steps**: Schedule appointment with neurologist for comprehensive evaluation.")
                    recommendations.append("📝 **Additional Tests**: MRI, dopamine transporter scan (DaTscan), and clinical assessment may be needed.")
                    recommendations.append("💊 **Early Intervention**: If diagnosed early, Parkinson's can be managed effectively with medication and therapy.")
                
                for rec in recommendations:
                    st.markdown(f'<div class="recommendation-box">{rec}</div>', unsafe_allow_html=True)

                # Prepare PDF report
                report_inputs = {
                    'MDVP:Fo(Hz)': MDVPFo,
                    'MDVP:Fhi(Hz)': MDVPFhi,
                    'MDVP:Flo(Hz)': MDVPFlo,
                    'MDVP:Jitter(%)': MDVPJitter,
                    'MDVP:Jitter(Abs)': MDVPJitterAbs,
                    'MDVP:PPQ': MDVPPPQ,
                    'MDVP:Shimmer(dB)': MDVPShimmerdb,
                    'MDVP:APQ': MDVPAPQ,
                    'HNR': HNR,
                    'NHR': NHR,
                    'RPDE': RPDE,
                    'DFA': DFA,
                    'PPE': PPE
                }
                pdf_bytes = generate_pdf("PredictiMed - Parkinsons Report", report_inputs, f"{risk_percentage:.1f}%", recommendations)
                st.download_button("📄 Download PDF Report", data=pdf_bytes, file_name=f"PredictiMed_Parkinsons_{datetime.now().strftime('%Y%m%d')}.pdf", mime='application/pdf')

def outbreak_prediction():
    st.markdown('<p class="main-header">🌍 Disease Outbreak Risk Analysis</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Epidemiological Intelligence Platform</p>', unsafe_allow_html=True)
    st.markdown('<div class="info-banner">🔬 Real-time outbreak monitoring with predictive analytics and risk modeling</div>', unsafe_allow_html=True)
    
    with st.form("outbreak_form"):
        col1, col2 = st.columns(2)
        with col1:
            region = st.text_input("🌎 Region Name", placeholder="e.g., New York, Mumbai")
            population = st.number_input("👥 Population", min_value=1, step=1, value=100000)
            current_cases = st.number_input("🦠 Current Active Cases", min_value=0, step=1, value=50)
            new_cases_today = st.number_input("📈 New Cases Today", min_value=0, step=1, value=5)
        
        with col2:
            recovered = st.number_input("✅ Recovered Cases", min_value=0, step=1, value=20)
            deaths = st.number_input("⚰️ Deaths", min_value=0, step=1, value=0)
            vaccination_rate = st.slider("💉 Vaccination Rate (%)", 0, 100, 40)
            healthcare_capacity = st.slider("🏥 Healthcare System Capacity (%)", 0, 100, 70)

        submitted = st.form_submit_button("🔍 Analyze Outbreak Risk", use_container_width=True)
        if submitted:
            with st.spinner("📊 Analyzing outbreak parameters..."):
                # Calculate epidemiological metrics
                total_cases = current_cases + recovered + deaths
                cases_per_100k = (total_cases / population) * 100000
                active_rate = (current_cases / population) * 100000
                mortality_rate = (deaths / total_cases * 100) if total_cases > 0 else 0
                recovery_rate = (recovered / total_cases * 100) if total_cases > 0 else 0
                
                # Calculate growth rate (simplified)
                growth_rate = (new_cases_today / current_cases * 100) if current_cases > 0 else 0
                
                # Calculate risk score (0-100)
                risk_score = 0
                risk_score += min(cases_per_100k / 10, 25)  # Case prevalence (max 25 points)
                risk_score += min(growth_rate, 25)  # Growth rate (max 25 points)
                risk_score += min(mortality_rate * 5, 15)  # Mortality impact (max 15 points)
                risk_score += max(0, (100 - vaccination_rate) / 3)  # Vaccination gap (max ~33 points)
                risk_score += max(0, (100 - healthcare_capacity) / 5)  # Healthcare strain (max 20 points)
                risk_score = min(risk_score, 100)
                
                # Display results
                st.markdown("---")
                st.markdown(f"### 📍 Outbreak Analysis: {region}")
                
                # Metrics row
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Total Cases", f"{total_cases:,}", f"+{new_cases_today}")
                with col2:
                    st.metric("Cases per 100K", f"{cases_per_100k:.1f}")
                with col3:
                    st.metric("Mortality Rate", f"{mortality_rate:.1f}%")
                with col4:
                    st.metric("Recovery Rate", f"{recovery_rate:.1f}%")
                
                # Risk gauge and level
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    # Risk gauge chart
                    fig = go.Figure(go.Indicator(
                        mode = "gauge+number+delta",
                        value = risk_score,
                        domain = {'x': [0, 1], 'y': [0, 1]},
                        title = {'text': "Outbreak Risk Score", 'font': {'size': 24}},
                        delta = {'reference': 50, 'increasing': {'color': "red"}},
                        gauge = {
                            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkorange"},
                            'bar': {'color': "darkorange"},
                            'bgcolor': "white",
                            'borderwidth': 2,
                            'bordercolor': "gray",
                            'steps': [
                                {'range': [0, 30], 'color': '#d4edda'},
                                {'range': [30, 60], 'color': '#fff3cd'},
                                {'range': [60, 100], 'color': '#f8d7da'}],
                            'threshold': {
                                'line': {'color': "red", 'width': 4},
                                'thickness': 0.75,
                                'value': 60}}))
                    
                    fig.update_layout(height=300, margin=dict(l=20, r=20, t=50, b=20))
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    # Risk classification
                    if risk_score < 30:
                        risk_level = "LOW RISK"
                        risk_class = "low-risk"
                        emoji = "✅"
                        message = f"Low outbreak risk in {region}. Continue monitoring and preventive measures."
                    elif risk_score < 60:
                        risk_level = "MODERATE RISK"
                        risk_class = "medium-risk"
                        emoji = "⚠️"
                        message = f"Moderate outbreak risk in {region}. Increase surveillance and public health measures."
                    else:
                        risk_level = "HIGH RISK"
                        risk_class = "high-risk"
                        emoji = "🚨"
                        message = f"High outbreak risk in {region}! Immediate intervention required."
                    
                    st.markdown(f'<div class="risk-box {risk_class}">{emoji} {risk_level}<br>{risk_score:.1f}/100</div>', unsafe_allow_html=True)
                    st.warning(message)
                
                # Detailed analysis chart
                st.markdown("### 📊 Risk Factor Breakdown")
                factors = {
                    'Case Prevalence': min(cases_per_100k / 10, 25),
                    'Growth Rate': min(growth_rate, 25),
                    'Mortality Impact': min(mortality_rate * 5, 15),
                    'Vaccination Gap': max(0, (100 - vaccination_rate) / 3),
                    'Healthcare Strain': max(0, (100 - healthcare_capacity) / 5)
                }
                
                fig_factors = go.Figure(data=[
                    go.Bar(x=list(factors.keys()), y=list(factors.values()),
                           marker_color=['#ff6b6b', '#ffd93d', '#6bcf7f', '#4d96ff', '#a8dadc'])
                ])
                fig_factors.update_layout(
                    title="Contributing Risk Factors",
                    yaxis_title="Risk Points",
                    height=300,
                    showlegend=False
                )
                st.plotly_chart(fig_factors, use_container_width=True)
                
                # Recommendations
                st.markdown("---")
                st.markdown("### 🎯 Strategic Response Guidelines")
                recommendations = []
                
                if growth_rate > 5:
                    recommendations.append("🔴 **Rapid Spread Alert**: Growth rate is concerning. Implement strict containment measures immediately.")
                if cases_per_100k > 50:
                    recommendations.append("🔴 **High Prevalence**: Cases per 100K exceed safe levels. Community transmission likely.")
                if mortality_rate > 2:
                    recommendations.append("🔴 **Elevated Mortality**: Death rate is high. Enhance critical care capacity.")
                if vaccination_rate < 50:
                    recommendations.append("🟡 **Vaccination Campaign**: Low vaccination coverage. Accelerate immunization programs.")
                if healthcare_capacity < 50:
                    recommendations.append("🔴 **Healthcare Strain**: System capacity is critical. Mobilize emergency resources.")
                if current_cases > population * 0.01:
                    recommendations.append("🔴 **Mass Outbreak**: More than 1% of population infected. Consider lockdown measures.")
                
                if not recommendations:
                    recommendations.append("✅ **Controlled Situation**: Outbreak parameters are within manageable limits.")
                    recommendations.append("💡 **Maintain Vigilance**: Continue testing, contact tracing, and public awareness campaigns.")
                    recommendations.append("💉 **Boost Immunity**: Maintain vaccination drives and booster programs.")
                else:
                    recommendations.append("📞 **Activate Response Teams**: Deploy rapid response units for contact tracing and testing.")
                    recommendations.append("📢 **Public Communication**: Issue health advisories and safety guidelines to residents.")
                    recommendations.append("🏥 **Resource Allocation**: Ensure adequate PPE, medicines, and hospital beds.")
                
                for rec in recommendations:
                    st.markdown(f'<div class="recommendation-box">{rec}</div>', unsafe_allow_html=True)

# Display selected module
st.markdown("---")
if selected_module == 'diabetes':
    diabetes_prediction()
elif selected_module == 'heart':
    heart_disease_prediction()
elif selected_module == 'parkinsons':
    parkinsons_prediction()
elif selected_module == 'outbreak':
    outbreak_prediction()

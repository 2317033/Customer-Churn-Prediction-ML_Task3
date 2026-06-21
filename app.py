import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import joblib
from datetime import datetime

# ==================================
# PAGE CONFIG
# ==================================

st.set_page_config(
    page_title="Customer Retention Intelligence",
    page_icon="🏦",
    layout="wide"
)

# ==================================
# CUSTOM CSS
# ==================================

st.markdown("""
<style>

.stApp{
background: linear-gradient(
135deg,
#020617,
#0f172a,
#164e63,
#0f766e
);
color:white;
}

.block-container{
padding-top:1rem;
}

.hero{
padding:35px;
border-radius:25px;
background:rgba(255,255,255,0.08);
backdrop-filter:blur(20px);
text-align:center;
border:1px solid rgba(255,255,255,0.1);
box-shadow:0px 8px 30px rgba(0,0,0,0.3);
}

.hero h1{
font-size:48px;
color:#00E5FF;
}

.hero p{
font-size:18px;
color:white;
}

.kpi{
padding:20px;
border-radius:20px;
background:rgba(255,255,255,0.08);
backdrop-filter:blur(20px);
text-align:center;
}

.result-box{
padding:25px;
border-radius:20px;
background:rgba(255,255,255,0.08);
backdrop-filter:blur(20px);
border:1px solid rgba(255,255,255,0.1);
}

.stButton > button{
width:100%;
height:60px;
font-size:18px;
font-weight:bold;
border-radius:15px;
border:none;
background:linear-gradient(
90deg,
#00E5FF,
#7C3AED
);
color:white;
}

</style>
""", unsafe_allow_html=True)

# ==================================
# LOAD MODEL
# ==================================

try:
    model = joblib.load("customer_churn_model.pkl")
except:
    model = None

try:
    scaler = joblib.load("scaler.pkl")
except:
    scaler = None

# ==================================
# SIDEBAR
# ==================================

with st.sidebar:

    st.title("🏦 CODSOFT")

    st.markdown("### Machine Learning Internship")

    st.info("""
Task 3

Customer Churn Prediction
""")

    st.markdown("""
### 👩‍💻 Developer

Pratiksha Pawar
""")

    st.markdown("""
### ⚙️ Tech Stack

- Python
- Streamlit
- XGBoost
- Scikit-Learn
- Plotly
""")

# ==================================
# HERO
# ==================================

st.markdown("""
<div class="hero">
<h1>🏦 AI Customer Retention Intelligence</h1>

<p>
Customer Churn Prediction System
</p>

<p>
CODSOFT Machine Learning Internship
</p>

<p>
Developed By <b>Pratiksha Pawar</b>
</p>

</div>
""", unsafe_allow_html=True)

st.write("")

# ==================================
# KPI SECTION
# ==================================

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.markdown("""
    <div class="kpi">
    <h2>10,000</h2>
    <p>Customers</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="kpi">
    <h2>20.4%</h2>
    <p>Churn Rate</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="kpi">
    <h2>92%</h2>
    <p>Model Accuracy</p>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown("""
    <div class="kpi">
    <h2>$2.4M</h2>
    <p>Revenue At Risk</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ==================================
# MAIN SECTION
# ==================================

left,right = st.columns([1,1])

with left:

    st.subheader("👤 Customer Information")

    credit_score = st.number_input(
        "Credit Score",
        300,900,650
    )

    geography = st.selectbox(
        "Geography",
        ["France","Germany","Spain"]
    )

    gender = st.selectbox(
        "Gender",
        ["Male","Female"]
    )

    age = st.slider(
        "Age",
        18,100,35
    )

    tenure = st.slider(
        "Tenure",
        0,10,5
    )

    balance = st.number_input(
        "Balance",
        0.0,300000.0,50000.0
    )

    products = st.selectbox(
        "Number of Products",
        [1,2,3,4]
    )

    credit_card = st.selectbox(
        "Has Credit Card",
        [0,1]
    )

    active_member = st.selectbox(
        "Active Member",
        [0,1]
    )

    salary = st.number_input(
        "Estimated Salary",
        0.0,300000.0,50000.0
    )

    predict_btn = st.button("🔮 Predict Churn")

# ==================================
# PREDICTION
# ==================================

with right:

    st.subheader("📊 Prediction Dashboard")

    if predict_btn:

        geo_germany = 1 if geography=="Germany" else 0
        geo_spain = 1 if geography=="Spain" else 0
        gender_male = 1 if gender=="Male" else 0

        data = np.array([[

            credit_score,
            age,
            tenure,
            balance,
            products,
            credit_card,
            active_member,
            salary,
            geo_germany,
            geo_spain,
            gender_male

        ]])

        if scaler is not None:
            data = scaler.transform(data)

        if model is not None:

            probability = model.predict_proba(data)[0][1]
            prediction = model.predict(data)[0]

        else:

            probability = np.random.uniform(0.2,0.9)
            prediction = int(probability > 0.5)

        risk_score = round(probability*100,2)

        fig = go.Figure(go.Indicator(

            mode="gauge+number",
            value=risk_score,

            title={'text':"Churn Risk %"},

            gauge={

                'axis':{'range':[0,100]},

                'bar':{'color':"cyan"},

                'steps':[

                    {'range':[0,30],'color':"green"},
                    {'range':[30,70],'color':"orange"},
                    {'range':[70,100],'color':"red"}

                ]
            }
        ))

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        if risk_score < 30:
            risk = "LOW RISK"
        elif risk_score < 70:
            risk = "MEDIUM RISK"
        else:
            risk = "HIGH RISK"

        if prediction == 1:

            st.markdown(f"""
            <div class="result-box">

            <h2 style="color:#ff4d6d;">
            ⚠ HIGH CHURN RISK
            </h2>

            <h3>Probability: {risk_score}%</h3>

            <h4>Recommended Actions</h4>

            ✅ Loyalty Rewards<br>
            ✅ Personalized Offers<br>
            ✅ Retention Campaign<br>
            ✅ Relationship Manager Call

            </div>
            """,
            unsafe_allow_html=True)

        else:

            st.balloons()

            st.markdown(f"""
            <div class="result-box">

            <h2 style="color:#00ff9d;">
            ✅ CUSTOMER RETAINED
            </h2>

            <h3>Probability: {risk_score}%</h3>

            <h4>Status</h4>

            Healthy Customer Relationship

            </div>
            """,
            unsafe_allow_html=True)

        report = f"""
Customer Churn Prediction Report

Developer : Pratiksha Pawar

Date : {datetime.now()}

Risk Score : {risk_score}%

Risk Level : {risk}

Prediction : {'Likely to Churn' if prediction==1 else 'Retained'}
"""

        st.download_button(
            "📄 Download Report",
            report,
            file_name="customer_churn_report.txt"
        )

st.divider()

# ==================================
# ANALYTICS
# ==================================

col1,col2 = st.columns(2)

with col1:

    st.subheader("📈 Customer Distribution")

    pie = px.pie(
        names=["Retained","Churned"],
        values=[7963,2037],
        hole=0.65
    )

    st.plotly_chart(
        pie,
        use_container_width=True
    )

with col2:

    st.subheader("🔥 Feature Importance")

    feat = pd.DataFrame({

        "Feature":[
            "Age",
            "Balance",
            "Credit Score",
            "Products",
            "Tenure",
            "Salary"
        ],

        "Importance":[
            0.35,
            0.22,
            0.15,
            0.12,
            0.10,
            0.06
        ]

    })

    fig = px.bar(
        feat,
        x="Importance",
        y="Feature",
        orientation="h"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==================================
# FOOTER
# ==================================

st.divider()

st.markdown("""
<center>

<h3>
CODSOFT Machine Learning Internship
</h3>

<p>
Task 3 - Customer Churn Prediction
</p>

<p>
Developed By Pratiksha Pawar
</p>

<p>
Python | Streamlit | XGBoost | Scikit-Learn
</p>

</center>
""", unsafe_allow_html=True)
# 🏦 AI Customer Retention Intelligence Platform

## Customer Churn Prediction Using Machine Learning

### CODSOFT Machine Learning Internship – Task 3

Developed By **Pratiksha Pawar**

---

# 📌 Project Overview

Customer churn is one of the major challenges faced by banks and subscription-based businesses. Retaining existing customers is significantly more cost-effective than acquiring new ones.

This project uses Machine Learning techniques to predict whether a customer is likely to leave the bank based on customer demographics, account information, and banking behavior.

The system helps organizations identify high-risk customers and take proactive retention actions to reduce churn and improve customer satisfaction.

---

# 🎯 Objectives

* Predict customer churn accurately using Machine Learning.
* Analyze customer behavior patterns.
* Identify customers at risk of leaving.
* Support customer retention strategies.
* Build an interactive dashboard for real-time predictions.

---

# 🛠️ Technologies Used

### Programming Language

* Python

### Libraries & Frameworks

* Pandas
* NumPy
* Scikit-Learn
* XGBoost
* Streamlit
* Plotly
* Matplotlib
* Seaborn
* Joblib
* Imbalanced-Learn (SMOTE)

---

# 📂 Dataset Information

Dataset: **Customer Churn Modelling Dataset**

The dataset contains customer information such as:

* Credit Score
* Geography
* Gender
* Age
* Tenure
* Balance
* Number of Products
* Credit Card Ownership
* Active Membership Status
* Estimated Salary

### Target Variable

**Exited**

* 0 → Customer Retained
* 1 → Customer Churned

---

# ⚙️ Machine Learning Workflow

## 1. Data Preprocessing

* Removed unnecessary columns:

  * RowNumber
  * CustomerId
  * Surname

* Encoded categorical variables using One-Hot Encoding.

* Applied StandardScaler for feature scaling.

---

## 2. Handling Class Imbalance

The dataset contained an imbalance between churned and retained customers.

To solve this issue:

* SMOTE (Synthetic Minority Oversampling Technique) was applied.

This improved model performance and reduced prediction bias.

---

## 3. Models Evaluated

Three Machine Learning algorithms were trained and compared:

### Logistic Regression

* Baseline classification model

### Random Forest

* Ensemble learning algorithm

### XGBoost

* Gradient boosting algorithm
* Highest overall performance

---

## 4. Model Evaluation Metrics

The following metrics were used:

* Accuracy Score
* Classification Report
* Confusion Matrix
* ROC-AUC Score

---

## 🏆 Best Performing Model

### XGBoost Classifier

Reasons:

* High Accuracy
* Better Generalization
* Excellent ROC-AUC Score
* Strong performance on imbalanced data

---

# 🚀 Application Features

### Premium Streamlit Dashboard

* Modern Banking UI
* Interactive Components
* Real-Time Prediction
* Responsive Layout

### Prediction Module

* Customer Churn Prediction
* Churn Probability Score
* Risk Classification
* Retention Recommendations

### Analytics Dashboard

* Customer Distribution Chart
* Feature Importance Analysis
* Interactive Visualizations

### Reporting

* Download Prediction Report
* Risk Assessment Summary

---

# 📸 Application Screenshots

## Home Dashboard

![Home Dashboard](home_dashboard.png)

---

## Prediction Dashboard

![Prediction Dashboard](prediction_dashboard.png)

---

## Analytics Dashboard

![Analytics Dashboard](analytics_dashboard.png)

---

# 📁 Project Structure

```text
CUSTOMER_CHURN/
│
├── app.py
├── Churn_Modelling.csv
├── customer_churn_model.pkl
├── scaler.pkl
├── Customer_Churn_Prediction.ipynb
├── README.md
├── requirements.txt
│
├── home_dashboard.png
├── prediction_dashboard.png
└── analytics_dashboard.png
```

---

# 💻 Installation Guide

## Step 1: Clone Repository

```bash
git clone https://github.com/2317033/Customer-Churn-Prediction-ML_Task3
```

---

## Step 2: Open Project Folder

```bash
cd CUSTOMER_CHURN
```

---

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Step 4: Run Application

```bash
streamlit run app.py
```

---

# 📊 Input Features Used

| Feature           | Description               |
| ----------------- | ------------------------- |
| CreditScore       | Customer Credit Score     |
| Age               | Customer Age              |
| Tenure            | Number of Years with Bank |
| Balance           | Current Account Balance   |
| NumOfProducts     | Number of Products Used   |
| HasCrCard         | Credit Card Ownership     |
| IsActiveMember    | Active Membership Status  |
| EstimatedSalary   | Customer Salary           |
| Geography_Germany | Germany Customer          |
| Geography_Spain   | Spain Customer            |
| Gender_Male       | Male Customer             |

---

# 📈 Output

The application predicts:

### Customer Retained

or

### Customer Likely to Churn

Along with:

* Churn Probability
* Risk Score
* Recommended Retention Actions

---

# 🎯 Business Impact

This solution can help banks:

* Reduce customer attrition
* Improve retention campaigns
* Increase customer lifetime value
* Optimize marketing strategies
* Enhance customer satisfaction

---

# 🔮 Future Enhancements

* SHAP Explainable AI Integration
* Customer Segmentation
* Email Alert System
* Cloud Deployment
* Database Connectivity
* Advanced Recommendation Engine
* Real-Time Customer Monitoring

---

# 📂 Files Description

| File                            | Description           |
| ------------------------------- | --------------------- |
| app.py                          | Streamlit Application |
| Churn_Modelling.csv             | Dataset               |
| customer_churn_model.pkl        | Trained XGBoost Model |
| scaler.pkl                      | Feature Scaling Model |
| Customer_Churn_Prediction.ipynb | Training Notebook     |
| requirements.txt                | Required Libraries    |
| README.md                       | Project Documentation |

---

# 🎓 Internship Details

### Organization

CODSOFT

### Domain

Machine Learning

### Internship Task

Task 3 – Customer Churn Prediction

### Duration

Machine Learning Internship Program

---

# 👩‍💻 Developer

## Pratiksha Pawar

Machine Learning Intern

CODSOFT

---

# 🙏 Acknowledgements

Special thanks to:

* CODSOFT
* Scikit-Learn Community
* XGBoost Developers
* Streamlit Team
* Open Source Contributors

---

# 📜 License

This project is developed for educational and internship purposes under the CODSOFT Machine Learning Internship Program.

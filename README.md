# 🩺 AI Blood Pressure Prediction System

An **AI-powered healthcare web application** that predicts blood pressure levels using **Machine Learning models**, calculates **BMI (Body Mass Index)**, and provides health-related insights through a modern and attractive user interface.

---

## 🚀 Features

✅ User Authentication (Login / Signup)
✅ Blood Pressure Prediction using Machine Learning
✅ BMI Calculator
✅ Health Recommendations
✅ Prediction History
✅ Responsive Medical UI
✅ Secure Database Storage
✅ Interactive Dashboard
✅ Modern Glassmorphism Design

---

## 🧠 Machine Learning Models Used

This project uses multiple Machine Learning algorithms for prediction:

* **Logistic Regression**
* **Decision Tree Classifier**
* **Random Forest Classifier**

### Final Prediction Model

**Random Forest** is used as the final model due to better accuracy and performance.

---

## 📊 Dataset

The system is trained on a **Cardiovascular Disease Dataset** containing medical attributes such as:

* Age
* Height
* Weight
* Blood Pressure (Systolic / Diastolic)
* Cholesterol
* Glucose
* Smoking Habits
* Alcohol Consumption
* Physical Activity

Dataset Source: **Kaggle Cardiovascular Dataset**

---

## 🛠️ Tech Stack

### Frontend

* HTML5
* CSS3
* JavaScript

### Backend

* Python
* Flask

### Machine Learning

* Scikit-Learn
* Pandas
* NumPy
* Joblib

### Database

* SQLite

---

## 📂 Project Structure

```bash
B-pressure-project/
│
├── app.py
├── train_model.py
├── database.py
├── cardio_data_processed.csv
│
├── models/
│   ├── logistic.pkl
│   ├── tree.pkl
│   └── forest.pkl
│
├── templates/
│   ├── login.html
│   ├── signup.html
│   ├── dashboard.html
│   └── result.html
│
├── static/
│   ├── style.css
│   └── images/
│
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/Monam1083/AI-Blood-Pressure-Prediction-System.git
```

### Move to Project Folder

```bash
cd AI-Blood-Pressure-Prediction-System
```

### Install Dependencies

```bash
pip install flask pandas numpy scikit-learn joblib
```

### Train Machine Learning Model

```bash
python train_model.py
```

### Run Application

```bash
python app.py
```

---

## 🌐 Open in Browser

```text
http://127.0.0.1:5000
```

---

## 📸 Screenshots

Add screenshots here:

* Login Page
  <img width="1600" height="774" alt="Photo from Muhammad Monam Majeed(3)" src="https://github.com/user-attachments/assets/b43639b4-f58b-47a9-8d26-b84411958ba0" />

* Signup Page
 <img width="1600" height="777" alt="Photo from Muhammad Monam Majeed(2)" src="https://github.com/user-attachments/assets/31c02dbf-2f75-4ac7-b522-f634329eec85" />

* Prediction Dashboard
  <img width="1600" height="776" alt="Photo from Muhammad Monam Majeed(1)" src="https://github.com/user-attachments/assets/9e3d26ac-cf2e-4289-a4c0-4f166b409065" />

* Result Page
  <img width="1600" height="751" alt="Photo from Muhammad Monam Majeed" src="https://github.com/user-attachments/assets/4de606d1-4bd0-4eda-b10f-5cb2b2a92661" />



## 🎯 Future Enhancements

* AI Health Chatbot
* Mobile App Version
* Cloud Deployment
* Real-Time Health Monitoring
* Doctor Recommendation System

---

## 👨‍💻 Author

**Monam Majeed**

GitHub:
https://github.com/Monam1083

---

## ⭐ Support

If you like this project, don't forget to **star the repository**.

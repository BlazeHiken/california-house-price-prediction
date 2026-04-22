# 🏠 House Price Prediction System (End-to-End ML + Django)

A full-stack **Machine Learning web application** that predicts house prices based on real-world housing data.
Built using **Scikit-learn** for modeling and **Django** for deployment.

---

## 🚀 Project Overview

This project demonstrates a complete **end-to-end data science pipeline**:

- 📊 Data preprocessing & feature engineering
- 🤖 Model training using **Random Forest Regressor**
- 💾 Model serialization using `joblib`
- 🌐 Deployment using **Django web framework**
- 🧠 Real-time prediction via user input

---

## 🎯 Problem Statement

Predict the **median house price** of a region based on:

- Income levels
- Housing characteristics
- Population density
- Geographical location

---

## 🧠 Tech Stack

| Layer            | Technology    |
| ---------------- | ------------- |
| Machine Learning | Scikit-learn  |
| Data Handling    | Pandas, NumPy |
| Backend          | Django        |
| Model Storage    | Joblib        |
| Version Control  | Git & GitHub  |

---

## 📂 Project Structure

```
house-rate-prediction/
│
├── data/
│   └── housing.csv
│
├── models/
│   ├── house_price_model.joblib
│   └── feature_names.joblib
│
├── webapp/
│   ├── manage.py
│   ├── price_app/
│   └── predictor/
│       ├── views.py
│       ├── urls.py
│       └── templates/
│           └── index.html
│
├── train_model.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd house-rate-prediction
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Train the Model

```bash
python train_model.py
```

---

### 5️⃣ Run the Web App

```bash
cd webapp
python manage.py runserver
```

---

### 6️⃣ Open in Browser

```
http://127.0.0.1:8000/
```

---

## 📥 Input Features

| Feature              | Description                       |
| -------------------- | --------------------------------- |
| Median Income        | Annual income (scaled internally) |
| Housing Median Age   | Average age of houses             |
| Total Rooms          | Total rooms in area               |
| Total Bedrooms       | Total bedrooms                    |
| Population           | Total residents                   |
| Households           | Number of families                |
| Latitude & Longitude | Geographic location               |
| Ocean Proximity      | Distance from ocean               |

---

## ⚙️ Feature Engineering

Additional features created:

- `rooms_per_household`
- `bedrooms_per_room`
- `population_per_household`

These improve model accuracy by capturing **density and distribution patterns**.

---

## 🤖 Model Details

- Algorithm: **Random Forest Regressor**
- Handles nonlinear relationships effectively
- Robust against noise and overfitting

---

## 💡 Key Highlights

✔ Real-world dataset (California Housing)
✔ User-friendly web interface
✔ Handles categorical + numerical data
✔ Accepts real-world income input (auto-scaled)
✔ End-to-end ML pipeline deployment

---

## 📈 Sample Use Case

> Input:
>
> - Income: 100,000 USD
> - Location: Near Ocean
> - Rooms: 2000

👉 Output:

> Predicted House Price ≈ $XXX,XXX

---

## 🧠 Learning Outcomes

- End-to-end ML workflow
- Feature engineering techniques
- Model deployment using Django
- Handling real-world input transformation

---

## 🔥 Future Improvements

- 🎨 Modern UI (Glassmorphism / React frontend)
- 📊 Add visual analytics
- 🌍 Deploy on cloud (AWS / Render / Railway)
- 💱 Multi-currency support

---

## 👑 Author

**Siddharth Phadtare**

---

## ⭐ If you like this project

Give it a ⭐ on GitHub — it helps a lot!

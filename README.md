# 🚗 Dynamic Pricing AI Engine

This project is a simple AI-based system that predicts the price of a ride dynamically based on demand and supply conditions, similar to apps like Uber or Swiggy.

The goal of this project is to show how machine learning can be used to calculate real-time pricing based on different factors.

---

## What this project does

The system predicts ride prices using a trained machine learning model.  
It adjusts the price depending on:

- Number of riders (demand)
- Number of drivers (supply)
- Past ride history
- Customer rating
- Ride duration

It also calculates extra factors like demand-supply imbalance and customer value to improve accuracy.

---

## How it works

1. User enters ride details (riders, drivers, rating, etc.)
2. The system calculates important features like:
   - Demand vs supply ratio
   - Driver shortage
   - Customer value
3. A trained ML model (XGBoost) predicts a base price
4. A final multiplier adjusts price based on demand
5. Final price is shown to the user

---

##  Technologies used

- Python
- Streamlit (for UI)
- Pandas (data handling)
- NumPy (calculations)
- Scikit-learn (ML tools)
- XGBoost (machine learning model)
- Matplotlib (graphs)
- Joblib (saving model)

---

##  Project files

- `app.py` → Main Streamlit application  
- `pricing_model.pkl` → Trained machine learning model  
- `feature_columns.pkl` → Features used for training  
- `dynamic_pricing.csv` → Dataset used for training  
- `requirements.txt` → Required libraries  

---

##  How to run this project

Follow these steps:

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
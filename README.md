# 🚢 Titanic Survival Predictor

A Machine Learning web application built using Python and Streamlit to predict the possibility of survival of Titanic passengers based on passenger details.

## 🌐 Live Application

[Open Titanic Survival Predictor](https://interncircle-project-05-titanic-predictor-7mmu2rqg53gh2ondrlsz.streamlit.app/)

## 📌 Project Overview

This project uses a Decision Tree Classifier trained on the Titanic dataset to predict passenger survival.

Users can enter passenger information and receive a prediction with an estimated survival probability.

## 🛠️ Technologies Used

- Python
- Pandas
- Scikit-learn
- Joblib
- Streamlit

## 📊 Input Features

- Passenger Class
- Gender
- Age
- Ticket Fare

## 🤖 Machine Learning Model

- Algorithm: Decision Tree Classifier
- Maximum Depth: 4
- Dataset: Titanic dataset
- Target: Survival (0 = Did not survive, 1 = Survived)

## 📁 Project Structure

```text
InternCircle_Project_05/
├── app.py
├── model.joblib
└── requirements.txt
```

## ▶️ Run Locally

1. Clone this repository.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
streamlit run InternCircle_Project_05/app.py
```

## ⚠️ Disclaimer

This is an educational project using historical Titanic data. Predictions are estimates and are not guaranteed outcomes.

# ❤️ Heart Disease Prediction using Machine Learning

A web application that predicts the likelihood of heart disease based on a patient's medical information. The application is built using **Python**, **Scikit-learn**, and **Streamlit**, and is powered by a trained **Support Vector Machine (SVM)** model.
![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?logo=scikitlearn)
![License](https://img.shields.io/badge/License-MIT-green)
---

## 🚀 Live Demo

👉 **[Click here to try the application](https://heart-disease-prediction-ywnrzxoqttnxrf2rpw4uyh.streamlit.app/)**

## 📸 Screenshots


### Home Page

![Home Page](images/home.png)

### Prediction Result

![Prediction](images/prediction.png)

---

## 📖 About the Project

Heart disease is one of the leading causes of death worldwide. Early prediction can assist healthcare professionals and patients in making informed decisions.

This project uses a Machine Learning model trained on a heart disease dataset to predict whether a patient is at **high** or **low** risk based on several medical parameters.

---

## ✨ Features

- ❤️ Predicts Heart Disease Risk
- 📊 User-friendly Streamlit Interface
- 🤖 Machine Learning-based Prediction
- ⚡ Real-time Results
- 📈 Displays Prediction Confidence
- 🌐 Fully Deployed Online

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Git & GitHub

---

## 📂 Dataset Features

The model uses the following patient information:

- Age
- Sex
- Chest Pain Type
- Resting Blood Pressure
- Cholesterol
- Fasting Blood Sugar
- Resting ECG
- Maximum Heart Rate
- Exercise-Induced Angina
- Oldpeak
- ST Slope

---

## 🧠 Machine Learning Pipeline

1. Load the dataset
2. Handle categorical features using One-Hot Encoding
3. Scale numerical features using StandardScaler
4. Train an SVM Classifier
5. Save the trained model using Joblib
6. Build a Streamlit web application
7. Deploy the application using Streamlit Community Cloud

---

## 📁 Project Structure

```
Heart-Disease-Prediction/
│
├── app.py
├── heart.csv
├── heart.ipynb
├── SVM.pkl
├── scaler.pkl
├── columns.pkl
├── requirements.txt
├── README.md
├── .gitignore
└── images/
    ├── home.png
    └── prediction.png
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/paras6838/Heart-Disease-Prediction.git
```

Move into the project folder:

```bash
cd Heart-Disease-Prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## 🧪 Example Prediction

**Input**

| Feature | Value |
|---------|------:|
| Age | 68 |
| Sex | Male |
| Chest Pain | ASY |
| Resting BP | 170 |
| Cholesterol | 310 |
| Fasting BS | 1 |
| Resting ECG | ST |
| Max HR | 105 |
| Exercise Angina | Yes |
| Oldpeak | 4.0 |
| ST Slope | Flat |

**Output**

```
⚠️ High Risk of Heart Disease
```

---

## 📌 Future Improvements

- Support additional machine learning algorithms
- Compare multiple models
- Improve UI/UX
- Add model explainability using SHAP
- Deploy using Docker
- Add user authentication

---

## 👨‍💻 Author

**Paras Rawat**

GitHub: https://github.com/paras6838

---

## ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub!
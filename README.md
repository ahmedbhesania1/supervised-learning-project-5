# 🎓 Smart Outcome Predictor

An Ensemble-Based Machine Learning Project to predict student course completion and final performance scores using supervised learning algorithms.

## 📌 Project Overview

The **Smart Outcome Predictor** is a Machine Learning project designed to predict student outcomes using demographic information, course details, engagement activities, and assessment performance.

The project uses multiple ensemble learning techniques to improve prediction performance and compare different machine learning models.

It contains two prediction tasks:

1. **Classification:** Predict whether a student will successfully complete an online course.
2. **Regression:** Predict the student's final performance score.

## 🎯 Project Objectives

- Understand and implement ensemble learning techniques.
- Predict student course completion.
- Predict student final scores.
- Compare Bagging, Boosting, Voting and Stacking.
- Evaluate models using appropriate performance metrics.
- Identify the best-performing models.

## 📂 Dataset Information

**Dataset:** `Smart_Outcome_Predictor_Dataset_5200.xlsx`

- Total Records: 5,200
- Total Columns: 19
- Dataset Type: Student and course engagement data.

### Target Variables

| Target | Task | Description |
|---|---|---|
| `completion_status` | Classification | 0 = Not Completed, 1 = Completed |
| `final_score` | Regression | Predicts student final score (0–100) |

### Features

- Student age
- Country region
- Device type
- Education background
- Course level
- Course category
- Course start date
- Sessions
- Time spent hours
- Videos watched
- Quiz attempts
- Assignments submitted
- Forum posts
- Average quiz score
- Attendance rate

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Programming language |
| Jupyter Notebook | Development environment |
| Pandas | Data manipulation |
| NumPy | Numerical calculations |
| Scikit-learn | Machine Learning algorithms |
| XGBoost | Gradient Boosting |
| Matplotlib | Data visualization |
| openpyxl | Excel file handling |

## 🤖 Machine Learning Algorithms

### 1. Bagging
- Decision Tree
- Bagging Classifier
- Bagging Regressor

### 2. Boosting
- AdaBoost Classifier
- AdaBoost Regressor
- XGBoost Classifier
- XGBoost Regressor

### 3. Voting & Stacking
- Voting Classifier
- Hard Voting
- Soft Voting
- Stacking Classifier
- Stacking Regressor

## 📊 Model Evaluation

### Classification Metrics
- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC

### Regression Metrics
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

Models are compared using these metrics to identify suitable models for both prediction tasks.

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Smart-Outcome-Predictor
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install required libraries

```bash
pip install pandas numpy scikit-learn xgboost matplotlib openpyxl jupyter
```

### 6. Run Jupyter Notebook

```bash
jupyter notebook
```

Open the main project notebook and run the cells sequentially.

## 📁 Project Structure

```text
Smart-Outcome-Predictor/
│
├── Smart_Outcome_Predictor_Dataset_5200.xlsx
│
├── Smart_Outcome_Predictor.ipynb
│
├── README.md
│
└── requirements.txt
```

*Note: Adjust the filenames and folder structure according to your actual repository.*

## 🔍 Project Workflow

1. Dataset loading and understanding.
2. Data cleaning and missing-value handling.
3. Feature selection and target identification.
4. Train-test splitting.
5. Data preprocessing and encoding.
6. Bagging implementation.
7. AdaBoost implementation.
8. XGBoost implementation.
9. Voting and Stacking implementation.
10. Model evaluation and comparison.
11. Best model identification.

## 📚 Official Documentation

- [Python Documentation](https://docs.python.org/3/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [NumPy Documentation](https://numpy.org/doc/)
- [Scikit-learn Documentation](https://scikit-learn.org/stable/)
- [Scikit-learn Ensemble Methods](https://scikit-learn.org/stable/modules/ensemble.html)
- [XGBoost Documentation](https://xgboost.readthedocs.io/)
- [Matplotlib Documentation](https://matplotlib.org/stable/)

## 👨‍💻 Author

**Ahmed Bhesania**

Aspiring Data Analyst | Python | SQL | Machine Learning | Data Science

---

⭐ If you find this project useful, feel free to explore the code and learn from it.

**Made with Python and Machine Learning.**
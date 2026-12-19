# 🤖 Netflix Subscriber Churn Prediction – Machine Learning

## 📌 Project Overview

This project focuses on predicting Netflix subscriber churn using Machine Learning classification algorithms.

The objective is to identify customers who are likely to leave the Netflix subscription service based on their demographics, subscription details, viewing behavior, login frequency, and satisfaction scores.

This is **Part 3** of the Netflix Subscriber Churn: End-to-End Data Pipeline project.

The cleaned dataset prepared in Part 1 (EDA) is used to train, evaluate, compare, and optimize multiple Machine Learning classification models.

## 🎯 Project Objectives

- Prepare the cleaned dataset for Machine Learning.
- Handle missing target values.
- Encode categorical variables.
- Perform train-test splitting.
- Handle class imbalance using RandomOverSampler.
- Apply feature scaling using StandardScaler.
- Build and compare seven classification algorithms.
- Evaluate models using multiple performance metrics.
- Perform 5-Fold Stratified Cross-Validation.
- Perform feature engineering.
- Optimize models using GridSearchCV.
- Select the final model based on performance and deployment requirements.
- Save the trained model for future deployment.

---

## 📂 Dataset Information

- **Dataset:** Netflix_Cleaned_Dataset.csv
- **Original cleaned records:** 1,176
- **Records with missing churn labels:** 24
- **Records used for modelling:** 1,152
- **Input features:** 7
- **Target variable:** Churn

### Dataset Features

| Feature | Description | Type |
|---|---|---|
| Age | Customer's age | Numerical |
| Tenure_Months | Subscription duration in months | Numerical |
| Watch_Hours | Total viewing hours | Numerical |
| Login_Frequency | Customer login frequency | Numerical |
| Plan | Subscription plan | Categorical |
| Device | Device used by customer | Categorical |
| Satisfaction_Score | Customer satisfaction rating | Numerical |
| Churn | Whether the customer left the service | Target |

### Target Variable

- `0` – No Churn (Customer Stayed)
- `1` – Churn (Customer Left)

### Target Distribution

| Customer Status | Records | Percentage |
|---|---:|---:|
| Retained Customers | 977 | 84.8% |
| Churned Customers | 175 | 15.2% |
| **Total** | **1,152** | **100%** |

The dataset has an imbalanced target variable, with significantly fewer churned customers than retained customers.

---

## ⚙️ Machine Learning Workflow

The complete Machine Learning pipeline consists of the following steps:

### Step 1: Load the Cleaned Dataset

- Loaded the cleaned dataset generated during Part 1.
- Checked dataset dimensions and missing values.
- Verified that feature columns were ready for modelling.

### Step 2: Handle Missing Target Values

- Identified 24 missing values in the Churn column.
- Removed records with unknown churn labels.
- Converted churn labels into numerical values.

### Step 3: Encode Categorical Variables

Used LabelEncoder to convert categorical features into numerical values.

- Plan
- Device

Separate encoders were maintained for reuse during deployment.

### Step 4: Feature and Target Separation

- Independent variables (X): 7 input features.
- Dependent variable (y): Churn.
- Removed Customer_ID because it is only an identifier and does not provide meaningful predictive information.

### Step 5: Train-Test Split

Used `train_test_split()` to divide the dataset:

- Training data: 80%
- Testing data: 20%
- Random state: 42
- Stratification: Enabled

Stratification maintains approximately the same churn distribution in both datasets.

### Step 6: Handle Class Imbalance

Used **RandomOverSampler** from the imbalanced-learn library.

Before oversampling:

- Retained customers: 781
- Churned customers: 140

After oversampling:

- Retained customers: 781
- Churned customers: 781

Oversampling was applied only to the training data. The test dataset was kept unchanged to represent the original customer distribution.

### Step 7: Feature Scaling

Applied StandardScaler to standardize the input features.

Scaling was used for:

- K-Nearest Neighbors
- Naive Bayes
- Support Vector Machine
- Logistic Regression

Tree-based models were trained using unscaled features.

---

## 🧠 Classification Algorithms Implemented

Seven Machine Learning classification algorithms were implemented and compared.

| Algorithm | Description |
|---|---|
| K-Nearest Neighbors (KNN) | Classifies customers based on their nearest data points. |
| Naive Bayes | Uses probability and Bayes' theorem for classification. |
| Support Vector Machine (SVM) | Finds an optimal decision boundary between classes. |
| Logistic Regression | Predicts the probability of customer churn. |
| Decision Tree | Uses decision rules to classify customers. |
| Random Forest | Combines multiple decision trees for prediction. |
| XGBoost | Uses gradient boosting to improve classification performance. |

All seven models were trained using the balanced training dataset and evaluated on the original test dataset.

---

## 📊 Model Evaluation

Since the dataset contains an imbalanced target variable, accuracy alone is not sufficient to evaluate model performance.

The following evaluation metrics were used:

| Metric | Purpose |
|---|---|
| Accuracy | Measures overall correct predictions. |
| Precision | Measures how many predicted churners actually churned. |
| Recall | Measures how many actual churners were correctly identified. |
| F1-Score | Balances precision and recall. |
| Confusion Matrix | Shows correct and incorrect classifications. |
| ROC-AUC | Measures the model's ability to distinguish between the two classes. |

---

## 🔄 Cross-Validation

Implemented **5-Fold Stratified Cross-Validation** to compare model performance more reliably.

### Cross-Validation Results

| Model | Mean ROC-AUC |
|---|---:|
| Logistic Regression | 0.721 |
| Naive Bayes | 0.704 |
| SVM | 0.701 |
| KNN | 0.619 |

Logistic Regression achieved the highest mean ROC-AUC among these baseline candidates.

---

## 🛠️ Feature Engineering

Created three additional features to investigate whether customer engagement ratios could improve model performance.

### Additional Features

1. **Watch_per_Login:** Viewing hours relative to login frequency.
2. **Watch_per_Month:** Viewing hours relative to subscription tenure.
3. **Low_Engagement:** Identifies customers with both below-median watch hours and login frequency.

### Feature Engineering Results

| Model | Change in ROC-AUC |
|---|---:|
| Naive Bayes | -0.022 |
| SVM | -0.013 |
| Logistic Regression | -0.005 |

The engineered features slightly reduced model performance.

Therefore, the original seven features were retained for the final model.

---

## 🎯 Hyperparameter Tuning

Applied **GridSearchCV** to optimize the two leading baseline candidates:

- Logistic Regression
- Support Vector Machine

### 1. Logistic Regression

Tested different values of the regularization parameter `C`.

**Best Hyperparameters:**

- C = 0.001
- Mean Cross-Validation ROC-AUC = 0.721

The tuned model did not improve over its baseline cross-validation score.

### 2. Support Vector Machine (SVM)

Used an RBF kernel and optimized:

- C
- Gamma

**Best Hyperparameters:**

- C = 0.1
- Gamma = 0.1
- Mean Cross-Validation ROC-AUC = 0.732

The tuned SVM improved its baseline ROC-AUC from 0.701 to 0.732.

---

## 🏆 Final Model Evaluation

Logistic Regression and tuned SVM were evaluated using the independent test dataset.

### Test Performance Comparison

| Evaluation Metric | Logistic Regression | Tuned SVM |
|---|---:|---:|
| Precision | 0.226 | 0.237 |
| Recall | 0.600 | 0.629 |
| F1-Score | 0.328 | 0.344 |
| ROC-AUC | 0.665 | 0.671 |

### Final Model Selection

**Selected Model: Logistic Regression**

Although tuned SVM achieved slightly better test metrics, Logistic Regression was selected for deployment because:

- It offers simpler implementation.
- It directly provides churn risk scores.
- Its performance was relatively close to tuned SVM.
- It provides a straightforward pipeline for future application integration.

### Final Model Performance

| Metric | Result |
|---|---:|
| Model | Logistic Regression |
| Cross-Validation ROC-AUC | 0.721 |
| Test ROC-AUC | 0.665 |
| Test Precision | 0.226 |
| Test Recall | 0.600 |
| Test F1-Score | 0.328 |
| Decision Threshold | 0.50 |

---

## 🎚️ Decision Threshold Selection

The default classification threshold of 0.50 was evaluated against thresholds ranging from 0.30 to 0.70.

Out-of-fold predictions on the training data were used for threshold comparison, keeping the test dataset independent.

### Observation

- F1-score remained relatively stable between thresholds 0.45 and 0.60.
- The highest F1-score occurred at 0.55, but the improvement over 0.50 was only 0.005.
- A threshold of 0.50 was retained for simplicity.

The final model uses:

`FINAL_THRESHOLD = 0.50`

A lower threshold may identify more potential churners but can also increase false positives.

---

## 💾 Model Saving and Deployment Preparation

The final Logistic Regression pipeline was trained using all 1,152 labelled records.

The model and supporting information were saved using Joblib and JSON.

### Generated Files

| File | Description |
|---|---|
| `churn_model.joblib` | Stores the trained pipeline, threshold, encoders, and feature column order. |
| `model_info.json` | Stores numerical input ranges and categorical encoder information. |

The saved model includes:

- RandomOverSampler
- StandardScaler
- Logistic Regression
- Decision threshold
- Plan encoder
- Device encoder
- Input feature column order

These files can be reused in a Streamlit application for predicting customer churn risk.

---

## 🚀 Live Streamlit Application

The trained Machine Learning model has been deployed using Streamlit, allowing users to interact with the application and predict customer churn.

**Try the live application here:**

🔗 [Netflix Subscriber Churn Prediction – Live App](https://netflix-subscriber-churn-bmruw6kfnsfgicdme7xfdz.streamlit.app/)

### Application Features
- Enter customer details through an interactive interface.
- Predict whether a customer is likely to churn.
- View the model's prediction based on customer information.


---

## 💡 Key Business Insights

- Customer engagement and satisfaction are useful indicators for understanding churn patterns.
- Customers with lower satisfaction and lower engagement may require additional attention.
- Class imbalance significantly affects churn prediction.
- Recall is important because failing to identify potential churners can result in lost subscribers.
- Logistic Regression and tuned SVM achieved relatively similar performance.
- The model has limited predictive strength, so its predictions should be treated as approximate churn risk indicators rather than guaranteed outcomes.

---

## 🛠️ Technologies and Libraries Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Development Environment | Jupyter Notebook |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib |
| Preprocessing | LabelEncoder, StandardScaler |
| Machine Learning | Scikit-learn |
| Imbalanced Data Handling | Imbalanced-learn |
| Boosting Algorithm | XGBoost |
| Model Optimization | GridSearchCV |
| Model Evaluation | Confusion Matrix, ROC-AUC, Precision, Recall, F1-Score |
| Model Saving | Joblib, JSON |

---

## 🚀 How to Run This Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/AdityaGavali1402/netflix-subscriber-churn.git
```

### Step 2: Navigate to the ML Folder

```bash
cd netflix-subscriber-churn/Part-3-Machine-Learning
```

### Step 3: Install Dependencies

```bash
pip install -r ../../requirements.txt
```

Alternatively, install the required libraries directly:

```bash
pip install pandas numpy matplotlib scikit-learn imbalanced-learn xgboost joblib jupyter
```

### Step 4: Open Jupyter Notebook

```bash
jupyter notebook
```

### Step 5: Run the Notebook

Open:

`Netflix ML.ipynb`

Make sure `Netflix_Cleaned_Dataset.csv` is available at the file path specified in the notebook.

Run the notebook cells sequentially to reproduce the complete Machine Learning workflow.

---

## 📁 Project Structure

```text
Part-3-Machine-Learning/
│
├── README.md
├── Netflix ML.ipynb
├── Netflix_Churn_ML.pptx
├── churn_model.joblib
└── model_info.json
```

---

## 🔮 Future Enhancements

- Experiment with Deep Learning models for churn prediction.
- Improve model performance with additional relevant customer data.
- Explore advanced feature engineering techniques.
- Deploy the trained model using Streamlit.
- Integrate churn predictions into an interactive Power BI dashboard.
- Develop customer retention strategies using predicted churn risk.

---

## 👨‍💻 Author

**Aditya Gavali**

- GitHub: [AdityaGavali1402](https://github.com/AdityaGavali1402)
- LinkedIn: Aditya Gavali

⭐ If you find this project useful, feel free to explore the repository and share your feedback.

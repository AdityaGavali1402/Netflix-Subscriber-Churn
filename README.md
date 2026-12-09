# Netflix Subscriber Churn: End-to-End Data Pipeline

## 📌 Project Overview

This project focuses on analyzing Netflix subscriber churn and developing an end-to-end data pipeline using Data Analytics, SQL, Machine Learning, Deep Learning, Excel, and Power BI.

The project uses a single Netflix subscriber churn dataset and gradually transforms raw, uncleaned data into meaningful business insights and predictive models.

## 🎯 Project Objectives

- Clean and preprocess the raw dataset.
- Perform Exploratory Data Analysis (EDA) to identify patterns and trends.
- Use SQL to answer business-related questions.
- Build and evaluate Machine Learning models to predict customer churn.
- Explore Deep Learning approaches for churn prediction.
- Perform additional analysis using Excel.
- Develop an interactive Power BI dashboard.

## 🗂️ Project Roadmap

| Part | Project Stage | Status |
|---|---|---|
| Part 1 | Exploratory Data Analysis (EDA) | ✅ Completed |
| Part 2 | SQL Analysis | ✅ Completed |
| Part 3 | Machine Learning | ✅ Completed |
| Part 4 | Deep Learning | 🔄 Upcoming |
| Part 5 | Excel Analysis | 🔄 Upcoming |
| Part 6 | Power BI Dashboard | 🔄 Upcoming |

---

# 📊 Part 1: Exploratory Data Analysis (EDA)

## Problem Statement

Customer churn is an important challenge for subscription-based streaming platforms. Understanding customer engagement, satisfaction, subscription plans, and viewing behavior can help identify patterns associated with customers leaving the service.

## Dataset Information

- Dataset: `Netflix_Churn_Prediction.csv`
- Original records: 1,200
- Columns: 9
- Duplicate records removed: 24
- Records after duplicate removal: 1,176

### Dataset Columns

1. Customer_ID
2. Age
3. Tenure_Months
4. Watch_Hours
5. Login_Frequency
6. Plan
7. Device
8. Satisfaction_Score
9. Churn

## Data Cleaning and Preprocessing

The raw dataset contained inconsistent text formats, missing values, duplicate records, and invalid numerical values.

The following steps were performed:

- Checked and removed duplicate records.
- Handled missing values in numerical and categorical columns.
- Extracted numerical values from inconsistent text formats.
- Identified invalid values and handled outliers.
- Standardized subscription plan and device categories.
- Normalized churn labels into consistent categories.
- Prepared the cleaned dataset for analysis.

## Exploratory Data Analysis

The analysis included:

- Univariate analysis of numerical variables.
- Univariate analysis of categorical variables.
- Churn distribution analysis.
- Satisfaction score versus churn analysis.
- Subscription plan versus churn analysis.
- Watch hours and login frequency analysis.
- Correlation heatmap of numerical variables.

## Key Findings

- Overall churn rate: Approximately 15.2% among 1,152 subscribers with known churn status.
- Customer retention: 977 subscribers stayed, while 175 subscribers churned.
- Customer satisfaction: Churned customers had lower average satisfaction scores than retained customers.
- Customer engagement: Churned customers showed lower average watch hours and login frequency.
- Subscription plans: Churn percentages varied across subscription plans.
- Data quality: Data cleaning was essential because the original columns contained inconsistent formats and invalid values.

## Business Insights

- Lower satisfaction may indicate an increased risk of customer churn.
- Lower viewing activity and login frequency can help identify potentially disengaged subscribers.
- Comparing churn rates across subscription plans may help identify areas for further investigation.
- These findings can support future customer retention analysis and predictive modeling.

---

# 🗄️ Part 2: SQL Analysis

## Problem Statement

Real-world teams store customer data in databases, so answering business questions about churn requires SQL. This part loads the cleaned dataset from Part 1 into MySQL and answers 10 business questions about customers, devices, plans, engagement, and churn.

## Database Information

- Database: `Netflix_Project`
- Table: `Customers`
- Records: 1,176
- Columns: 9

### Business Questions Answered

1. How big is our customer base and what is the average customer like?
2. Which Premium customers use a TV and gave the top satisfaction score?
3. Which device gives the happiest customers?
4. Which Plan + Device groups are big enough to matter (120+ customers)?
5. Who are the 5 longest-tenure customers who still churned?
6. How does each customer's watch time compare with their plan average?
7. Which device ranks first for average watch time?
8. How many customers are unhappy, neutral or happy?
9. How much do light, medium and heavy viewers actually watch?
10. What is the churn rate of each plan?

## SQL Skills Practised

- Aggregate functions (COUNT, AVG, ROUND)
- Filtering with WHERE and AND
- GROUP BY and HAVING
- ORDER BY and LIMIT
- Window functions (AVG OVER, RANK)
- CASE WHEN for customer segmentation
- Conditional aggregation for churn rate

## Key Findings

- Customer base: 1,176 subscribers. The average customer is 44 years old, has been subscribed for about 31 months, and watches about 43.5 hours.
- Devices: Tablet users are the happiest (3.00 average satisfaction) and Mobile users the least (2.85).
- Watch time: TV has the highest average watch time (45.71 hours) and Laptop the lowest (41.80).
- Satisfaction levels: 480 customers are unhappy, 273 neutral, and 423 happy.
- Viewer types: 172 light, 631 medium, and 373 heavy viewers, with average satisfaction slightly lower for heavy viewers (2.86).
- Loyal churners: The 5 longest-tenure customers who churned had been subscribed for 58 to 60 months, and 4 of them gave a satisfaction score of 4 or 5.
- Churn rate by plan: Premium 12.19%, Standard 14.74%, and Basic 16.82%.

## Business Insights

- Churn increases as the plan gets cheaper, so Basic subscribers are the highest-risk group.
- Satisfaction needs attention, since unhappy customers outnumber happy ones.
- Even long-tenure and highly satisfied customers can churn, so retention efforts should not focus only on unhappy users.
- These queries create a base for the predictive modeling stages.

---

# 🤖 Part 3: Machine Learning

## Problem Statement

Customer churn can negatively impact subscription-based businesses. Identifying customers who are likely to leave Netflix can help businesses develop better customer retention strategies.

In this stage, Machine Learning classification algorithms are implemented to predict whether a subscriber will stay or churn based on customer demographics, subscription details, satisfaction, and engagement patterns.

## Dataset Information

- Dataset: `Netflix_Cleaned_Dataset.csv`
- Original cleaned records: 1,176
- Records with missing churn labels: 24
- Records used for model training and evaluation: 1,152
- Input features: 7
- Target variable: `Churn`

### Input Features

- Age
- Tenure_Months
- Watch_Hours
- Login_Frequency
- Plan
- Device
- Satisfaction_Score

### Target Variable

- 0 = No Churn (Customer Stayed)
- 1 = Churn (Customer Left)

## Machine Learning Workflow

The following steps were implemented:

1. Loaded the cleaned dataset from Part 1.
2. Checked missing values and handled missing target labels.
3. Removed 24 records with unknown churn status.
4. Encoded categorical variables using LabelEncoder.
5. Removed Customer_ID because it is an identifier, not a predictive feature.
6. Separated independent variables (X) and dependent variable (y).
7. Split the dataset into training and testing sets (80:20).
8. Handled class imbalance using RandomOverSampler.
9. Applied StandardScaler to scale numerical and encoded features.
10. Built and trained seven classification models.
11. Evaluated models using classification metrics.
12. Performed 5-fold Stratified Cross-Validation.
13. Performed feature engineering and evaluated additional features.
14. Applied Hyperparameter Tuning using GridSearchCV.
15. Selected the final model and evaluated the decision threshold.
16. Saved the final trained model for future deployment.

## Classification Algorithms Implemented

Seven Machine Learning classification algorithms were implemented and compared.

| Algorithm | Description |
|---|---|
| K-Nearest Neighbors (KNN) | Classifies customers based on their nearest neighbors. |
| Naive Bayes | Uses probability and Bayes' theorem for classification. |
| Support Vector Machine (SVM) | Finds an optimal decision boundary between classes. |
| Logistic Regression | Predicts the probability of customer churn. |
| Decision Tree | Uses decision rules to classify customers. |
| Random Forest | Combines multiple decision trees for prediction. |
| XGBoost | Uses gradient boosting to improve classification performance. |

## Model Evaluation Metrics

Since the dataset contains an imbalanced target variable, accuracy alone is not sufficient for evaluating model performance.

The following metrics were used:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix
- ROC-AUC Score

## Cross-Validation

Implemented 5-Fold Stratified Cross-Validation to evaluate model performance more reliably.

### Cross-Validation Results

| Model | Mean ROC-AUC |
|---|---:|
| Logistic Regression | 0.721 |
| Naive Bayes | 0.704 |
| SVM | 0.701 |
| KNN | 0.619 |

The top three models showed relatively similar performance.

## Feature Engineering

Tested three additional features:

- Watch_per_Login
- Watch_per_Month
- Low_Engagement

The newly engineered features did not improve cross-validation ROC-AUC for the tested models. Therefore, they were not included in the final model.

## Hyperparameter Tuning

Used GridSearchCV to optimize Logistic Regression and SVM.

### Best Hyperparameters

**Logistic Regression**
- Best C: 0.001
- Cross-validation ROC-AUC: 0.721

**Support Vector Machine**
- Best C: 0.1
- Best Gamma: 0.1
- Cross-validation ROC-AUC: 0.732

The tuned SVM improved its cross-validation score from 0.701 to 0.732.

## Final Model Evaluation

Logistic Regression and tuned SVM were evaluated on the independent test dataset.

| Evaluation Metric | Logistic Regression | Tuned SVM |
|---|---:|---:|
| Precision | 0.226 | 0.237 |
| Recall | 0.600 | 0.629 |
| F1-Score | 0.328 | 0.344 |
| ROC-AUC | 0.665 | 0.671 |

### Final Model Selection

Logistic Regression was selected for deployment because it offers simpler implementation and directly provides churn risk scores.

Although tuned SVM performed slightly better on the test set, the difference was small.

### Final Model Performance

- Model: Logistic Regression
- Cross-validation ROC-AUC: 0.721
- Test ROC-AUC: 0.665
- Test Precision: 0.226
- Test Recall: 0.600
- Test F1-Score: 0.328
- Decision Threshold: 0.50

## Model Saving and Deployment Preparation

The final Logistic Regression pipeline was trained using all 1,152 labelled records.

The following files were generated:

- `churn_model.joblib` – Contains the trained model pipeline, threshold, encoders, and feature column order.
- `model_info.json` – Contains numerical input ranges and categorical encoder information.

The saved model can be reused for future predictions and Streamlit application deployment.


## 🚀 Live Streamlit Application

The trained Machine Learning model has been deployed using Streamlit, allowing users to interact with the application and predict customer churn.

**Try the live application here:**

🔗 [Netflix Subscriber Churn Prediction – Live App]([YOUR_STREAMLIT_URL](https://netflix-subscriber-churn-bmruw6kfnsfgicdme7xfdz.streamlit.app/))

### Application Features
- Enter customer details through an interactive interface.
- Predict whether a customer is likely to churn.
- View the model's prediction based on customer information.


## Key Business Insights

- Customer engagement and satisfaction are useful indicators for understanding churn behavior.
- Class imbalance significantly affects model performance.
- Recall is important because missing potential churners can result in lost subscribers.
- Logistic Regression and SVM performed relatively similarly.
- The dataset provides a limited predictive signal, so predictions should be treated as approximate churn risk indicators rather than reliable guarantees.

---

# 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Database | MySQL, MySQL Workbench |
| Machine Learning | Scikit-learn, XGBoost |
| Data Preprocessing | LabelEncoder, StandardScaler |
| Imbalanced Data Handling | Imbalanced-learn |
| Model Evaluation | Confusion Matrix, Precision, Recall, F1-Score, ROC-AUC |
| Model Saving | Joblib |
| Development Environment | Jupyter Notebook |
| Upcoming Technologies | Deep Learning, Microsoft Excel, Power BI |

---

# 📁 Project Structure

```text
netflix-subscriber-churn/
│
├── README.md
├── requirements.txt
├── .streamlit/
│   └── config.toml
│
├── data/
│
├── Part-1-EDA/
├── Part-2-SQL/
│
├── Part-3-ML/
│   ├── README.md
│   ├── Netflix ML.ipynb
│   ├── Netflix_Churn_ML.pptx
│   └── app/
│       ├── app.py
│       ├── churn_model.joblib
│       ├── model_info.json
│       └── requirements.txt
│
├── Part-4-Deep-Learning/
├── Part-5-Excel/
└── Part-6-Power-BI/
```

---

# 🚀 How to Run the Project

## Part 1: EDA

1. Clone or download this repository.
2. Install the required Python libraries:

```bash
pip install pandas numpy matplotlib seaborn jupyter
```

3. Open Jupyter Notebook:

```bash
jupyter notebook
```

4. Navigate to the Part-1-EDA folder.
5. Open `Netflix_EDA_Project.ipynb` and run the notebook cells.

## Part 2: SQL

1. Install MySQL and MySQL Workbench.
2. Open `Part-2-SQL/Netflix_churn_analysis.sql` in MySQL Workbench.
3. Run the first section to create the Netflix_Project database and the Customers table.
4. Import the cleaned dataset from Part 1 into the Customers table using the Table Data Import Wizard.
5. Run the 10 queries one by one and compare the outputs.

## Part 3: Machine Learning

1. Install the required Python libraries:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn imbalanced-learn xgboost joblib jupyter
```

2. Navigate to the `Part-3-Machine-Learning` folder.
3. Make sure `Netflix_Cleaned_Dataset.csv` is available at the dataset path specified in the notebook.
4. Open Jupyter Notebook:

```bash
jupyter notebook
```

5. Open `Netflix ML.ipynb`.
6. Run the notebook cells sequentially.
7. The notebook trains and evaluates seven classification models.
8. After completing the workflow, the final model and model information files are saved.

---

# 🔮 Future Enhancements

- Implement Deep Learning models for customer churn prediction.
- Experiment with neural network architectures.
- Perform additional customer analysis using Microsoft Excel.
- Develop an interactive Power BI dashboard.
- Enhance the deployed Streamlit application with additional features.
- Explore advanced customer retention strategies.
- Combine all stages into a complete end-to-end analytical workflow.

---

# 👨‍💻 Author

**Aditya Gavali**

- GitHub: [AdityaGavali1402](https://github.com/AdityaGavali1402)
- LinkedIn: Aditya Gavali

⭐ If you find this project useful, feel free to explore the repository as the remaining stages are added.

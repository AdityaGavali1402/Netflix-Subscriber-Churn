# Netflix Subscriber Churn: End-to-End Data Pipeline

## 📌 Project Overview
This project focuses on analyzing Netflix subscriber churn and developing an end-to-end data pipeline using data analytics, SQL, machine learning, deep learning, Excel, and Power BI.

The project uses a single Netflix subscriber churn dataset and gradually transforms raw, uncleaned data into meaningful business insights and predictive models.

## 🎯 Project Objectives
* Clean and preprocess the raw dataset.
* Perform Exploratory Data Analysis (EDA) to identify patterns and trends.
* Use SQL to answer business-related questions.
* Build machine learning and deep learning models to predict customer churn.
* Perform additional analysis using Excel.
* Develop an interactive Power BI dashboard.

## 🗂️ Project Roadmap

| Part | Project Stage | Status |
|------|---------------|--------|
| Part 1 | Exploratory Data Analysis (EDA) | ✅ Completed |
| Part 2 | SQL Analysis | ✅ Completed |
| Part 3 | Machine Learning | 🔄 Upcoming |
| Part 4 | Deep Learning | 🔄 Upcoming |
| Part 5 | Excel Analysis | 🔄 Upcoming |
| Part 6 | Power BI Dashboard | 🔄 Upcoming |

---

## 📊 Part 1: Exploratory Data Analysis (EDA)

### Problem Statement
Customer churn is an important challenge for subscription-based streaming platforms. Understanding customer engagement, satisfaction, subscription plans, and viewing behavior can help identify patterns associated with customers leaving the service.

### Dataset Information
* **Dataset:** Netflix_Churn_Prediction.csv
* **Original records:** 1,200
* **Columns:** 9
* **Duplicate records removed:** 24
* **Records after duplicate removal:** 1,176

### Dataset Columns
* Customer_ID
* Age
* Tenure_Months
* Watch_Hours
* Login_Frequency
* Plan
* Device
* Satisfaction_Score
* Churn

### Data Cleaning and Preprocessing
The raw dataset contained inconsistent text formats, missing values, duplicate records, and invalid numerical values.

The following steps were performed:
* Checked and removed duplicate records.
* Handled missing values in numerical and categorical columns.
* Extracted numerical values from inconsistent text formats.
* Identified invalid values and handled outliers.
* Standardized subscription plan and device categories.
* Normalized churn labels into consistent categories.
* Prepared the cleaned dataset for analysis.

### Exploratory Data Analysis
The analysis included:
* Univariate analysis of numerical variables.
* Univariate analysis of categorical variables.
* Churn distribution analysis.
* Satisfaction score versus churn analysis.
* Subscription plan versus churn analysis.
* Watch hours and login frequency analysis.
* Correlation heatmap of numerical variables.

### Key Findings
* **Overall churn rate:** Approximately 15.2% among 1,152 subscribers with known churn status.
* **Customer retention:** 977 subscribers stayed, while 175 subscribers churned.
* **Customer satisfaction:** Churned customers had lower average satisfaction scores than retained customers.
* **Customer engagement:** Churned customers showed lower average watch hours and login frequency.
* **Subscription plans:** Churn percentages varied across subscription plans.
* **Data quality:** Data cleaning was essential because the original columns contained inconsistent formats and invalid values.

### Business Insights
* Lower satisfaction may indicate an increased risk of customer churn.
* Lower viewing activity and login frequency can help identify potentially disengaged subscribers.
* Comparing churn rates across subscription plans may help identify areas for further investigation.
* These findings can support future customer retention analysis and predictive modeling.

---

## 🗄️ Part 2: SQL Analysis

### Problem Statement
Real-world teams store customer data in databases, so answering business questions about churn requires SQL. This part loads the cleaned dataset from Part 1 into MySQL and answers 10 business questions about customers, devices, plans, engagement, and churn.

### Database Information
* **Database:** Netflix_Project
* **Table:** Customers
* **Records:** 1,176 (cleaned dataset from Part 1)
* **Columns:** 9 (Customer_ID, Age, Tenure_Months, Watch_Hours, Login_Frequency, Plan, Device, Satisfaction_Score, Churn)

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

### SQL Skills Practised
* Aggregate functions (COUNT, AVG, ROUND)
* Filtering with WHERE and AND
* GROUP BY and HAVING
* ORDER BY and LIMIT
* Window functions (AVG OVER, RANK)
* CASE WHEN for customer segmentation
* Conditional aggregation for churn rate

### Key Findings
* **Customer base:** 1,176 subscribers. The average customer is 44 years old, has been subscribed for about 31 months, and watches about 43.5 hours.
* **Devices:** Tablet users are the happiest (3.00 average satisfaction) and Mobile users the least (2.85). TV has the highest average watch time (45.71 hours) and Laptop the lowest (41.80).
* **Satisfaction levels:** 480 customers are unhappy, 273 neutral, and 423 happy.
* **Viewer types:** 172 light, 631 medium, and 373 heavy viewers, with average satisfaction slightly lower for heavy viewers (2.86).
* **Loyal churners:** The 5 longest-tenure customers who churned had been subscribed for 58 to 60 months, and 4 of them gave a satisfaction score of 4 or 5.
* **Churn rate by plan:** Premium 12.19%, Standard 14.74%, and Basic 16.82%.

### Business Insights
* Churn increases as the plan gets cheaper, so Basic subscribers are the highest-risk group.
* Satisfaction needs attention, since unhappy customers outnumber happy ones.
* Even long-tenure and highly satisfied customers can churn, so retention efforts should not focus only on unhappy users.
* These queries create a base for the predictive modeling stages.

---

## 🛠️ Technology Stack
* **Programming Language:** Python
* **Data Manipulation:** Pandas, NumPy
* **Data Visualization:** Matplotlib, Seaborn
* **Database:** MySQL, MySQL Workbench
* **Development Environment:** Jupyter Notebook
* **Upcoming Technologies:** Machine Learning, Deep Learning, Microsoft Excel, Power BI

## 📁 Project Structure
```text
netflix-subscriber-churn/
│
├── README.md
├── requirements.txt
│
├── data/
│
├── Part-1-EDA/
│   ├── README.md
│   ├── Netflix_EDA_Project.ipynb
│   └── Netflix_Churn_EDA_Final.pptx
│
├── Part-2-SQL/
│   ├── README.md
│   ├── Netflix_churn_analysis.sql
│   ├── Netflix_SQL_Project.pptx
│
├── Part-3-Machine-Learning/
├── Part-4-Deep-Learning/
├── Part-5-Excel/
└── Part-6-Power-BI/
```

## 🚀 How to Run the Project

### Part 1: EDA
1. Clone or download this repository.
2. Install the required Python libraries:
   ```bash
   pip install pandas numpy matplotlib seaborn jupyter
   ```
3. Open Jupyter Notebook:
   ```bash
   jupyter notebook
   ```
4. Navigate to the `Part-1-EDA` folder.
5. Open `Netflix_EDA_Project.ipynb` and run the notebook cells.

### Part 2: SQL
1. Install MySQL and MySQL Workbench.
2. Open `Part-2-SQL/Netflix_churn_analysis.sql` in MySQL Workbench.
3. Run the first section to create the `Netflix_Project` database and the `Customers` table.
4. Import the cleaned dataset from Part 1 into the `Customers` table using the Table Data Import Wizard.
5. Run the 10 queries one by one and compare the outputs.

## 🔮 Future Enhancements
* Build and evaluate machine learning classification models.
* Explore deep learning approaches for churn prediction.
* Create an Excel-based analytical report.
* Develop an interactive Power BI dashboard.
* Combine all stages into a complete end-to-end analytical workflow.

## 👨‍💻 Author
**Aditya Gavali**

* GitHub: [AdityaGavali1402](https://github.com/AdityaGavali1402)
* LinkedIn: [Aditya Gavali](https://www.linkedin.com/in/aditya-gavali-5b245b343/)

⭐ If you find this project useful, feel free to explore the repository as the remaining stages are added.

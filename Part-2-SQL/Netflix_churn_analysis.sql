####### Netflix Subscriber Churn Analysis #######

## CREATING DATABASE
CREATE DATABASE IF NOT EXISTS Netflix_Project;
USE Netflix_Project;

## CREATING TABLE
CREATE TABLE Customers (
    Customer_ID VARCHAR(10),
    Age DECIMAL(5,1),
    Tenure_Months DECIMAL(5,1),
    Watch_Hours DECIMAL(5,1),
    Login_Frequency DECIMAL(5,1),
    Plan VARCHAR(10),
    Device VARCHAR(10),
    Satisfaction_Score DECIMAL(5,1),
    Churn VARCHAR(3)
);

-- =========================================================================================
-- Q1. How big is our customer base and what is the average customer like?
SELECT COUNT(*) AS Total_Customers,
       ROUND(AVG(Age), 1) AS Avg_Age,
       ROUND(AVG(Tenure_Months), 1) AS Avg_Tenure_Months,
       ROUND(AVG(Watch_Hours), 2) AS Avg_Watch_Hours
FROM Customers;
-- =========================================================================================

-- Q2. Which Premium customers use a TV and gave the top satisfaction score?
SELECT Customer_ID, Age, Tenure_Months, Watch_Hours
FROM Customers
WHERE Plan = 'Premium'
  AND Device = 'TV'
  AND Satisfaction_Score = 5;
  -- ========================================================================================

-- Q3. Which device gives the happiest customers?
SELECT Device,
       COUNT(*) AS Customers,
       ROUND(AVG(Satisfaction_Score), 2) AS Avg_Satisfaction
FROM Customers
GROUP BY Device
ORDER BY Avg_Satisfaction DESC;
-- =========================================================================================

-- Q4. Which Plan + Device groups are big enough to matter (120+ customers)?
SELECT Plan, Device, COUNT(*) AS Customers
FROM Customers
GROUP BY Plan, Device
HAVING COUNT(*) >= 120;
-- =========================================================================================

-- Q5. Who are the 5 longest-tenure customers who still churned?
SELECT Customer_ID, Plan, Device, Tenure_Months, Satisfaction_Score
FROM Customers
WHERE Churn = 'Yes'
ORDER BY Tenure_Months DESC, Satisfaction_Score DESC
LIMIT 5;
-- =========================================================================================

-- Q6. How does each customer's watch time compare with their plan average?
SELECT Customer_ID, Plan, Watch_Hours,
       ROUND(AVG(Watch_Hours) OVER (PARTITION BY Plan), 2) AS Plan_Avg_Watch_Hours
FROM Customers
ORDER BY Customer_ID
LIMIT 10;
-- =========================================================================================

-- Q7. Which device ranks first for average watch time?
SELECT Device,
       ROUND(AVG(Watch_Hours), 2) AS Avg_Watch_Hours,
       RANK() OVER (ORDER BY AVG(Watch_Hours) DESC) AS Device_Rank
FROM Customers
GROUP BY Device;
-- =========================================================================================

-- Q8. How many customers are unhappy, neutral or happy?
SELECT CASE WHEN Satisfaction_Score <= 2 THEN 'Unhappy'
            WHEN Satisfaction_Score = 3 THEN 'Neutral'
            ELSE 'Happy' END AS Satisfaction_Level,
       COUNT(*) AS Customers
FROM Customers
GROUP BY Satisfaction_Level;
-- =========================================================================================

-- Q9. How much do light, medium and heavy viewers actually watch?
SELECT CASE WHEN Watch_Hours < 20 THEN 'Light Viewer'
            WHEN Watch_Hours < 50 THEN 'Medium Viewer'
            ELSE 'Heavy Viewer' END AS Viewer_Type,
       COUNT(*) AS Customers,
       ROUND(AVG(Satisfaction_Score), 2) AS Avg_Satisfaction
FROM Customers
GROUP BY Viewer_Type;
-- =========================================================================================

-- Q10. What is the churn rate of each plan?
SELECT Plan,
       COUNT(Churn) AS Customers_With_Status,
       SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
       ROUND(100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(Churn), 2) AS Churn_Rate
FROM Customers
GROUP BY Plan;
-- =========================================================================================



# 🧠 Netflix Subscriber Churn Prediction – Deep Learning

## 📌 Project Overview

This project focuses on predicting Netflix subscriber churn using Deep Learning and an Artificial Neural Network (ANN).

The objective is to identify customers who are likely to leave the Netflix subscription service based on their demographics, subscription details, viewing behavior, login frequency, and satisfaction scores.

This is **Part 4** of the Netflix Subscriber Churn: End-to-End Data Pipeline project.

In Part 3, multiple Machine Learning classification algorithms were developed and compared. In this part, an Artificial Neural Network was built using the same cleaned dataset to investigate whether Deep Learning could improve churn prediction performance.

The project also compares the ANN with traditional Machine Learning models to understand which approach performs better on the same test dataset.

## 🎯 Project Objectives

- Prepare the cleaned dataset for Deep Learning.
- Understand the imbalanced target variable.
- Prepare input features for neural network training.
- Design an Artificial Neural Network architecture.
- Train the neural network using multiple epochs.
- Monitor training and validation loss.
- Track training and validation AUC.
- Analyse model performance and learning behaviour.
- Compare Deep Learning performance with Machine Learning models.
- Evaluate the strengths and limitations of the ANN.

---

## 📂 Dataset Information

- **Dataset:** Netflix_Cleaned_Dataset.csv
- **Original cleaned records:** 1,176
- **Records with missing churn labels:** 24
- **Records used for modelling:** 1,152
- **Retained customers:** 977
- **Churned customers:** 175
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

The dataset contains an imbalanced target variable, with fewer churned customers compared to retained customers.

---

## ⚙️ Deep Learning Workflow

The complete Deep Learning process consists of the following steps:

### Step 1: Load the Cleaned Dataset

- Used the cleaned Netflix subscriber dataset prepared in Part 1.
- Loaded the dataset for neural network development.
- Checked the available records and target variable.

### Step 2: Prepare the Data

- Used the labelled customer records for model development.
- Prepared the input features for the neural network.
- Separated the input features and target variable.
- Prepared the data in a numerical format suitable for neural network training.

### Step 3: Understand the Imbalanced Target

The dataset contains:

- Retained customers: 977
- Churned customers: 175

This imbalance is important because a model may perform differently on the majority and minority classes.

### Step 4: Build the Artificial Neural Network

Designed a small Artificial Neural Network with two hidden layers.

The network uses 12 input features and one output neuron for binary classification.

---

## 🧠 Artificial Neural Network Architecture

The ANN consists of the following layers:

| Layer | Neurons | Activation | Additional Details |
|---|---:|---|---|
| Input Layer | 12 | — | Input features |
| Hidden Layer 1 | 16 | ReLU | Dropout: 0.3 |
| Hidden Layer 2 | 8 | ReLU | Dropout: 0.3 |
| Output Layer | 1 | — | Binary classification |

### Network Architecture

```text
Input Layer
12 Features
     |
     ▼
Hidden Layer 1
16 Neurons
ReLU Activation
Dropout (0.3)
     |
     ▼
Hidden Layer 2
8 Neurons
ReLU Activation
Dropout (0.3)
     |
     ▼
Output Layer
1 Neuron
     |
     ▼
Churn Prediction
```

### Important Components

**1. Input Layer**

Receives the prepared customer features as input to the neural network.

**2. Hidden Layers**

The hidden layers learn patterns and relationships between customer features.

**3. ReLU Activation**

ReLU introduces non-linearity and helps the network learn more complex patterns.

**4. Dropout**

Dropout with a rate of 0.3 is used in both hidden layers to help reduce overfitting during training.

**5. Output Layer**

Produces the final output for the binary churn prediction problem.

- `0` – Customer Stayed
- `1` – Customer Churned

### Model Parameters

- Input features: 12
- Hidden layers: 2
- Total neurons: 37
- Trainable parameters: 353

---

## 🏋️ Model Training

The Artificial Neural Network was trained for 100 epochs.

During training, both training and validation performance were monitored.

### Training Details

| Parameter | Value |
|---|---|
| Model | Artificial Neural Network |
| Hidden Layers | 2 |
| Neurons | 16 and 8 |
| Activation Function | ReLU |
| Dropout Rate | 0.3 |
| Training Epochs | 100 |
| Total Parameters | 353 |

### Training Performance

The following metrics were monitored:

- Training Loss
- Validation Loss
- Training AUC
- Validation AUC

### Training Results

| Metric | Result |
|---|---:|
| Training Epochs | 100 |
| Validation AUC | Approximately 0.72 |
| Total Parameters | 353 |

### Key Observations

- Training loss continued to decrease during training.
- Validation loss also showed a decreasing trend.
- Training AUC reached approximately 0.76.
- Validation AUC reached approximately 0.72.
- Early stopping was not triggered because validation AUC continued improving.
- The validation set contained only around 28 churned customers, so its performance estimate may be noisy.

The training results helped understand how the network learned patterns over multiple epochs.

---

## 📊 Model Evaluation

The neural network was evaluated using the same test dataset used for the Machine Learning comparison.

The following metrics were considered:

| Metric | Purpose |
|---|---|
| Accuracy | Measures overall correct predictions. |
| Precision | Measures how many predicted churners actually churned. |
| Recall | Measures how many actual churners were correctly identified. |
| F1-Score | Balances precision and recall. |
| ROC-AUC | Measures the model's ability to distinguish between the two classes. |

---

## 📈 Deep Learning vs Machine Learning

One of the main objectives of this project was to compare the Artificial Neural Network with the Machine Learning models developed in Part 3.

All models were evaluated on the same 231-customer test set using a classification threshold of 0.50.

### Model Performance Comparison

| Model | ROC-AUC | Recall | Precision | F1-Score |
|---|---:|---:|---:|---:|
| Logistic Regression (Deployed) | 0.665 | 0.600 | 0.226 | 0.328 |
| Neural Network (ANN) | 0.616 | 0.400 | 0.187 | 0.255 |
| SVM (Tuned) | 0.671 | 0.629 | 0.237 | 0.344 |
| Naive Bayes | 0.673 | 0.743 | 0.224 | 0.344 |
| XGBoost | 0.667 | 0.400 | 0.311 | 0.350 |
| Random Forest | 0.683 | 0.057 | 0.143 | 0.082 |
| SVM | 0.662 | 0.543 | 0.200 | 0.292 |
| Decision Tree | 0.612 | 0.600 | 0.208 | 0.309 |
| KNN | 0.579 | 0.429 | 0.185 | 0.259 |

### Key Observations

- Random Forest achieved the highest ROC-AUC of 0.683, but its recall was very low.
- Naive Bayes achieved the highest recall of 0.743 among the compared models.
- XGBoost achieved the highest F1-score of 0.350.
- The tuned SVM achieved an ROC-AUC of 0.671.
- The ANN achieved an ROC-AUC of 0.616 and an F1-score of 0.255.
- The ANN performed below the selected Logistic Regression model on all four reported metrics.

---

## 💡 Key Learnings and Conclusion

This project helped me understand that Deep Learning does not always outperform traditional Machine Learning.

Although the ANN achieved a validation AUC of approximately 0.72, its test ROC-AUC was 0.616.

Compared with the selected Logistic Regression model:

| Metric | Logistic Regression | Neural Network |
|---|---:|---:|
| ROC-AUC | 0.665 | 0.616 |
| Recall | 0.600 | 0.400 |
| Precision | 0.226 | 0.187 |
| F1-Score | 0.328 | 0.255 |

The results showed that Logistic Regression performed better than the ANN on the same test dataset.

### My Main Takeaways

- A more complex model does not always produce better results.
- Neural networks require suitable data and architecture to learn useful patterns.
- Training and validation performance should be monitored separately.
- A good validation score does not guarantee equally strong test performance.
- Model selection should depend on actual performance and the problem requirements.

This comparison helped me understand when traditional Machine Learning can be more suitable than Deep Learning.

---

## 🛠️ Technologies and Libraries Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Development Environment | Jupyter Notebook |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib |
| Deep Learning | Artificial Neural Network (ANN) |
| Neural Network Components | ReLU, Dropout, Input and Hidden Layers |
| Model Training | Epochs, Training Loss, Validation Loss |
| Model Evaluation | ROC-AUC, Precision, Recall, F1-Score |
| Model Comparison | Scikit-learn |

---

## 🚀 How to Run This Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/AdityaGavali1402/netflix-subscriber-churn.git
```

### Step 2: Navigate to the Deep Learning Folder

```bash
cd netflix-subscriber-churn/Part-4-Deep-Learning
```

### Step 3: Install Dependencies

```bash
pip install -r ../../requirements.txt
```

### Step 4: Open Jupyter Notebook

```bash
jupyter notebook
```

### Step 5: Run the Notebook

Open the Deep Learning notebook available in this folder.

Make sure `Netflix_Cleaned_Dataset.csv` is available at the file path specified in the notebook.

Run the notebook cells sequentially to reproduce the Deep Learning workflow.

---

## 📁 Project Structure

```text
Part-4-Deep-Learning/
│
├── README.md
├── Netflix_DL.ipynb
└── Netflix_Churn_DL.pptx
```

---

## 🔮 Future Enhancements

- Experiment with different ANN architectures.
- Tune the number of hidden layers and neurons.
- Experiment with different dropout rates.
- Explore class imbalance handling techniques for neural networks.
- Compare ANN performance with other Deep Learning architectures.
- Improve churn prediction using additional customer data.
- Deploy the best-performing model using Streamlit.
- Integrate churn predictions into an interactive Power BI dashboard.

---

## 👨‍💻 Author

**Aditya Gavali**

- GitHub: [AdityaGavali1402](https://github.com/AdityaGavali1402)
- LinkedIn: Aditya Gavali

⭐ If you find this project useful, feel free to explore the repository and share your feedback.

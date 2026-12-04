# AI-Powered E-Commerce Business Intelligence Platform

An end-to-end data analytics and business intelligence project built using the **Olist Brazilian E-Commerce Public Dataset**.

This project demonstrates how raw e-commerce data can be transformed into meaningful business insights using Python, SQL, Machine Learning, Power BI, and Streamlit.

The objective is to analyze sales performance, customer behavior, product categories, geographic distribution, delivery operations, and revenue trends to support data-driven business decisions.

**GitHub Repository:** [AI E-Commerce Analytics](https://github.com/chintansonawala123-sudo/ecommerce-analytics-project-2026)

---

## Technologies Used

- **Python** – Data analysis and application development
- **Pandas and NumPy** – Data manipulation and analysis
- **Matplotlib** – Data visualization
- **SQL and SQLite** – Business data analysis
- **Scikit-learn** – Machine learning and sales forecasting
- **Power BI** – Interactive business dashboards
- **Streamlit** – Interactive business intelligence application
- **OpenAI API** – Prepared integration for AI-powered business insights

---

## Project Features

### 1. Data Cleaning and Preparation

- Inspected and prepared the original Olist datasets.
- Investigated missing values and duplicate records.
- Performed data quality checks.
- Created cleaned datasets for downstream analysis.
- Documented the data cleaning process.

### 2. Sales Performance Analysis

- Monthly and yearly revenue trends.
- Order and sales performance analysis.
- Revenue growth analysis.
- Average Order Value (AOV).
- Delivered sales performance.

### 3. Product and Customer Analysis

- Top-performing product categories.
- Category revenue and pricing analysis.
- Product category Pareto analysis.
- Customer acquisition trends.
- Repeat customer analysis.
- Customer revenue distribution and segmentation.

### 4. Geographic and Delivery Analysis

- State-wise revenue analysis.
- Average delivery time by state.
- Late delivery rate analysis.
- Shipping type performance.
- Same-state versus cross-state delivery comparison.

### 5. SQL Business Analysis

- Created an SQLite analytical database.
- Designed SQL queries to answer business questions.
- Analyzed sales, orders, products, and payments.
- Documented findings in a business analysis report.

The SQLite database is excluded from the GitHub repository because of its file size. It can be recreated locally through the SQL analysis notebook.

### 6. Machine Learning – Sales Forecasting

- Developed and evaluated machine learning forecasting models.
- Compared Random Forest and Gradient Boosting models.
- Evaluated model performance against a previous-month baseline.
- Used walk-forward validation.
- Generated a September 2018 revenue forecast.

**Final feature-engineered Random Forest evaluation:**

| Metric | Random Forest | Previous-Month Baseline |
|---|---:|---:|
| MAE | R$85,280.58 | R$96,930.96 |
| RMSE | R$104,233.66 | R$129,049.98 |

The Random Forest model improved both MAE and RMSE over the baseline in the nine-month walk-forward evaluation.

*Note: The dataset contains only 24 monthly observations, so forecasting results should be interpreted cautiously.*

### 7. Power BI Dashboards

Two interactive dashboard pages were developed:

- **Sales Overview** – Revenue, orders, customers, average order value, and product category performance.
- **Geographic and Delivery Analysis** – State-wise sales, delivery performance, and shipping analysis.

### 8. Streamlit Business Intelligence Application

The application contains eight sections:

1. Sales Overview
2. Customer Analytics
3. Geographic Analysis
4. Delivery Analysis
5. Sales Forecasting
6. AI Business Insights
7. AI Business Analyst
8. Dataset Overview

The two AI-powered sections are temporarily paused because the OpenAI API account currently has no available credits. Their original implementations are backed up separately.

All other dashboard sections are available without OpenAI API credits.

---

## Dashboard Screenshots

### Power BI – Sales Overview
![Power BI Sales Overview](visuals/powerbi_sales_overview.png)

### Power BI – Geographic & Delivery Analysis
![Power BI Geographic and Delivery Analysis](visuals/powerbi_geographic_delivery.png)

### Streamlit – Sales Overview
![Streamlit Sales Overview](visuals/streamlit_sales_overview.png)

### Streamlit – Sales Forecasting
![Streamlit Sales Forecasting](visuals/streamlit_sales_forecasting.png)

---

## Project Structure

```text
AI_Ecommerce_Analytics/
│
├── data/
│   ├── [Original Olist CSV files]
│   └── processed/
│       ├── delivered_sales.csv
│       ├── sales_cleaned.csv
│       ├── orders_cleaned.csv
│       ├── order_items_cleaned.csv
│       ├── payments_cleaned.csv
│       └── products_cleaned.csv
│
├── notebooks/
│   ├── 01_data_inspection.ipynb
│   ├── 02_sales_performance_eda.ipynb
│   ├── 03_product_customer_eda.ipynb
│   ├── 04_geographic_delivery_eda.ipynb
│   ├── 05_sql_business_analysis.ipynb
│   └── 06_sales_forecasting.ipynb
│
├── reports/
│   ├── data_cleaning_report.md
│   ├── product_category_analysis_report.md
│   └── sql_business_analysis_report.md
│
├── visuals/
│   └── [Saved analytical charts]
│
├── app/
│   └── app.py
│
├── notepad/
│   ├── AI Buisiness Insights.txt
│   └── AI Business Analyst.txt
│
├── requirements.txt
├── .gitignore
└

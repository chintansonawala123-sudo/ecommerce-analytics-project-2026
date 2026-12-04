\# AI-Powered E-Commerce Business Intelligence Platform



\## Project Overview



An end-to-end e-commerce analytics project built using the Olist Brazilian E-Commerce Public Dataset.



The project combines data cleaning, exploratory data analysis, SQL business analysis, machine learning-based sales forecasting, Power BI dashboards, and a Streamlit business intelligence application.



The goal is to transform raw e-commerce data into meaningful business insights that support data-driven decision-making.



\## Technologies Used



\- Python

\- Pandas and NumPy

\- Matplotlib

\- SQL and SQLite

\- Scikit-learn

\- Power BI

\- Streamlit

\- OpenAI API integration (prepared; requires API credits)



\## Project Features



\### 1. Data Cleaning and Preparation

\- Inspected and cleaned the original datasets.

\- Investigated missing values and duplicate records.

\- Prepared cleaned datasets for analysis.



\### 2. Sales Performance Analysis

\- Monthly and yearly revenue trends.

\- Order and sales performance.

\- Revenue growth analysis.

\- Average order value.



\### 3. Product and Customer Analysis

\- Top-performing product categories.

\- Category revenue and pricing analysis.

\- Customer acquisition and repeat purchase analysis.

\- Customer revenue trends.



\### 4. Geographic and Delivery Analysis

\- State-wise revenue analysis.

\- Delivery performance analysis.

\- Late delivery rate analysis.

\- Same-state versus cross-state delivery comparison.



\### 5. SQL Business Analysis

\- Created an SQLite database.

\- Built analytical queries to answer business questions.

\- Generated a business analysis report.



\### 6. Sales Forecasting

\- Developed machine learning forecasting models.

\- Compared model performance against a baseline.

\- Evaluated predictions using MAE, RMSE, and MAPE.

\- Generated a September 2018 revenue forecast.



\### 7. Power BI Dashboard

\- Sales Overview dashboard.

\- Geographic and Delivery Analysis dashboard.



\### 8. Streamlit Business Intelligence Application



The application includes eight sections:



1\. Sales Overview

2\. Customer Analytics

3\. Geographic Analysis

4\. Delivery Analysis

5\. Sales Forecasting

6\. AI Business Insights

7\. AI Business Analyst

8\. Dataset Overview



The two AI sections are currently paused because OpenAI API credits are unavailable. Their original implementation is backed up separately.



\## Project Structure



```text

AI\_Ecommerce\_Analytics/

│

├── data/

│   ├── original/

│   └── processed/

│

├── notebooks/

│   ├── 01\_data\_inspection.ipynb

│   ├── 02\_sales\_performance\_eda.ipynb

│   ├── 03\_product\_customer\_eda.ipynb

│   ├── 04\_geographic\_delivery\_eda.ipynb

│   ├── 05\_sql\_business\_analysis.ipynb

│   └── 06\_sales\_forecasting.ipynb

│

├── reports/

├── visuals/

├── app/

│   └── app.py

├── .streamlit/

│   └── secrets.toml

│

├── AI\_Features\_Backup.txt

└── README.md

```



\## How to Run the Streamlit Application



\### 1. Clone the repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

```



\### 2. Open the project directory



```bash

cd AI\_Ecommerce\_Analytics

```



\### 3. Create and activate a virtual environment



```bash

python -m venv venv

venv\\Scripts\\activate

```



\### 4. Install project dependencies



```bash

pip install -r requirements.txt

```



\### 5. Configure API credentials



If enabling the OpenAI-powered features, configure your API key securely in:



```text

.streamlit/secrets.toml

```



Never publish your API key.



\### 6. Start the application



```bash

streamlit run app/app.py

```



\## Important Business Metric Definitions and Limitations



\- Revenue represents product item prices, not profit.

\- The dataset covers a limited historical period.

\- Sales forecasting results are based on a relatively small monthly dataset.

\- Historical forecasting performance does not guarantee future accuracy.

\- AI-generated features require an active OpenAI API account with available API credits.



\## Project Objective



This project demonstrates practical skills in data analytics, data visualization, SQL, machine learning, dashboard development, and AI application integration.



It showcases an end-to-end approach to converting raw business data into analytical insights and interactive business intelligence tools.


# 📊 Customer Intelligence and Analytics Platform
[screen-capture (2).webm](https://github.com/user-attachments/assets/e0af980f-a2b3-4d2d-9a9f-bea74d4e3955)

## Project Overview

The **Customer Intelligence and Analytics Platform** is a Week 1 capstone-style project designed for learners practicing **Pandas, NumPy, Plotly, and Streamlit**.

Participants build a complete analytics dashboard that performs customer transaction data cleaning, exploratory analysis, feature engineering, business insight generation, and interactive dashboard deployment.

## Project Title

**Customer Intelligence and Analytics Platform**

## Skills and Tools

- Python
- Pandas
- NumPy
- Plotly
- Streamlit
- Data Cleaning
- Exploratory Data Analysis
- Feature Engineering
- Business Intelligence
- Dashboard Development

## Project Workflow

```text
Customer Dataset
        ↓
Data Collection
        ↓
Data Cleaning
        ↓
Exploratory Data Analysis
        ↓
Feature Engineering
        ↓
Customer Intelligence Metrics
        ↓
Business Insight Generation
        ↓
Interactive Streamlit Dashboard
        ↓
Report Export
```

## Dataset

The project includes a sample customer transaction dataset:

```text
data/raw/customer_transactions.csv
```

Dataset columns:

| Column | Description |
|---|---|
| InvoiceNo | Invoice number |
| CustomerID | Unique customer ID |
| Product | Purchased product |
| Quantity | Number of units purchased |
| UnitPrice | Price per unit |
| InvoiceDate | Purchase date and time |
| Country | Customer country |

## Features Created

| Feature | Description |
|---|---|
| Revenue | Quantity × Unit Price |
| Year | Purchase year |
| Month | Purchase month |
| Weekday | Purchase weekday |
| Hour | Purchase hour |
| TotalRevenue | Customer lifetime spending |
| TotalOrders | Number of unique orders |
| AverageOrderValue | Revenue per order |
| RecencyDays | Days since last purchase |
| PurchaseFrequency | Orders per customer lifetime |
| CustomerSegment | High Value, Loyal, Recent, Standard |

## Dashboard Pages

### 1. Dashboard
Shows:
- Total revenue
- Total customers
- Total orders
- Average order value
- Total products
- Monthly revenue trend
- Customer segment distribution

### 2. Customer Analytics
Shows:
- Customer feature table
- Revenue distribution
- Recency vs revenue analysis
- Customer segmentation

### 3. Sales Analytics
Shows:
- Daily revenue trend
- Revenue by hour
- Revenue by weekday

### 4. Product Analytics
Shows:
- Product performance table
- Top 10 products by revenue
- Product revenue treemap

### 5. Geographic Analytics
Shows:
- Revenue by country
- Customer distribution by country
- Country-level order analysis

### 6. Business Insights
Shows:
- Top revenue country
- Best performing product
- Highest value customer
- Peak sales month
- Average order value

### 7. Reports
Exports:
- Cleaned customer data CSV
- Customer features CSV
- PDF business report

### 8. About Project
Explains project objectives, workflow, tools, and business use case.

## Folder Structure

```text
customer_intelligence_platform/
│
├── app/
│   ├── app.py
│   ├── pages/
│   │   ├── dashboard.py
│   │   ├── customer_analytics.py
│   │   ├── sales_analytics.py
│   │   ├── product_analytics.py
│   │   ├── geographic_analytics.py
│   │   ├── insights.py
│   │   ├── reports.py
│   │   └── about.py
│   ├── components/
│   │   ├── ui.py
│   │   └── data_loader.py
│   └── assets/
│       └── style.css
│
├── data/
│   ├── raw/
│   │   └── customer_transactions.csv
│   └── processed/
│
├── src/
│   ├── preprocess.py
│   ├── feature_engineering.py
│   ├── analytics.py
│   └── report_generator.py
│
├── outputs/
│   ├── reports/
│   └── charts/
│
├── docs/
├── notebooks/
├── requirements.txt
├── run_app.bat
└── README.md
```

## Installation

Open PowerShell inside the project folder:

```bash
py -m pip install -r requirements.txt
```

## Preprocess Data

```bash
py src\preprocess.py
```

## Build Customer Features

```bash
py src\feature_engineering.py
```

## Run Dashboard

```bash
py -m streamlit run app\app.py
```

Open in browser:

```text
http://localhost:8501
```

## Quick Run on Windows

Double-click:

```text
run_app.bat
```

## Required Libraries

```text
streamlit
pandas
numpy
plotly
openpyxl
reportlab
matplotlib
```

## Learning Outcomes

After completing this project, participants will be able to:

- Load and inspect real-world-style customer data
- Clean missing, duplicate, and invalid values
- Create revenue and customer-level features
- Perform exploratory data analysis
- Generate business insights from data
- Create interactive Plotly charts
- Build and deploy a Streamlit dashboard
- Export cleaned data and reports

## Business Applications

- Customer intelligence
- Sales performance monitoring
- Product performance analysis
- Customer segmentation
- Geographic sales analysis
- Business intelligence reporting
- Executive dashboard development

## Future Enhancements

- Real Online Retail dataset integration
- Customer churn analysis
- RFM segmentation
- Customer lifetime value prediction
- Sales forecasting
- Machine learning recommendation engine
- User authentication
- Cloud deployment

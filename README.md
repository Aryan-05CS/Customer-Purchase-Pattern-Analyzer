
# Customer Purchase Pattern Analyzer

An end-to-end data analytics project that analyzes customer purchasing behavior, identifies valuable customer segments, tracks sales performance, and generates business insights using Python, SQL, Power BI, and Streamlit.

## Project Overview

The Customer Purchase Pattern Analyzer helps understand customer purchasing patterns and business performance through data cleaning, SQL analysis, customer segmentation, and interactive dashboards.

The project transforms raw customer transaction data into meaningful insights that can support business decisions and marketing strategies.

## Project Objectives

- Analyze customer purchasing behavior.
- Identify high-value and repeat customers.
- Measure revenue, orders, and average order value.
- Analyze sales across cities and product categories.
- Understand customer retention and RFM segments.
- Build interactive dashboards for business reporting.
- Generate actionable business recommendations.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| SQLite | Database management and SQL analysis |
| SQL | Business queries and data analysis |
| Streamlit | Interactive web dashboard |
| Plotly | Interactive data visualization |
| Power BI | Business intelligence dashboards |
| Git & GitHub | Version control and project hosting |

## Project Features

### 1. Data Preparation
- Dataset preparation and cleaning.
- Handling missing and inconsistent values.
- Preparing structured data for analysis.

### 2. SQL Analysis
- Customer purchase analysis.
- Revenue and order analysis.
- Sales performance by city and category.
- Customer-level analysis.

### 3. Python Analytics
- KPI calculations.
- Customer segmentation.
- Monthly sales analysis.
- RFM analysis.
- Business insights generation.

### 4. Interactive Streamlit Dashboard
- Key business performance indicators.
- Monthly revenue trends.
- Category performance.
- City-wise sales analysis.
- Payment mode distribution.
- Customer segmentation.
- RFM customer analysis.
- Interactive city, category, and customer segment filters.

### 5. Power BI Dashboards

The project includes the following Power BI dashboard areas:

- Executive Overview
- Customer Insights
- Product Performance
- RFM Analysis
- Customer Retention

### 6. Business Insights

An automated business insights report highlights important performance metrics and customer behavior patterns, along with recommendations for business improvement.

## Key Business Findings

Based on the analyzed dataset:

| Metric | Result |
|---|---:|
| Total Revenue | ₹4,608,049.93 |
| Total Orders | 2,500 |
| Total Customers | 470 |
| Average Order Value | ₹1,843.22 |
| Repeat Purchase Rate | 89.57% |

### Important Insights

- Electronics is the highest-revenue product category.
- Electronics and Fashion together contribute approximately 63.51% of total revenue.
- Jaipur is the highest-revenue city in the analyzed dataset.
- 89.57% repeat purchase rate indicates strong repeat purchasing activity.
- RFM analysis identifies customer groups that may need retention campaigns.

## Project Structure

```text
Customer-Purchase-Pattern-Analyzer/
│
├── data/
│
├── database/
│
├── reports/
│   ├── kpi_summary.csv
│   ├── customer_summary.csv
│   ├── sales_by_city.csv
│   ├── category_performance.csv
│   ├── payment_mode_share.csv
│   ├── monthly_sales.csv
│   ├── rfm_segments.csv
│   └── business_insights_report.md
│
├── src/
│   └── analyze.py
│
├── app.py
├── business_insights.py
├── requirements.txt
└── README.md
```

*Note: Update this structure if your actual project contains additional files or different folder names.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Customer-Purchase-Pattern-Analyzer.git
```

### 2. Navigate to the Project Folder

```bash
cd Customer-Purchase-Pattern-Analyzer
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser, usually at:

```text
http://localhost:8501
```

## Skills Demonstrated

- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- SQL Queries and Database Analysis
- Python Data Analytics
- Customer Segmentation
- RFM Analysis
- Business Intelligence
- Data Visualization
- Dashboard Development
- Business Insights and Recommendations

## Future Improvements

- Add real-time data integration.
- Introduce predictive customer analytics.
- Build customer churn prediction models.
- Add automated report exports.
- Deploy the dashboard to a cloud platform.

## Project Purpose

This project was developed as a practical data analytics portfolio project to demonstrate the application of Python, SQL, Power BI, and data visualization techniques to real-world business problems.

---

**If you find this project useful, feel free to explore the repository.**

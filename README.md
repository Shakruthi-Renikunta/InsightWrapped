# InsightWrapped – Retail Data Analytics Dashboard

## Project Overview
InsightWrapped is an end-to-end retail data analytics project designed to analyse transactional sales data and uncover meaningful business insights. It uses Python for data cleaning, SQL and SQLite for data analysis, and Power BI for interactive dashboard development.

## Objectives
- Analyse overall retail sales performance.
- Identify monthly revenue trends.
- Discover top-performing products.
- Compare revenue across countries.
- Identify high-value and frequent customers.
- Calculate Average Order Value (AOV).

## Tech Stack
- **Programming:** Python
- **Data Processing:** Pandas, NumPy
- **Database:** SQLite
- **Query Language:** SQL
- **Visualization:** Power BI
- **Dataset:** UCI Online Retail Dataset

## Project Structure
```text
InsightWrapped/
├── data/
│   ├── raw/
│   └── processed/
├── python/
│   ├── analysis.py
│   ├── load_database.py
│   ├── run_query.py
│   └── test_data.py
├── sql/
│   └── queries.sql
├── powerbi/
├── screenshots/
├── InsightWrapped.pbix
├── .gitignore
└── README.md
```

## Data Processing
- Loaded the original retail dataset.
- Removed duplicate records.
- Handled missing product descriptions.
- Converted invoice dates into datetime format.
- Separated cancelled invoices.
- Filtered invalid sales records.
- Calculated revenue using Quantity × Price.

## SQL Analysis
The project includes SQL queries for:
1. Total business revenue.
2. Monthly revenue trends.
3. Top 10 products by revenue.
4. Top 10 customers by revenue.
5. Country-wise revenue.

## Key Findings
- **Total Revenue:** 10,271,762.66
- **Total Orders:** 20,951
- **Unique Customers:** 4,312
- **Average Order Value:** 490.28

*These figures represent the full dataset analysis; dashboard values may change when date filters are applied.*

## Power BI Dashboard
The interactive dashboard includes:
- Business Overview KPIs.
- Monthly Revenue Trend.
- Top 10 Products by Revenue.
- Revenue by Country.
- Top 10 Customers by Revenue.
- Top 10 Customers by Order Frequency.
- Customer Revenue vs Order Frequency.
- Average Order Value.
- Interactive Invoice Date slicer.

## How to Run
1. Clone this repository.
2. Install the required Python libraries:
   `py -m pip install pandas numpy openpyxl matplotlib`
3. Download the UCI Online Retail dataset and place the Excel file in `data/raw/`.
4. Run `python/analysis.py`.
5. Run `python/load_database.py`.
6. Run `python/run_query.py`.
7. Open `InsightWrapped.pbix` in Power BI Desktop.

## Dashboard Preview

### Business Overview
![Business Overview](screenshots/business_overview.png)

### Customer Analysis
![Customer Analysis](screenshots/customer_analysis.png)

## Dataset Source
[UCI Machine Learning Repository – Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail)

## Author
Shakruthi Renikunta
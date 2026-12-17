# Retail Sales Analysis (Data Science / Data Analytics Portfolio Project)

## Project overview
Analyze retail transaction data to understand revenue trends, best-performing product categories, regional sales and sales-channel performance.

**Important:** `retail_sales.csv` is a synthetic practice dataset generated for this portfolio project. It is not real company or customer data. Do not describe the results as real business findings.

## Tools and skills
- Python
- Pandas
- Matplotlib
- SQL
- Exploratory Data Analysis (EDA)
- KPI reporting and business insights
- Optional: Power BI dashboard

## Project questions
1. What is the total revenue and number of orders?
2. Which product category generates the highest revenue?
3. Which region contributes the most revenue?
4. Which sales channel performs better?
5. How does revenue change month by month?
6. Which five products generate the most revenue?

## Files
- `retail_sales.csv` — practice transaction dataset (1,200 rows)
- `analysis.py` — data cleaning, analysis, charts and insight generation
- `sql_queries.sql` — SQL queries for common business questions
- `requirements.txt` — Python libraries
- `outputs/` — generated charts, summary tables and observations after running the script

## How to run (Windows / IDLE)
1. Install Python if it is not already installed.
2. Open Command Prompt in this project folder.
3. Run: `py -m pip install -r requirements.txt`
4. Run: `py analysis.py`
5. Open the `outputs` folder to see the charts and insights.

You can also open `analysis.py` in IDLE and choose Run > Run Module after installing the required libraries.

## Optional Power BI dashboard
Import `retail_sales.csv` into Power BI Desktop. Create:
- Card: Sum of `Revenue_INR`
- Card: Distinct count of `Order_ID`
- Line chart: `Order_Date` vs Sum of `Revenue_INR`
- Bar chart: `Category` vs Sum of `Revenue_INR`
- Bar chart: `Region` vs Sum of `Revenue_INR`
- Donut chart: `Sales_Channel` vs Sum of `Revenue_INR`
Add slicers for `Region`, `Category` and `Sales_Channel`.

## CV description (use after you run and understand the project)
**Retail Sales Analysis | Python, Pandas, SQL, Matplotlib**
- Cleaned and analyzed a 1,200-row retail transaction practice dataset using Python and Pandas.
- Explored revenue trends by month, product category, region and sales channel.
- Wrote SQL queries to calculate KPIs and identify top-performing categories and products.
- Created visualizations and summarized data-driven observations.

Only list tools and tasks you personally completed and can explain in an interview.

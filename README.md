Task 7 — Basic Sales Summary from SQLite using Python

Overview
This task is part of the Data Analyst Internship program.
The goal is to create a small SQLite database with a sales table, insert sample data, run SQL queries inside Python, and visualize the sales summary using Matplotlib.

Project Structure

sales_data.db → SQLite database with sales data

sales_chart.png → Bar chart of revenue by product

Task7_Sales.ipynb → Jupyter Notebook with all steps

README.txt → Project documentation

Tools & Libraries Used

Python 3

SQLite (via sqlite3 module)

Pandas — for reading SQL query results into DataFrames

Matplotlib — for data visualization

Jupyter Notebook — to run and document the code

Database Details
Database name: sales_data.db
Table name: sales
Columns:

product (TEXT) — Product name

quantity (INTEGER) — Units sold

price (REAL) — Price per unit

Steps Performed

Created the SQLite database sales_data.db with a sales table.

Inserted 50+ rows of realistic sales data (e.g., Laptop, Smartphone, Headphones, etc.).

Ran SQL queries inside Python to calculate:

Total quantity sold per product

Total revenue (SUM(quantity * price)) per product

Loaded the SQL query result into a Pandas DataFrame.

Displayed the DataFrame in Jupyter Notebook.

Plotted a bar chart showing revenue per product using Matplotlib.

Saved the chart as sales_chart.png.

Example SQL Query
SELECT
product,
SUM(quantity) AS total_qty,
SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC;

Output

Data Table: Displays all rows in the sales table.

Bar Chart: Shows revenue by product.

Chart File: Saved as sales_chart.png.

How to Run

Clone the repository

Install dependencies: pip install pandas matplotlib

Open Jupyter Notebook: jupyter notebook

Run Task7_Sales.ipynb — it will:

Create and populate the database

Run SQL queries and show results

Generate and save the bar chart

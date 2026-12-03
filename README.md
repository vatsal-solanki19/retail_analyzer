# Retail Sales Data Analyzer

## Project Overview
Retail Sales Data Analyzer is a Python-based data analysis project that helps users explore, clean, analyze, and visualize retail sales data using CSV files.

It uses Pandas, Matplotlib, and Seaborn to perform data analysis and generate meaningful insights from retail sales records.

## Features

### 1. Explore Data
- View the first 5 records.
- View the last 5 records.
- Display the complete dataset.
- Check dataset information.
- View column data types.
- Generate statistical summaries.

### 2. Data Cleaning
- Check missing values.
- Remove records containing missing values.
- Fill missing values with zero.
- Fill numeric columns using mean or median.
- Fill all columns using mode.
- View and remove duplicate records.

### 3. Sales Analysis
- Calculate total sales.
- Calculate average sales.
- Find maximum and minimum sales.
- Calculate total quantity sold.
- Find the most popular product.
- Analyze category-wise sales.
- Analyze product-wise sales.

### 4. Data Visualization
- Category-wise bar chart.
- Sales distribution pie chart.
- Daily sales trend line chart.
- Price vs. sales scatter plot.
- Sales distribution histogram.
- Top 10 products sales chart.

### 5. Generate Sales Report
- Generate a sales summary report.
- Display total records and columns.
- Check missing and duplicate records.
- Display sales statistics.
- Save the report as a text file.

### 6. Export Cleaned Data
- Export cleaned data into a CSV file.
- Choose a custom export filename.

## Technologies Used
- **Python** – Main programming language.
- **Pandas** – Data handling and analysis.
- **Matplotlib** – Data visualization.
- **Seaborn** – Statistical data visualization.
- **Datetime** – Date and time handling.

## Installation

Make sure Python is installed on your computer.

Install the required libraries:

```bash
pip install pandas matplotlib seaborn
```

## How to Run

1. Download or clone the project.
2. Open the project folder in VS Code or another Python editor.
3. Keep your retail sales CSV file ready.
4. Open the terminal.
5. Run the following command:

```bash
python main.py
```

6. Enter your CSV filename when prompted.
7. Select an option from the main menu.

## Supported CSV Columns

The program automatically detects common column names.

| Data | Supported Column Names |
|---|---|
| Sales | sales, total sales, revenue |
| Quantity | quantity, quantity sold, qty |
| Product | product, product name |
| Category | category, product category |
| Date | date, order date |
| Price | price, unit price |

**Note:** Column names must match one of the supported names after conversion to lowercase and removal of surrounding spaces.

## Output Files

The project can generate:

- `Retail_Sales_Report.txt` – Saved sales analysis report.
- `cleaned_sales.csv` – Exported cleaned dataset

## AUTHOR
*VATSAL SOLANKI*`
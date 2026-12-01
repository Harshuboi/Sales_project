# Diwali Sales Data Analysis

A Python data analysis project exploring customer shopping behavior and sales patterns using a Diwali sales dataset.

## Project Overview

This project uses **Pandas**, **NumPy**, **Matplotlib**, and **Seaborn** to clean and analyze sales data and create visualizations.

The analysis focuses on:
- Customer count by gender
- Sales amount by gender
- Sales amount by age group
- Sales amount by state
- Sales amount by product category
- Sales amount by marital status

## Dataset

The script reads the following CSV file:

```text
sales_data (4).csv
```

Place the CSV file in the same directory as the Python script before running the project.

The dataset includes fields such as customer ID, customer name, product ID, gender, age group, age, marital status, state, zone, occupation, product category, number of orders, and amount.

## Data Cleaning

The project performs these data preparation steps:

1. Removes the `Status` and `unnamed1` columns.
2. Removes rows containing missing values.
3. Converts gender codes (`M` and `F`) to `Male` and `Female`.
4. Converts marital status values (`0` and `1`) to `Single` and `Married`.
5. Removes duplicate rows.

## Tools and Libraries

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Installation

Install the required Python libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

## How to Run

1. Clone or download this repository.
2. Place `sales_data (4).csv` in the project folder.
3. Open a terminal in the project folder.
4. Run:

```bash
python Diwali_Sales_Analysis.py
```

The script displays charts for the sales analysis.

## Project Structure

```text
Diwali-Sales-Analysis/
├── Diwali_Sales_Analysis.py
├── sales_data (4).csv
└── README.md
```

## Analysis Summary

The original notebook's conclusion suggests that female customers in the 26–35 age group, particularly from Uttar Pradesh, Maharashtra, and Karnataka, spend more on shopping categories such as food, clothing, footwear, and electronic gadgets.

Please validate this conclusion against the generated charts and dataset before using it in a report or portfolio.

## Author

**Harsh Mishra**

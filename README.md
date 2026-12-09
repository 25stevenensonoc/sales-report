# Sales Report Generator

Turns a raw sales CSV into a summary report, a revenue chart, and an Excel file.

![Example report](sales_report_example.png)

## What it does
- Calculates revenue for every sale
- Ranks products by total revenue
- Totals revenue by month
- Saves `sales_summary.xlsx` (two sheets) and `revenue_chart.png`

## How to use
Install the libraries once:
```
pip install pandas matplotlib openpyxl
```
Then run:
```
python sales_report.py sales.csv
```

Your CSV needs these columns: `date, product, quantity, unit_price`

## Example output
```
Total revenue: $12,253.51
Top product:   Grinder ($5,625.00)
Saved sales_summary.xlsx and revenue_chart.png
```

Need a report built around your own data? Feel free to reach out.

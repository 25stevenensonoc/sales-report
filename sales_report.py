"""Sales Report - turns a raw sales CSV into a summary report and chart.
Usage: python sales_report.py sales.csv
Needs: pip install pandas matplotlib openpyxl
"""
import sys
import pandas as pd
import matplotlib.pyplot as plt

def report(path):
    df = pd.read_csv(path, parse_dates=["date"])
    df["revenue"] = df["quantity"] * df["unit_price"]
    by_product = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
    by_month = df.groupby(df["date"].dt.to_period("M"))["revenue"].sum()
    with pd.ExcelWriter("sales_summary.xlsx") as w:
        by_product.to_frame("revenue").to_excel(w, sheet_name="By Product")
        by_month.to_frame("revenue").to_excel(w, sheet_name="By Month")
    ax = by_month.plot(kind="bar", title="Revenue by Month", color="#2563EB")
    ax.set_ylabel("Revenue ($)"); plt.tight_layout(); plt.savefig("revenue_chart.png")
    print(f"Total revenue: ${df['revenue'].sum():,.2f}")
    print(f"Top product:   {by_product.index[0]} (${by_product.iloc[0]:,.2f})")
    print("Saved sales_summary.xlsx and revenue_chart.png")
    return df, by_product, by_month

if __name__ == "__main__":
    report(sys.argv[1])

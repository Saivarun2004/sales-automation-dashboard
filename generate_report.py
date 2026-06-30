import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("raw_sales.csv", encoding="latin1")
print(df.head())
print(df.columns)
print(df.shape)
df = df.drop_duplicates()
df['ORDERDATE'] = pd.to_datetime(df['ORDERDATE'], errors='coerce')
df = df.dropna(subset=['ORDERDATE', 'SALES'])
print("Cleaned shape:", df.shape)

total_revenue = df['SALES'].sum()
monthly_revenue = df.groupby(df['ORDERDATE'].dt.to_period('M'))['SALES'].sum()
top_products = df.groupby('PRODUCTLINE')['SALES'].sum().sort_values(ascending=False).head(5)

print("Total Revenue:", total_revenue)
print(monthly_revenue)
print(top_products)

monthly_df = monthly_revenue.reset_index()
monthly_df.columns = ['MONTH_ID', 'MSRP']
monthly_df['Pct_Change'] = monthly_df['MSRP'].pct_change()
monthly_df['Flag'] = monthly_df['Pct_Change'] < -0.2
print(monthly_df)

with pd.ExcelWriter("sales_report.xlsx", engine="openpyxl") as writer:
    monthly_df.to_excel(writer, sheet_name="Monthly Summary", index=False)
    top_products.to_excel(writer, sheet_name="Top Products")

plt.figure(figsize=(8,4))
plt.bar(monthly_df['MONTH_ID'].astype(str), monthly_df['MSRP'])
plt.xticks(rotation=45)
plt.title("Monthly Revenue")
plt.tight_layout()
plt.savefig("monthly_revenue_chart.png")
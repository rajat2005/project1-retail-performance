import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def analyze_retail_performance(xlsx_file):
    # 1. Load the dataset
    print(f"Loading dataset: {xlsx_file}")
    df = pd.read_excel(xlsx_file)
    
    # 2. Data Cleaning
    print("\nCleaning data...")
    df = df.dropna(subset=['CustomerID'])
    df = df[df['Quantity'] > 0]
    df = df[df['UnitPrice'] > 0]
    df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df['Month'] = df['InvoiceDate'].dt.month
    df['Year'] = df['InvoiceDate'].dt.year
    
    # Simulate Profit Margin (since it's not in the dataset)
    # Assume a random cost between 40% and 80% of UnitPrice
    np.random.seed(42)
    df['Cost'] = df['UnitPrice'] * np.random.uniform(0.4, 0.8, size=len(df))
    df['Profit'] = df['TotalPrice'] - (df['Cost'] * df['Quantity'])
    
    # 3. Profitability Analysis by Country
    print("\nAnalyzing profitability by country...")
    country_profit = df.groupby('Country')['Profit'].sum().sort_values(ascending=False).head(10)
    plt.figure(figsize=(12, 6))
    country_profit.plot(kind='bar', color='skyblue')
    plt.title('Top 10 Countries by Total Profit', fontsize=16)
    plt.ylabel('Total Profit', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('p1_country_profit.png')
    
    # 4. Seasonal Behavior (Monthly Sales)
    print("\nAnalyzing seasonal behavior...")
    monthly_sales = df.groupby(['Year', 'Month'])['TotalPrice'].sum().reset_index()
    monthly_sales['Period'] = monthly_sales['Year'].astype(str) + '-' + monthly_sales['Month'].astype(str).str.zfill(2)
    plt.figure(figsize=(14, 7))
    sns.lineplot(x='Period', y='TotalPrice', data=monthly_sales, marker='o')
    plt.title('Monthly Sales Trend (Seasonality)', fontsize=16)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('p1_seasonal_trend.png')
    
    # 5. Inventory Turnover (Simulated)
    # Correlation between Quantity Sold and Profitability
    print("\nCalculating correlation...")
    correlation = df[['Quantity', 'Profit']].corr().iloc[0, 1]
    print(f"Correlation between Quantity and Profit: {correlation:.2f}")
    
    # 6. Save Cleaned Data for SQL/Tableau
    df.to_csv('cleaned_retail_data.csv', index=False)
    print("\nCleaned data saved to 'cleaned_retail_data.csv'")

if __name__ == "__main__":
    analyze_retail_performance('online_retail.xlsx')

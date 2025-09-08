import pandas as pd
import os

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
input_csv_path = os.path.join(BASE_DIR, 'data', 'mock_skincare_products.csv')
output_csv_path = os.path.join(BASE_DIR, 'data', 'enhanced_skincare_products.csv')

# Load CSV
df = pd.read_csv(input_csv_path)

# Strip whitespace from column names (optional but safe)
df.columns = df.columns.str.strip()

# Map original columns to simplified names
df.rename(columns={
    'Price (USD)': 'Price',
    'COGS (USD)': 'COGS'
}, inplace=True)

# Calculate Profit Margin (%)
df['Profit Margin (%)'] = ((df['Price'] - df['COGS']) / df['Price']) * 100

# Calculate Sales Velocity (Units/Day)
df['Sales Velocity (Units/Day)'] = df['Volume Sold Last Month'] / 30

# Calculate Stock Efficiency (Units/Day)
df['Stock Efficiency (Units/Day)'] = df['Units in Stock'] / df['Days of Inventory']

# Save enhanced dataset
df.to_csv(output_csv_path, index=False)

print(f'Dataset enhanced and saved as {output_csv_path}')
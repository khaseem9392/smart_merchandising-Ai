import pandas as pd
import json
import logging
import os

# Setup logging
os.makedirs('logs', exist_ok=True)
logging.basicConfig(filename='logs/pipeline.log', level=logging.INFO, format='%(asctime)s - %(message)s')

def normalize(series):
    return (series - series.min()) / (series.max() - series.min())

def load_data():
    # Absolute path to enhanced dataset
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(BASE_DIR, 'data', 'enhanced_skincare_products.csv')
    
    df = pd.read_csv(csv_path)
    # Strip whitespace and rename columns if needed
    df.columns = df.columns.str.strip()
    if 'Price (USD)' in df.columns:
        df.rename(columns={'Price (USD)': 'Price'}, inplace=True)
    if 'COGS (USD)' in df.columns:
        df.rename(columns={'COGS (USD)': 'COGS'}, inplace=True)
    return df

def load_overrides():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    overrides_path = os.path.join(BASE_DIR, 'overrides.json')
    with open(overrides_path, 'r') as f:
        return json.load(f)

def apply_filtering(df):
    return df[(df['Units in Stock'] >= 10) & (df['Days of Inventory'] <= 90)]

def compute_scoring(df):
    df['norm_sales_velocity'] = normalize(df['Sales Velocity (Units/Day)'])
    df['norm_profit_margin'] = normalize(df['Profit Margin (%)'])
    df['norm_stock_efficiency'] = normalize(df['Stock Efficiency (Units/Day)'])
    
    tier_map = {'A': 3, 'B': 2, 'C': 1}
    df['brand_tier_score'] = df['Brand Tier'].map(tier_map)
    
    df['final_score'] = (
        0.4 * df['norm_sales_velocity'] +
        0.2 * df['norm_profit_margin'] +
        0.2 * (df['brand_tier_score'] / 3) +
        0.2 * df['norm_stock_efficiency']
    )
    return df

def apply_overrides(df, overrides, full_df):
    for include_product in overrides.get('include', []):
        if include_product not in df['Product Name'].values:
            product = full_df[full_df['Product Name'] == include_product]
            if not product.empty:
                df = pd.concat([product, df])
    
    for exclude_product in overrides.get('exclude', []):
        df = df[df['Product Name'] != exclude_product]

    return df.head(10)

def export_to_json(df):
    output = df[['Product Name', 'Brand', 'Brand Tier', 'Price', 'final_score']].to_dict(orient='records')
    with open('top_products.json', 'w') as f:
        json.dump(output, f, indent=4)

def main():
    logging.info('Pipeline started.')

    full_df = load_data()
    logging.info(f'Loaded {len(full_df)} products.')

    overrides = load_overrides()

    filtered_df = apply_filtering(full_df)
    logging.info(f'Filtered down to {len(filtered_df)} products after stock and inventory rules.')

    scored_df = compute_scoring(filtered_df)
    logging.info('Scoring applied using sales velocity, profit margin, stock efficiency, and brand tier.')

    top_products = apply_overrides(scored_df.sort_values(by='final_score', ascending=False), overrides, full_df)
    logging.info(f'{len(top_products)} products selected after overrides.')

    export_to_json(top_products)
    logging.info('Top products exported to top_products.json.')

    logging.info('Pipeline finished successfully.')

if __name__ == '__main__':
    main()
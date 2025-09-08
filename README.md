Smart Merchandising Automation System
Overview

This project is a fully-automated merchandising system designed for SkinSeoul, a K-Beauty e-commerce platform. It dynamically ranks and curates skincare products based on sales performance, stock efficiency, profit margins, and brand tiers. The system reduces manual curation, optimizes product placement, and generates a JSON output for frontend integration.

Folder Structure
smart_merchandising/
├── data/
│   ├── mock_skincare_products.csv       # Original dataset
│   ├── enhanced_skincare_products.csv   # Enhanced dataset with calculated fields
├── overrides/
│   └── overrides.json                   # Manual override configuration
├── logs/
│   └── pipeline.log                     # Execution logs
├── output/
│   └── top_products.json                # Final top products JSON
├── src/
│   ├── enhance_dataset.py               # Script to enhance dataset
│   └── product_picker.py                # Main automation pipeline
├── run_pipeline.bat                     # (Optional) Windows batch script to run pipeline
├── requirements.txt                     # Python dependencies
└── README.md                            # Project documentation

Prerequisites

Python 3.x installed on your system.

Install required dependencies:

pip install -r requirements.txt


Ensure the CSV dataset is available in data/mock_skincare_products.csv.

Step 1: Enhance Dataset

Run the enhancement script to add calculated fields:

python src/enhance_dataset.py


What this does:

Adds Profit Margin (%)

Adds Sales Velocity (Units/Day)

Adds Stock Efficiency (Units/Day)

Saves the enhanced dataset as data/enhanced_skincare_products.csv.

Step 2: Run Product Picker Pipeline

Run the main automation script:

python src/product_picker.py


Pipeline Steps:

Load enhanced dataset and overrides.

Filter out-of-stock or slow-moving products.

Compute scoring using:

Sales Velocity

Profit Margin

Stock Efficiency

Brand Tier

Apply manual overrides from overrides/overrides.json.

Select top 10 products based on final score.

Export output/top_products.json.

Log all steps in logs/pipeline.log.

Step 3: Review Output

JSON Output: output/top_products.json

Can be integrated directly into the website for carousels or recommendation widgets.

Sample Output:

[
    {
        "Product Name": "Hydrating Essence",
        "Brand": "BrandA",
        "Brand Tier": "A",
        "Price": 35.99,
        "final_score": 0.93
    }
]

Step 4: Manual Overrides

Edit overrides/overrides.json to include or exclude products:

{
    "include": ["Hydrating Essence"],
    "exclude": ["Expired Serum"]
}

Step 5: Automation (Optional)

Windows: Use run_pipeline.bat to run both scripts in sequence.

Linux/Mac: Schedule a CRON job to run the pipeline daily.

Dependencies

Listed in requirements.txt:

pandas

Notes

Ensure the dataset columns match the scripts.

Adjust scoring weights in product_picker.py to prioritize different business objectives (e.g., conversion vs. profitability).

The system is scalable to multiple merchandising touchpoints (homepage carousel, upsell widgets, checkout recommendations).

Author / Maintainer

Khaseem Vali

import pandas as pd
import os

# 1. Define folders
raw_folder = "dataset/Raw"
cleaned_folder = "dataset/Cleaned"

# 2. Create Cleaned folder if it does not exist
os.makedirs(cleaned_folder, exist_ok=True)

# 3. Define files and their date columns
files = {
    "olist_orders_dataset.csv": [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ],

    "olist_customers_dataset.csv": [],

    "olist_order_items_dataset.csv": [
        "shipping_limit_date"
    ],

    "olist_order_reviews_dataset.csv": [
        "review_creation_date",
        "review_answer_timestamp"
    ],

    "olist_sellers_dataset.csv": [],

    "olist_products_dataset.csv": [],

    "olist_order_payments_dataset.csv": [],

    "product_category_name_translation.csv": []
}

# 4. Process each dataset
for file, date_columns in files.items():

    print("\n----------------------------")
    print("Cleaning:", file)

    # Read original file
    df = pd.read_csv(os.path.join(raw_folder, file))

    # Check original shape
    print("Original Shape:", df.shape)

    # Check exact duplicate rows
    print("Duplicate Rows:", df.duplicated().sum())

    # Check missing values
    print("Missing Values:", df.isnull().sum().sum())

    # Remove unwanted spaces from text columns
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    # Convert date columns
    for col in date_columns:
        df[col] = pd.to_datetime(df[col], errors="coerce")

    # Save cleaned dataset
    output_path = os.path.join(cleaned_folder, file)

    df.to_csv(output_path, index=False)

    print("Cleaned Shape:", df.shape)
    print("Saved:", output_path)

print("\nALL DATASETS PROCESSED SUCCESSFULLY!")

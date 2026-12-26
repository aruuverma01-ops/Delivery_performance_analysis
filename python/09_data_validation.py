
import pandas as pd
import os

raw_folder = "dataset/Raw"
cleaned_folder = "dataset/Cleaned"

files = {
    "olist_orders_dataset.csv": [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ],
    "olist_customers_dataset.csv": [],
    "olist_order_items_dataset.csv": ["shipping_limit_date"],
    "olist_order_reviews_dataset.csv": [
        "review_creation_date",
        "review_answer_timestamp"
    ],
    "olist_sellers_dataset.csv": [],
    "olist_products_dataset.csv": [],
    "olist_order_payments_dataset.csv": [],
    "product_category_name_translation.csv": []
}

for file, date_columns in files.items():

    print("\n------------------------------")
    print("VALIDATING:", file)

    raw_path = os.path.join(raw_folder, file)
    clean_path = os.path.join(cleaned_folder, file)

    # Check whether cleaned file exists
    if not os.path.exists(clean_path):
        print("ERROR: Cleaned file not found!")
        continue

    raw = pd.read_csv(raw_path)
    clean = pd.read_csv(clean_path)

    # Compare dimensions
    print("Raw Shape:", raw.shape)
    print("Cleaned Shape:", clean.shape)

    print("Rows and Columns Match:",
          raw.shape == clean.shape)

    # Check duplicates
    print("Cleaned Duplicate Rows:",
          clean.duplicated().sum())

    # Check missing values
    print("Raw Missing Values:",
          raw.isnull().sum().sum())

    print("Cleaned Missing Values:",
          clean.isnull().sum().sum())

    # Validate date columns
    for col in date_columns:
        converted_dates = pd.to_datetime(
            clean[col], errors="coerce"
        )

        invalid_dates = (
            clean[col].notna() & converted_dates.isna()
        ).sum()

        print(col, "- Invalid Dates:", invalid_dates)

print("\nDATA VALIDATION COMPLETED!")

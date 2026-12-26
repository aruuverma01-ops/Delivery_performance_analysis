
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load datasets
orders = pd.read_csv("dataset/Raw/olist_orders_dataset.csv")
items = pd.read_csv("dataset/Raw/olist_order_items_dataset.csv")
products = pd.read_csv("dataset/Raw/olist_products_dataset.csv")
translation = pd.read_csv(
    "dataset/Raw/product_category_name_translation.csv"
)

# 2. Convert order dates
date_columns = [
    "order_purchase_timestamp",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

# 3. Keep valid delivered orders
delivered = orders[
    (orders["order_status"] == "delivered") &
    (orders["order_purchase_timestamp"].notna()) &
    (orders["order_delivered_customer_date"].notna()) &
    (orders["order_estimated_delivery_date"].notna())
].copy()

# 4. Calculate delivery days
delivered["delivery_days"] = (
    delivered["order_delivered_customer_date"] -
    delivered["order_purchase_timestamp"]
).dt.total_seconds() / 86400

# 5. Calculate delay days
delivered["delay_days"] = (
    delivered["order_delivered_customer_date"] -
    delivered["order_estimated_delivery_date"]
).dt.total_seconds() / 86400

# 6. Combine items with products
item_products = pd.merge(
    items[["order_id", "product_id"]],
    products[["product_id", "product_category_name"]],
    on="product_id",
    how="left"
)

# 7. Add English category names
item_products = pd.merge(
    item_products,
    translation,
    on="product_category_name",
    how="left"
)

# 8. Keep one record per order and category
item_products = item_products.drop_duplicates(
    subset=["order_id", "product_category_name"]
)

# 9. Combine with delivery information
category_data = pd.merge(
    item_products,
    delivered[["order_id", "delivery_days", "delay_days"]],
    on="order_id",
    how="inner"
)

# 10. Group by product category
category_analysis = category_data.groupby(
    "product_category_name_english"
).agg(
    total_orders=("order_id", "nunique"),
    average_delivery_days=("delivery_days", "mean"),
    late_orders=("delay_days", lambda x: (x > 0).sum())
)

# 11. Calculate late percentage
category_analysis["late_percentage"] = (
    category_analysis["late_orders"] /
    category_analysis["total_orders"] * 100
)

category_analysis = category_analysis.dropna().round(2)

# 12. Filter categories with at least 100 orders
eligible = category_analysis[
    category_analysis["total_orders"] >= 100
]

# 13. Find top 10 categories with highest late rate
top_categories = eligible.sort_values(
    by="late_percentage",
    ascending=False
).head(10)

print("TOP 10 PRODUCT CATEGORIES WITH HIGHEST LATE RATE")
print(top_categories)

# 14. Create chart
plt.figure(figsize=(12, 6))

plt.bar(
    top_categories.index,
    top_categories["late_percentage"]
)

plt.xlabel("Product Category")
plt.ylabel("Late Delivery Percentage")
plt.title("Category-wise Late Delivery Performance")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.show()

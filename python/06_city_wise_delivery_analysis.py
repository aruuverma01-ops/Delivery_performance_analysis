
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load both datasets
orders = pd.read_csv("dataset/Raw/olist_orders_dataset.csv")
customers = pd.read_csv("dataset/Raw/olist_customers_dataset.csv")

# 2. Convert date columns
date_columns = [
    "order_purchase_timestamp",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

# 3. Merge orders and customers
df = pd.merge(
    orders,
    customers[["customer_id", "customer_city", "customer_state"]],
    on="customer_id",
    how="left"
)

# 4. Keep valid delivered orders
delivered = df[
    (df["order_status"] == "delivered") &
    (df["order_delivered_customer_date"].notna()) &
    (df["order_estimated_delivery_date"].notna()) &
    (df["customer_city"].notna())
].copy()

# 5. Calculate delivery days
delivered["delivery_days"] = (
    delivered["order_delivered_customer_date"] -
    delivered["order_purchase_timestamp"]
).dt.total_seconds() / 86400

# 6. Calculate delay days
delivered["delay_days"] = (
    delivered["order_delivered_customer_date"] -
    delivered["order_estimated_delivery_date"]
).dt.total_seconds() / 86400

# 7. Group data by city
city_analysis = delivered.groupby("customer_city").agg(
    total_orders=("order_id", "count"),
    late_orders=("delay_days", lambda x: (x > 0).sum()),
    average_delivery_days=("delivery_days", "mean")
)

# 8. Calculate late delivery percentage
city_analysis["late_percentage"] = (
    city_analysis["late_orders"] /
    city_analysis["total_orders"] * 100
)

city_analysis = city_analysis.round(2)

# 9. Show top 10 cities with at least 100 orders
eligible_cities = city_analysis[
    city_analysis["total_orders"] >= 100
]

top_10_cities = eligible_cities.sort_values(
    by="late_percentage",
    ascending=False
).head(10)

print("TOP 10 CITIES WITH HIGHEST LATE DELIVERY RATE")
print(top_10_cities)

# 10. Plot chart
plt.figure(figsize=(12, 6))

plt.bar(
    top_10_cities.index,
    top_10_cities["late_percentage"]
)

plt.xlabel("Customer City")
plt.ylabel("Late Delivery Percentage")
plt.title("Top 10 Cities with Highest Late Delivery Rate")
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

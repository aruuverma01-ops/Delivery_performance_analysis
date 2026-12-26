
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load dataset
orders = pd.read_csv("dataset/Raw/olist_orders_dataset.csv")

# 2. Convert date columns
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

# 4. Calculate delivery days and delay days
delivered["delivery_days"] = (
    delivered["order_delivered_customer_date"] -
    delivered["order_purchase_timestamp"]
).dt.total_seconds() / 86400

delivered["delay_days"] = (
    delivered["order_delivered_customer_date"] -
    delivered["order_estimated_delivery_date"]
).dt.total_seconds() / 86400

# 5. Extract purchase month
delivered["order_month"] = (
    delivered["order_purchase_timestamp"]
    .dt.to_period("M")
    .astype(str)
)

# 6. Group data month-wise
monthly = delivered.groupby("order_month").agg(
    total_orders=("order_id", "count"),
    average_delivery_days=("delivery_days", "mean"),
    late_orders=("delay_days", lambda x: (x > 0).sum()),
    on_time_orders=("delay_days", lambda x: (x <= 0).sum())
)

# 7. Calculate percentages
monthly["late_percentage"] = (
    monthly["late_orders"] / monthly["total_orders"] * 100
)

monthly["on_time_percentage"] = (
    monthly["on_time_orders"] / monthly["total_orders"] * 100
)

monthly = monthly.round(2)

# 8. Display results
print("MONTHLY DELIVERY PERFORMANCE")
print(monthly)

# 9. Create monthly late delivery chart
plt.figure(figsize=(12, 5))

plt.plot(
    monthly.index,
    monthly["late_percentage"],
    marker="o"
)

plt.xlabel("Order Purchase Month")
plt.ylabel("Late Delivery Percentage")
plt.title("Monthly Late Delivery Trend")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.show()

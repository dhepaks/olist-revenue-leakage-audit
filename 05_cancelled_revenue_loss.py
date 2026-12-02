import os
import pandas as pd

folder_path = r"/Users/dhepaksomu/Downloads/olist"

orders = pd.read_csv(os.path.join(folder_path, "olist_orders_dataset.csv"))
items = pd.read_csv(os.path.join(folder_path, "olist_order_items_dataset.csv"))

# 1. Pre-aggregate total value (price + freight) per order
order_val = items.groupby("order_id").agg(
    product_revenue=("price", "sum"),
    freight_revenue=("freight_value", "sum")
).reset_index()

df = orders.merge(order_val, on="order_id", how="left")
df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])
df["quarter"] = df["order_purchase_timestamp"].dt.to_period("Q")

# 2. Check revenue lost by order status (excluding delivered)
non_delivered = df[df["order_status"] != "delivered"]
status_summary = non_delivered.groupby("order_status").agg(
    order_count=("order_id", "count"),
    lost_product_rev=("product_revenue", "sum")
).sort_values("lost_product_rev", ascending=False)

print("=== Direct Revenue Lost by Non-Delivered Status ===")
print(status_summary)

# 3. Check quarterly breakdown of Late + Cancelled orders
df["is_lost_or_late"] = (df["order_status"].isin(["canceled", "unavailable"]))
print("\n=== Cancelled & Unavailable Revenue by Quarter ===")
print(df[df["is_lost_or_late"]].groupby("quarter")["product_revenue"].agg(["count", "sum"]))
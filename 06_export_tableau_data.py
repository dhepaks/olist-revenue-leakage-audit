import os
import pandas as pd

folder_path = r"/Users/dhepaksomu/Downloads/olist"

# 1. Load required tables
orders = pd.read_csv(os.path.join(folder_path, "olist_orders_dataset.csv"))
customers = pd.read_csv(os.path.join(folder_path, "olist_customers_dataset.csv"))
items = pd.read_csv(os.path.join(folder_path, "olist_order_items_dataset.csv"))
products = pd.read_csv(os.path.join(folder_path, "olist_products_dataset.csv"))
cat_trans = pd.read_csv(os.path.join(folder_path, "product_category_name_translation.csv"))
reviews = pd.read_csv(os.path.join(folder_path, "olist_order_reviews_dataset.csv"))

# 2. Translate product categories to English and map to items
products = products.merge(cat_trans, on="product_category_name", how="left")
items_enriched = items.merge(products[["product_id", "product_category_name_english"]], on="product_id", how="left")

# 3. Aggregate items to order level (prevents duplicate rows in Tableau)
order_items_agg = items_enriched.groupby("order_id").agg(
    product_revenue=("price", "sum"),
    freight_revenue=("freight_value", "sum"),
    item_count=("order_item_id", "count"),
    primary_seller_id=("seller_id", "first"),
    primary_category=("product_category_name_english", "first")
).reset_index()

# 4. Aggregate review score to order level
order_reviews_agg = reviews.groupby("order_id")["review_score"].mean().reset_index()

# 5. Merge everything onto the orders table
master = orders.merge(customers[["customer_id", "customer_unique_id", "customer_state"]], on="customer_id", how="left")
master = master.merge(order_items_agg, on="order_id", how="left")
master = master.merge(order_reviews_agg, on="order_id", how="left")

# 6. Format dates & calculate delivery delay metrics
for col in ["order_purchase_timestamp", "order_delivered_customer_date", "order_estimated_delivery_date"]:
    master[col] = pd.to_datetime(master[col])

master["delay_days"] = (
    master["order_delivered_customer_date"] - master["order_estimated_delivery_date"]
).dt.total_seconds() / 86400

master["delivery_status"] = master.apply(
    lambda r: "Cancelled / Unfulfilled" if r["order_status"] in ["canceled", "unavailable"]
    else ("In Progress" if r["order_status"] != "delivered"
    else ("Late Delivery" if r["delay_days"] > 0 else "On-Time Delivery")),
    axis=1
)

# 7. Track customer order sequence (1st order vs Repeat order)
delivered_mask = master["order_status"] == "delivered"
master = master.sort_values(["customer_unique_id", "order_purchase_timestamp"])
master["delivered_order_seq"] = master[delivered_mask].groupby("customer_unique_id").cumcount() + 1

total_deliv = master[delivered_mask].groupby("customer_unique_id")["order_id"].count().rename("customer_total_delivered_orders")
master = master.merge(total_deliv, on="customer_unique_id", how="left")
master["is_repeat_buyer"] = master["customer_total_delivered_orders"] > 1

# 8. Export clean master CSV for Tableau
output_path = os.path.join(folder_path, "olist_tableau_master.csv")
master.to_csv(output_path, index=False)

print("Saved Tableau Master File:", output_path)
print("Total Rows:", len(master), "| Columns:", len(master.columns))
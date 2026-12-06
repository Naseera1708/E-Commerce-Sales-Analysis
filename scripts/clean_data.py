import pandas as pd
import os

# Load the orders dataset
file_path = "data/raw/olist_orders_dataset.csv"
df = pd.read_csv(file_path)

print("Original Dataset Shape:", df.shape)

# Remove duplicate records
df = df.drop_duplicates()

# Convert date columns into datetime format
date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    df[column] = pd.to_datetime(df[column], errors="coerce")

# Handle missing values in date columns
df[date_columns] = df[date_columns].fillna(pd.NaT)

# Save the cleaned dataset
output_path = "data/processed/cleaned_orders.csv"
os.makedirs("data/processed", exist_ok=True)

df.to_csv(output_path, index=False)

print("\nCleaned Dataset Shape:", df.shape)
print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nCleaned dataset saved successfully!")

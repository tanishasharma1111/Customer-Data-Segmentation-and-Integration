#CREATING UNIFIED CUSTOMER PROFILE
# Importing pandas library
import pandas as pd

# Loading datasets
customer_profile_df = pd.read_csv(r"C:\Users\tanis\OneDrive\Desktop\my mini project\customer_profile_dataset.csv")
products_df = pd.read_csv(r"C:\Users\tanis\OneDrive\Desktop\my mini project\products_dataset.csv")
purchase_history_df = pd.read_csv(r"C:\Users\tanis\OneDrive\Desktop\my mini project\purchase_history_dataset.csv")

# Step 1: Merging purchase history with customer profiles on `customer_id`
merged_df = pd.merge(purchase_history_df, customer_profile_df, on="customer_id", how="left")

# Step 2: Merging with product details on `product_id`
merged_df = pd.merge(merged_df, products_df, on="product_id", how="left")

# Removing any duplicates
merged_df = merged_df.drop_duplicates()

# Saving the unified dataset as a CSV
merged_df.to_csv(r"C:\Users\tanis\OneDrive\Desktop\my mini project/unified_customer_profile_dataset2.csv", index=False)
print("file created")
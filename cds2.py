# Import necessary libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset (Replace 'unified_customer_profile_dataset.csv' with your dataset path)
data = pd.read_csv(r"C:\Users\tanis\OneDrive\Desktop\my mini project/unified_customer_profile_dataset")

# Helper function to categorize age groups
def age_group(age):
    if age < 30:
        return 'Young'
    elif 30 <= age <= 40:
        return 'Mid-lifers'
    elif 40 < age <= 60:
        return 'Over-forties'
    else:
        return 'Senior Citizen'

# 1. Age-wise Segmentation
data['age'] = pd.to_datetime('today').year - pd.to_datetime(data['date_of_birth']).dt.year
data['age_group'] = data['age'].apply(age_group)

# Visualization for Age-wise Segmentation
plt.figure(figsize=(10, 5))
data['age_group'].value_counts().plot(kind='bar', color='skyblue')
plt.title('Customer Segmentation by Age')
plt.xlabel('Age Groups')
plt.ylabel('Number of Customers')
plt.show()

# Helper function for Brand Affinity
def brand_affinity(purchase_count):
    if purchase_count < 5:
        return 'Explorer'
    elif 5 <= purchase_count <= 15:
        return 'Moderate'
    else:
        return 'Loyalist'

# 2. Brand Affinity Segmentation
brand_affinity_df = data.groupby('customer_id')['product_id'].count().reset_index(name='purchase_count')
brand_affinity_df['brand_affinity'] = brand_affinity_df['purchase_count'].apply(brand_affinity)

# Visualization for Brand Affinity
plt.figure(figsize=(10, 5))
brand_affinity_df['brand_affinity'].value_counts().plot(kind='bar', color='lightgreen')
plt.title('Customer Segmentation by Brand Affinity')
plt.xlabel('Brand Affinity Segments')
plt.ylabel('Number of Customers')
plt.show()

# Helper function for Spending Behavior
def spending_behavior(total_spent):
    if total_spent < 100:
        return 'Low Spending'
    elif 100 <= total_spent <= 500:
        return 'Moderate Spenders'
    else:
        return 'High Value'

# 3. Spending Behavior Segmentation
spending_behavior_df = data.groupby('customer_id')['total_amount'].sum().reset_index(name='total_spent')
spending_behavior_df['spending_behavior'] = spending_behavior_df['total_spent'].apply(spending_behavior)

# Visualization for Spending Behavior
plt.figure(figsize=(10, 5))
spending_behavior_df['spending_behavior'].value_counts().plot(kind='bar', color='salmon')
plt.title('Customer Segmentation by Spending Behavior')
plt.xlabel('Spending Behavior Segments')
plt.ylabel('Number of Customers')
plt.show()
# Customer-Data-Segmentation-and-Integration
A Python-based data analysis project that integrates customer data from multiple sources and performs comprehensive customer segmentation analysis using demographic, behavioral, and transactional data.

## 📋 Project Overview

This project combines customer profile data, product information, and purchase history to create a unified customer dataset. It then performs multi-dimensional customer segmentation analysis to identify distinct customer groups based on age, brand affinity, and spending behavior.

## ✨ Features

- **Data Integration**: Merges customer profiles, products, and purchase history into a unified dataset
- **Age-based Segmentation**: Categorizes customers into age groups (Young, Mid-lifers, Over-forties, Senior Citizen)
- **Brand Affinity Analysis**: Segments customers based on purchase frequency (Explorer, Moderate, Loyalist)
- **Spending Behavior Analysis**: Classifies customers by total spending (Low Spending, Moderate Spenders, High Value)
- **Data Visualization**: Generates bar charts for each segmentation dimension

## 📊 Dataset Structure

The project uses three main datasets:

1. **customer_profile_dataset.csv**: Contains customer demographic information
   - Fields: customer_id, first_name, last_name, gender, date_of_birth, email, phone_number, signup_date, address, city, state, zip_code

2. **products_dataset.csv**: Contains product information
   - Fields: product_id, product details

3. **purchase_history_dataset.csv**: Contains transaction records
   - Fields: customer_id, product_id, purchase details, total_amount

## 🛠️ Requirements

- Python 3.x
- pandas
- matplotlib

## 📦 Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd "my mini project"
```

2. Install required packages:
```bash
pip install pandas matplotlib
```

## 🚀 Usage

### Step 1: Create Unified Customer Profile

Run the data integration script:
```bash
python customersegmentation.py
```

This script:
- Loads customer profiles, products, and purchase history datasets
- Merges the datasets on `customer_id` and `product_id`
- Removes duplicates
- Exports the unified dataset as `unified_customer_profile_dataset2.csv`

### Step 2: Perform Customer Segmentation Analysis

Run the segmentation analysis script:
```bash
python cds2.py
```

This script:
- Calculates customer age from date of birth
- Performs age-based segmentation
- Analyzes brand affinity based on purchase frequency
- Analyzes spending behavior based on total amount spent
- Generates visualizations for each segmentation type

## 📁 Project Structure

```
.
├── customersegmentation.py          # Data integration script
├── cds2.py                          # Customer segmentation analysis script
├── customer_profile_dataset.csv     # Customer demographic data
├── products_dataset.csv             # Product information
├── purchase_history_dataset.csv     # Transaction history
├── unified_customer_profile_dataset2.csv  # Output: Unified dataset
└── README.md                        # Project documentation
```

## 📈 Segmentation Categories

### Age Groups
- **Young**: Under 30 years
- **Mid-lifers**: 30-40 years
- **Over-forties**: 41-60 years
- **Senior Citizen**: Over 60 years

### Brand Affinity
- **Explorer**: Less than 5 purchases
- **Moderate**: 5-15 purchases
- **Loyalist**: More than 15 purchases

### Spending Behavior
- **Low Spending**: Less than $100
- **Moderate Spenders**: $100-$500
- **High Value**: More than $500

## 📝 Output

The analysis generates:
- A unified customer profile dataset combining all data sources
- Three bar chart visualizations showing the distribution of customers across:
  - Age groups
  - Brand affinity segments
  - Spending behavior categories

## 🔧 Customization

You can modify the segmentation thresholds in `cds2.py`:
- Age group boundaries in the `age_group()` function
- Brand affinity thresholds in the `brand_affinity()` function
- Spending behavior thresholds in the `spending_behavior()` function

## 📄 License

This project is open source and available for educational purposes.

## 👤 Author

Tanisha Sharma

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

---

**Note**: Update the file paths in the scripts to match your local directory structure before running.

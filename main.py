import pandas as pd

# Load Excel dataset
df = pd.read_excel("Dataset for Data Analytics.xlsx")

# Display Dataset Information
print("First 5 Rows:")
print(df.head())
print("\nDataset Info:")
print(df.info())

# Check Missing Values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Remove Duplicate Rows
print("\nDuplicate Rows Before Cleaning:")
print(df.duplicated().sum())
df = df.drop_duplicates()

# Clean Date Column
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Remove Extra Spaces
df.columns = df.columns.str.strip()

# Clean Text Columns
text_columns = ['Product', 'ReferralSource']
for col in text_columns:
    if col in df.columns:
        df[col] = df[col].astype(str)
        df[col] = df[col].str.strip()
        df[col] = df[col].str.title()

# Clean CouponCode Column
df['CouponCode'] = df['CouponCode'].astype(str)

# Remove extra spaces
df['CouponCode'] = df['CouponCode'].str.strip()

# Replace blank values and text nulls
df['CouponCode'] = df['CouponCode'].replace(
    ['', 'nan', 'NaN', 'None'],
    'No Coupon'
)

# Fill actual null values
df['CouponCode'] = df['CouponCode'].fillna('No Coupon')

# Fill Missing Numeric Values
for col in df.select_dtypes(include='number').columns:
    df[col] = df[col].fillna(df[col].mean())

# Fill Remaining Missing Text Values
for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].fillna('Unknown')

# Final Verification
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
print("\nDuplicate Rows After Cleaning:")
print(df.duplicated().sum())
print("\nChecking Date Format:")
print(df['Date'].head())
print("\nTotal Rows:")
print(len(df))

# Save Cleaned Dataset
df.to_excel("cleaned_dataset.xlsx", index=False)
print("\nData cleaning completed successfully!")
print("Cleaned file saved as: cleaned_dataset.xlsx")
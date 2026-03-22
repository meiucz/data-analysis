import pandas as pd

def load_data(file_path):
    """Load sales data from a CSV file."""
    return pd.read_csv(file_path)

def clean_data(df):
    """Clean the sales data."""
    # Convert Date to datetime
    df['Date'] = pd.to_datetime(df['Date'])
    # Ensure Sales is numeric
    df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
    # Fill missing values
    df = df.dropna(subset=['Sales'])
    return df

def calculate_monthly_sales(df):
    """Calculate total sales per month."""
    return df.groupby(df['Date'].dt.strftime('%Y-%m'))['Sales'].sum()

def calculate_category_sales(df):
    """Calculate total sales per category."""
    return df.groupby('Category')['Sales'].sum()

def calculate_region_sales(df):
    """Calculate total sales per region."""
    return df.groupby('Region')['Sales'].sum()

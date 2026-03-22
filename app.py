import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
from src.analysis import *

# Set page configuration
st.set_page_config(page_title="Sales Dashboard", layout="wide")

# Custom Styling (Glassmorphism & Rich Aesthetics)
st.markdown("""
    <style>
    .main {
        background-color: #0f172a;
        color: #f8fafc;
    }
    .stMetric {
        background: rgba(255, 255, 255, 0.05);
        padding: 15px;
        border-radius: 10px;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    h1, h2, h3 {
        color: #38bdf8 !important;
    }
    </style>
    """, unsafe_allow_html=True)

# Title
st.title("📊 Sales Data Dashboard")
st.markdown("Developed by **Muzammil Ali Baig**")

# Get absolute path to data file
current_dir = os.getcwd()
data_path = os.path.join(current_dir, 'data', 'sales_data.csv')

# Load data
try:
    if not os.path.exists(data_path):
        st.error(f"Data file not found at {data_path}")
        st.info("Please ensure 'sales_data.csv' is in the 'data' directory.")
    else:
        df = load_data(data_path)
        df_clean = clean_data(df)
        
        # Display data
        st.subheader("📋 Raw Data Overview")
        st.dataframe(df_clean, use_container_width=True)
        
        # Key metrics
        st.subheader("💡 Key Performance Metrics")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Sales", f"${df_clean['Sales'].sum():,.2f}")
        with col2:
            st.metric("Avg. Order Value", f"${df_clean['Sales'].mean():,.2f}")
        with col3:
            st.metric("Transactions", len(df_clean))
        
        # Perform analysis
        monthly_sales = calculate_monthly_sales(df_clean)
        category_sales = calculate_category_sales(df_clean)
        region_sales = calculate_region_sales(df_clean)
        
        # Visualizations
        st.subheader("📈 Visual Performance Analysis")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### Monthly Sales Trend")
            fig, ax = plt.subplots(figsize=(10, 6))
            monthly_sales.plot(kind='line', marker='o', color='#38bdf8', ax=ax)
            ax.set_title('Revenue over Time', color='black')
            ax.set_xlabel('Month')
            ax.set_ylabel('Sales ($)')
            ax.grid(True, linestyle='--', alpha=0.6)
            st.pyplot(fig)
        
        with col2:
            st.markdown("### Sales by Category")
            fig, ax = plt.subplots(figsize=(10, 6))
            category_sales.plot(kind='bar', color=['#38bdf8', '#818cf8', '#c084fc'], ax=ax)
            ax.set_title('Top Product Categories', color='black')
            ax.set_xlabel('Category')
            ax.set_ylabel('Sales ($)')
            plt.xticks(rotation=45)
            st.pyplot(fig)
        
        st.markdown("### Sales by Region")
        fig, ax = plt.subplots(figsize=(12, 5))
        region_sales.plot(kind='barh', color='#fbbf24', ax=ax)
        ax.set_title('Regional Performance Breakdown', color='black')
        ax.set_xlabel('Total Sales ($)')
        ax.set_ylabel('Region')
        st.pyplot(fig)
        
        # Insights
        st.subheader("🔍 Deep Insights")
        c1, c2, c3 = st.columns(3)
        with c1:
            st.info(f"**Top Category:** {category_sales.idxmax()}  \n**Market Share:** ${(category_sales.max()/df_clean['Sales'].sum()*100):.1f}%")
        with c2:
            st.success(f"**Top Region:** {region_sales.idxmax()}  \n**Total Revenue:** ${region_sales.max():,.2f}")
        with c3:
            st.warning(f"**Peak Month:** {monthly_sales.idxmax()}  \n**Volume:** ${monthly_sales.max():,.2f}")

except Exception as e:
    st.error(f"An unexpected error occurred: {e}")
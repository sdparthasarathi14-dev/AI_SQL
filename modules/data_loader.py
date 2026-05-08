import pandas as pd
import streamlit as st

def load_data(uploaded_file):
    """
    Load data from an uploaded CSV or Excel file.
    """
    try:
        filename = uploaded_file.name
        if filename.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        elif filename.endswith(('.xls', '.xlsx')):
            df = pd.read_excel(uploaded_file)
        else:
            st.error(f"Unsupported file format for {filename}!")
            return None
            
        # Clean column names (remove spaces, special characters) to be SQL friendly
        df.columns = df.columns.str.replace(r'[^a-zA-Z0-9]', '_', regex=True).str.lower()
        return df
    except Exception as e:
        st.error(f"Error loading file {uploaded_file.name}: {e}")
        return None

def get_data_stats(df):
    """
    Generate basic statistics for the dataset.
    """
    stats = {
        'rows': df.shape[0],
        'columns': df.shape[1],
        'missing_values': df.isnull().sum().sum(),
        'duplicates': df.duplicated().sum()
    }
    return stats

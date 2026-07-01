"""
data_loader.py
Loads price data for the Crypto Gravity Lines system.
"""
import pandas as pd
import os

def load_price_data(filepath=None):
    """
    Loads price data from a CSV file. If no file is provided, loads fallback data.
    Returns:
        pd.DataFrame: DataFrame with 'timestamp' (datetime) and 'price' (float)
    """
    if filepath is None or not os.path.exists(filepath):
        filepath = os.path.join(os.path.dirname(__file__), 'data', 'fallback_data.csv')
    df = pd.read_csv(filepath)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    return df

"""
level_detector.py
Detects dynamic support/resistance levels using clustering.
"""
import numpy as np
from sklearn.cluster import KMeans


def detect_levels(prices, n_levels=5, random_state=42):
    """
    Detects key price levels using KMeans clustering.
    Args:
        prices (np.ndarray): 1D array of price values
        n_levels (int): Number of levels to detect
    Returns:
        np.ndarray: Array of detected level prices
    """
    prices = prices.reshape(-1, 1)
    kmeans = KMeans(n_clusters=n_levels, random_state=random_state)
    kmeans.fit(prices)
    levels = np.sort(kmeans.cluster_centers_.flatten())
    return levels

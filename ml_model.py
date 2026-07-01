"""
ml_model.py
Provides analytics for gravity line attraction and bounce detection.
"""
import numpy as np

def compute_distances(prices, levels):
    """
    Computes the distance from each price to the nearest level.
    Args:
        prices (np.ndarray): 1D array of price values
        levels (np.ndarray): 1D array of level prices
    Returns:
        np.ndarray: Distance to nearest level for each price
        np.ndarray: Index of nearest level for each price
    """
    distances = np.abs(prices[:, None] - levels[None, :])
    min_distances = np.min(distances, axis=1)
    nearest_level_idx = np.argmin(distances, axis=1)
    return min_distances, nearest_level_idx

def estimate_attraction_strength(distances, scale=1.0):
    """
    Estimates attraction strength as an inverse function of distance.
    Args:
        distances (np.ndarray): Distance to nearest level
        scale (float): Scaling factor for strength
    Returns:
        np.ndarray: Attraction strength (higher = stronger)
    """
    # Avoid division by zero
    return scale / (distances + 1e-3)

def detect_bounces(prices, levels, threshold=0.01):
    """
    Detects bounce/rejection points where price reverses near a level.
    Args:
        prices (np.ndarray): 1D array of price values
        levels (np.ndarray): 1D array of level prices
        threshold (float): Relative threshold for bounce detection
    Returns:
        list of (index, level_idx) where bounce detected
    """
    bounces = []
    for i in range(1, len(prices)-1):
        for j, lvl in enumerate(levels):
            if (abs(prices[i] - lvl) < threshold * lvl and
                (prices[i-1] - lvl) * (prices[i+1] - lvl) < 0):
                bounces.append((i, j))
    return bounces

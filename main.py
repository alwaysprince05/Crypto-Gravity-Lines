"""
main.py
Entry point for the Crypto Gravity Lines system.
"""
import numpy as np
import pandas as pd
from data_loader import load_price_data
from level_detector import detect_levels
from ml_model import compute_distances, estimate_attraction_strength, detect_bounces
from visualization import plot_gravity_lines


def main():
    # Load data
    df = load_price_data()
    timestamps = df['timestamp'].values
    prices = df['price'].values

    # Detect key levels
    levels = detect_levels(prices, n_levels=5)

    # Compute analytics
    distances, nearest_level_idx = compute_distances(prices, levels)
    attraction_strength = estimate_attraction_strength(distances)
    bounces = detect_bounces(prices, levels, threshold=0.01)

    # Visualize
    plot_gravity_lines(
        timestamps, prices, levels, distances, nearest_level_idx, attraction_strength, bounces,
        window=30
    )

if __name__ == "__main__":
    main()

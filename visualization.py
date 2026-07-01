"""
visualization.py
Handles all matplotlib visualizations and animation for Crypto Gravity Lines.
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.collections import LineCollection

# Neon color palette
NEON_COLORS = [
    '#00fff7',  # cyan
    '#a259ff',  # purple
    '#ff3860',  # red
    '#ffffff',  # white for glow
]

plt.style.use('dark_background')


def plot_gravity_lines(
    timestamps, prices, levels, distances, nearest_level_idx, attraction_strength, bounces,
    window=50, save_path=None
):
    """
    Creates an animated plot of price and gravity lines with glow and bounce highlights.
    """
    fig, (ax_main, ax_dist) = plt.subplots(2, 1, figsize=(12, 8), gridspec_kw={'height_ratios': [3, 1]})
    fig.patch.set_facecolor('#181c24')
    ax_main.set_facecolor('#181c24')
    ax_dist.set_facecolor('#181c24')

    # Main price line
    price_line, = ax_main.plot([], [], color=NEON_COLORS[0], lw=2, label='Price')
    # Gravity lines (one per level)
    gravity_lines = [ax_main.plot([], [], color=NEON_COLORS[1], lw=1.5, alpha=0.7)[0] for _ in levels]
    # Glow overlays
    glow_lines = [ax_main.plot([], [], color=NEON_COLORS[3], lw=6, alpha=0.12)[0] for _ in levels]
    # Bounce markers
    bounce_scat = ax_main.scatter([], [], s=80, edgecolors=NEON_COLORS[2], facecolors='none', lw=2, zorder=5)

    # Distance plot
    dist_line, = ax_dist.plot([], [], color=NEON_COLORS[2], lw=1.5, label='Distance to Nearest Level')
    ax_dist.set_ylabel('Distance')
    ax_dist.set_xlabel('Time')
    ax_dist.grid(alpha=0.2)

    # Styling
    ax_main.set_ylabel('Price')
    ax_main.set_title('Crypto Gravity Lines', color=NEON_COLORS[1], fontsize=18, pad=18)
    ax_main.grid(alpha=0.15)
    ax_main.legend(loc='upper left', fontsize=10, frameon=False)
    ax_main.tick_params(colors='#b0b0b0')
    ax_dist.tick_params(colors='#b0b0b0')

    # Animation update function
    import matplotlib.dates as mdates
    def update(frame):
        end = min(frame + window, len(prices))
        x = timestamps[:end]
        y = prices[:end]
        price_line.set_data(x, y)
        # Gravity lines and glow
        for i, lvl in enumerate(levels):
            gravity_lines[i].set_data(x, np.full_like(x, lvl))
            # Glow effect: highlight if price is close
            close = np.abs(y - lvl) < 0.015 * lvl
            alpha = 0.5 if np.any(close[-window:]) else 0.12
            glow_lines[i].set_data(x, np.full_like(x, lvl))
            glow_lines[i].set_alpha(alpha)
        # Bounce markers
        bx, by = [], []
        for idx, lvl_idx in bounces:
            if idx < end:
                # Convert timestamp to matplotlib float for scatter
                bx.append(mdates.date2num(x[idx]))
                by.append(y[idx])
        # Convert x to matplotlib float for axis
        x_float = mdates.date2num(x)
        bounce_scat.set_offsets(np.c_[bx, by] if bx else np.empty((0, 2)))
        # Distance plot
        dist_line.set_data(x_float, distances[:end])
        ax_main.set_xlim(x_float[0], x_float[-1])
        ax_main.set_ylim(np.min(prices)-30, np.max(prices)+30)
        ax_dist.set_xlim(x_float[0], x_float[-1])
        ax_dist.set_ylim(0, np.max(distances)*1.1)
        ax_main.xaxis_date()
        ax_dist.xaxis_date()
        fig.autofmt_xdate()
        return [price_line, *gravity_lines, *glow_lines, bounce_scat, dist_line]

    ani = FuncAnimation(
        fig, update, frames=range(window, len(prices)), interval=60, blit=True, repeat=True
    )
    plt.tight_layout()
    if save_path:
        ani.save(save_path, writer='ffmpeg')
    else:
        plt.show()

# 📈 Crypto Gravity Lines

> **Author:** [Prince Maurya](https://github.com/alwaysprince05)
> **License:** MIT © 2026 Prince Maurya

![Crypto Gravity Lines Dashboard](dashboard.png)

Crypto Gravity Lines is a Python project that visualizes how cryptocurrency prices are dynamically attracted to key support and resistance levels — like gravitational fields. It uses **machine learning (clustering)** to detect these levels and renders them as animated, neon-glowing "gravity lines" with a futuristic dark-mode aesthetic.

---

## 🚀 Features

| Feature | Description |
|---|---|
| 🔍 **Level Detection** | Automatically detects key price levels using ML clustering (KMeans) |
| 🌌 **Gravity Lines** | Visualizes price attraction to support/resistance as animated gravity lines |
| 💡 **Bounce Detection** | Highlights price bounces and rejections at key levels with glow effects |
| 📉 **Distance Plot** | Secondary plot showing real-time distance to the nearest level |
| 🎨 **Futuristic UI** | Dark neon-themed animated visualization built with Matplotlib |

---

## 🗂️ Project Structure

```
Crypto-Gravity-Lines/
│
├── main.py              # Entry point — orchestrates the full pipeline
├── data_loader.py       # Loads and prepares price data
├── level_detector.py    # ML-based support/resistance level detection
├── ml_model.py          # Computes distances, attraction strength & bounce signals
├── visualization.py     # Animated gravity line chart rendering
├── requirements.txt     # Python dependencies
└── data/                # Price data directory
```

---

## ⚙️ Getting Started

### Prerequisites
- Python 3.8+
- pip

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/alwaysprince05/Crypto-Gravity-Lines.git
cd Crypto-Gravity-Lines

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the project
python main.py
```

---

## 🧠 How It Works

```
Price Data  ──►  Level Detector (KMeans)  ──►  Gravity Lines
                        │
                        ▼
              ML Model: distances + attraction strength + bounce signals
                        │
                        ▼
              Animated Visualization (Matplotlib)
```

1. **Data Loading** — `data_loader.py` reads historical crypto price data
2. **Level Detection** — `level_detector.py` uses KMeans clustering to find the `n` most significant price levels
3. **Analytics** — `ml_model.py` computes:
   - Distance of each price point to the nearest level
   - Attraction strength (inverse of distance)
   - Bounce/rejection events at key levels
4. **Visualization** — `visualization.py` renders an animated dark-neon chart with gravity lines, glow effects, and a distance subplot

---

## 📦 Dependencies

```
numpy
pandas
matplotlib
scikit-learn
```

Install via:
```bash
pip install -r requirements.txt
```

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

© 2026 Prince Maurya

---

## ⭐ Show Your Support

If you found this project useful, please consider giving it a **star** ⭐ on GitHub — it means a lot!

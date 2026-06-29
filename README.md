# 📈 Stock Tracker

A real-time stock tracker dashboard built with Python and Streamlit.

## Features
- Live stock price data from Yahoo Finance
- Candlestick charts for price history
- 20-Day Moving Average indicator
- Key metrics: current price, change, high, low
- Support for multiple stock symbols

## Technologies Used
- **Python** — core language
- **Streamlit** — web dashboard UI
- **Pandas** — data manipulation
- **Plotly** — interactive charts
- **Requests** — API calls to Yahoo Finance

## How to Run

### 1. Clone the repository
```bash
git clone https://github.com/your-username/stock-dashboard.git
cd stock-dashboard
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
streamlit run app.py
```

### 4. Open in browser
Go to `http://localhost:8501`

## Usage
- Enter stock symbols in the sidebar (e.g. `AAPL, TSLA, GOOGL`)
- Select a time period
- Click **Refresh Data** to update charts

## Note
Data is fetched from Yahoo Finance API. For educational purposes only.

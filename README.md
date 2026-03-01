# QuantForest - AI-Powered Algorithmic Trading Platform

An AI-driven algorithmic trading platform that combines Random Forest machine learning with rule-based trading strategies.

## Features

- **Data Collection**: Historical and real-time market data via yfinance
- **Technical Indicators**: SMA, EMA, RSI, MACD, Bollinger Bands, ATR, Momentum
- **Machine Learning**: Random Forest classifier for buy/sell/hold predictions
- **Trading Strategies**: SMA Crossover, Hybrid (ML + Indicators)
- **Risk Management**: Stop loss, take profit, position sizing, max drawdown limits
- **Backtesting**: Historical simulation with trade tracking
- **REST API**: Flask backend with comprehensive endpoints
- **Dashboard**: Vue 3 frontend for monitoring and control

## Prerequisites

- Python 3.10+
- Node.js 18+ (for frontend)

## Installation

### 1. Clone and Setup Python Environment

```bash
# Create virtual environment
python -m venv venv

# Activate (Linux/Mac)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -e ".[dev]"
```

### 2. Setup Frontend

```bash
cd ui
npm install
```

## Running the Application

### Start Flask Backend

```bash
# From project root
py .\api\main.py
```

The API runs at `http://localhost:5000`

### Start Vue Frontend

```bash
cd ui
npm run dev
```

The dashboard runs at `http://localhost:3000`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| GET | `/api/data/<symbol>` | Get historical data |
| GET | `/api/features/<symbol>` | Get technical indicators |
| POST | `/api/train` | Train Random Forest model |
| GET | `/api/predict/<symbol>` | Get ML prediction |
| GET | `/api/strategy/sma/<symbol>` | SMA crossover signal |
| GET | `/api/strategy/hybrid/<symbol>` | Hybrid ML + indicator signal |
| GET | `/api/risk/limits` | Get risk limits |
| POST | `/api/risk/position-size` | Calculate position size |
| POST | `/api/backtest` | Run backtest |

## Example Usage

### Train Model and Get Prediction

```bash
# Train model on AAPL data
curl -X POST http://localhost:5000/api/train \
  -H "Content-Type: application/json" \
  -d '{"symbol": "AAPL"}'

# Get prediction
curl http://localhost:5000/api/predict/AAPL
```

### Get Trading Signal

```bash
# SMA Crossover strategy
curl http://localhost:5000/api/strategy/sma/AAPL

# Hybrid strategy (requires trained model)
curl http://localhost:5000/api/strategy/hybrid/AAPL
```

### Run Backtest

```bash
curl -X POST http://localhost:5000/api/backtest \
  -H "Content-Type: application/json" \
  -d '{"symbol": "AAPL", "capital": 100000}'
```

## Project Structure

```
quantforest/
├── api/                  # Flask REST API
├── data/collectors/      # Market data ingestion
├── features/             # Technical indicators & pipeline
│   └── technical/        # SMA, EMA, RSI, MACD, etc.
├── models/               # Random Forest ML model
├── strategies/           # Trading strategies
│   ├── sma_crossover.py  # SMA crossover
│   └── hybrid.py        # ML + indicator hybrid
├── risk/                 # Risk management
├── ui/                   # Vue 3 frontend
│   └── src/
│       ├── views/        # Dashboard, Strategy, Backtest
│       └── stores/       # Pinia state management
└── tests/                # Test suite
```

## Configuration

Edit `pyproject.toml` to modify:
- Dependencies and versions
- Ruff linting rules
- MyPy type checking
- Pytest settings

## Testing

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/unit/test_strategy.py

# Run with coverage
pytest --cov=. --cov-report=term-missing
```

## Development

```bash
# Lint code
ruff check .

# Format code
ruff format .

# Type check
mypy .
```

## License

MIT

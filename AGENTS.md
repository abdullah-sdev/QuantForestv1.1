# AGENTS.md - QuantForest Development Guide

## Project Overview

**QuantForest** is an AI-powered algorithmic trading platform using Random Forest ML and rule-based strategies. Python backend (Flask) with Vue.js frontend.

---

## 1. Build, Lint, and Test Commands

### Setup
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -e .
```

### Linting & Type Checking
```bash
.venv\Scripts\ruff.exe check .
.venv\Scripts\ruff.exe check --fix .
.venv\Scripts\mypy.exe . --ignore-missing-imports
.venv\Scripts\ruff.exe check . && .venv\Scripts\mypy.exe . --ignore-missing-imports
```

### Testing
```bash
.venv\Scripts\pytest.exe                           # all tests
.venv\Scripts\pytest.exe tests/test_strategy.py    # single file
.venv\Scripts\pytest.exe tests/test_strategy.py::TestSMACrossover::test_generate_signal_bullish
.venv\Scripts\pytest.exe -k "test_sma"             # pattern match
.venv\Scripts\pytest.exe --cov=. --cov-report=term-missing
```

### Running the Application
```bash
# Flask API (port 5000)
.venv\Scripts\python.exe api/main.py

# Vue frontend (port 3000)
cd ui && npm run dev
```

---

## 2. Code Style Guidelines

### General
- **PEP 8** compliance required
- **Type hints** mandatory for all function signatures and returns
- **Docstrings** for all public classes/functions (Google style)
- **No secrets** - never commit API keys or credentials

### Imports (order: stdlib, third-party, local)
```python
import logging
from datetime import datetime
import pandas as pd
import numpy as np
from data.collectors import collector
from features.technical import calculate_rsi
from models import RandomForestModel
from strategies import SMACrossoverStrategy, Signal
```

### Naming Conventions
```python
# Variables, functions: snake_case
def calculate_moving_average(prices: pd.Series, window: int) -> float:
    signal_strength = 0.75

# Classes: PascalCase
class RandomForestModel:

# Constants: SCREAMING_SNAKE_CASE
MAX_POSITION_SIZE = 0.1

# Private methods: _leading_underscore
def _validate_parameters(self) -> bool:
```

### Type Annotations
```python
# Use modern syntax (Python 3.10+)
def predict(self, x: pd.DataFrame) -> np.ndarray:
    if self.model is None:
        raise ValueError("Model not trained yet")
    return self.model.predict(x)

# Use | instead of Optional/Union
model: RandomForestClassifier | None = None

# Function args should be lowercase
def train(self, x: pd.DataFrame, y: pd.Series) -> dict[str, Any]:
```

### Error Handling
```python
class InsufficientDataError(Exception):
    pass

def execute_trade(self, signal: str, quantity: float) -> bool:
    try:
        order = self.broker.place_order(signal, quantity)
        return True
    except BrokerAPIError as e:
        logger.error(f"Trade failed: {e}")
        return False
```

---

## 3. Project Structure
```
quantforest/
├── api/main.py          # Flask API
├── data/collectors/     # Market data
├── features/            # Feature engineering
│   ├── pipeline.py
│   └── technical/       # Technical indicators
├── models/              # ML models
├── strategies/          # Trading strategies
├── risk/               # Risk management
├── ui/                 # Vue.js frontend
└── tests/unit/         # Test suite
```

---

## 4. Testing Guidelines
```python
class TestSMACrossover:
    @pytest.fixture
    def sample_data(self):
        np.random.seed(42)
        prices = pd.Series(100 + np.cumsum(np.random.randn(100) * 2))
        return pd.DataFrame({"close": prices})

    def test_generate_signal_bullish(self, sample_data):
        strategy = SMACrossoverStrategy(short_window=10, long_window=30)
        signal = strategy.generate_signal(sample_data)
        assert signal == Signal.BUY
```
- Test naming: `test_<method>_<expected_behavior>`
- Handle NaN: `(vol.dropna() >= 0).all()`

---

## 5. API Endpoints
```
GET  /api/health
GET  /api/data/<symbol>
GET  /api/features/<symbol>
POST /api/train
GET  /api/predict/<symbol>
GET  /api/strategy/sma/<symbol>
GET  /api/strategy/hybrid/<symbol>
GET  /api/risk/limits
POST /api/risk/position-size
POST /api/backtest
```

---

## 6. Git Conventions
- Branch: `feature/<description>`, `bugfix/<description>`
- Commits: Conventional (`feat:`, `fix:`, `refactor:`, `docs:`)

---

## 7. Chrome DevTools MCP Server

This project uses the official `chrome-devtools-mcp` npm package for browser automation and debugging.

### Setup
```bash
# Install Node.js dependencies (if needed)
cd ui && npm install
```

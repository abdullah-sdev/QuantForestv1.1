# AGENTS.md - QuantForest Development Guide

## Project Overview

**QuantForest** is an AI-powered algorithmic trading platform using Random Forest ML and rule-based strategies. This is a Python project with FastAPI backend and React/Next.js frontend.

---

## 1. Build, Lint, and Test Commands

### Recommended Python Project Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or: venv\Scripts\activate  # Windows

# Install dependencies
pip install -e ".[dev]"

# Install pre-commit hooks
pre-commit install
```

### Linting & Formatting

```bash
# Run ruff linter
ruff check .

# Fix auto-fixable issues
ruff check --fix .

# Format code with ruff
ruff format .

# Run mypy type checker
mypy .

# Run all checks (lint + typecheck)
ruff check . && mypy .
```

### Testing

```bash
# Run all tests with pytest
pytest

# Run tests with coverage
pytest --cov=. --cov-report=term-missing

# Run a single test file
pytest tests/test_strategy.py

# Run a single test function
pytest tests/test_strategy.py::test_sma_crossover_signal

# Run tests matching a pattern
pytest -k "test_sma"

# Run with verbose output
pytest -v

# Run tests in a specific directory
pytest tests/unit/
pytest tests/integration/
```

### Running the Application

```bash
# Development server (API)
uvicorn api.main:app --reload

# Run frontend (Next.js)
cd ui && npm run dev
```

---

## 2. Code Style Guidelines

### General Principles

- **PEP 8** compliance is required
- **Type hints** are mandatory for all function signatures and return types
- **Docstrings** for all public classes and functions (Google style)
- **No secrets** - never commit API keys, tokens, or credentials

### Imports

```python
# Standard library first
import os
import sys
from datetime import datetime
from typing import Optional, List, Dict, Any

# Third-party packages
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier

# Local imports (absolute)
from features.technical import calculate_rsi, calculate_sma
from strategies.base import BaseStrategy

# Use isort for import sorting
# Order: standardlib, third-party, local
```

### Formatting

- **Line length**: 100 characters max
- **Indentation**: 4 spaces (no tabs)
- **Trailing commas**: Always use for multi-line structures
- **Blank lines**: 2 between top-level definitions, 1 between methods

### Naming Conventions

```python
# Variables and functions: snake_case
def calculate_moving_average(prices: pd.Series, window: int) -> float:
    signal_strength = 0.75

# Classes: PascalCase
class RandomForestModel:
    class PortfolioTracker:

# Constants: SCREAMING_SNAKE_CASE
MAX_POSITION_SIZE = 0.1
DEFAULT_STOP_LOSS = 0.02

# Private methods: _leading_underscore
def _validate_parameters(self) -> bool:
```

### Type Annotations

```python
# Always use type hints
def predict(self, features: pd.DataFrame) -> np.ndarray:
    """Predict buy/sell signals."""
    return self.model.predict(features)

# Use Optional for nullable types
def get_signal(self, symbol: str) -> Optional[str]:

# Use Union for multiple types
def load_data(path: str | Path) -> pd.DataFrame:

# Generic types for collections
positions: Dict[str, float] = {}
signals: List[int] = []
```

### Error Handling

```python
# Use custom exceptions
class InsufficientDataError(Exception):
    """Raised when insufficient data for calculation."""
    pass

class RiskLimitExceededError(Exception):
    """Raised when trade exceeds risk limits."""
    pass

# Handle errors explicitly
def execute_trade(self, signal: str, quantity: float) -> bool:
    try:
        order = self.broker.place_order(symbol, quantity, signal)
        return True
    except BrokerAPIError as e:
        self.logger.error(f"Trade execution failed: {e}")
        return False
    except Exception as e:
        self.logger.critical(f"Unexpected error: {e}")
        raise

# Never silently catch exceptions
# BAD: except Exception: pass
# GOOD: except ValidationError as e: self.handle_validation_error(e)
```

### Logging

```python
import logging

logger = logging.getLogger(__name__)

# Use appropriate log levels
logger.debug("Feature calculated: %s", feature_name)
logger.info("Trade executed: %s %s", symbol, quantity)
logger.warning("High volatility detected: %.2f", volatility)
logger.error("Failed to fetch data: %s", error)
logger.critical("Risk limit breached!")
```

---

## 3. Project Structure

```
quantforest/
├── data/                    # Data ingestion & storage
│   └── collectors/         # Market data collectors
├── features/               # Feature engineering
│   ├── technical/          # Technical indicators
│   └── pipeline.py        # Feature pipeline
├── models/                # ML models
│   ├── random_forest.py
│   └── trainer.py
├── strategies/             # Trading strategies
│   ├── base.py
│   ├── sma_crossover.py
│   └── hybrid.py
├── risk/                  # Risk management
│   ├── manager.py
│   └── limits.py
├── backtesting/           # Backtest engine
├── execution/             # Broker integration
├── api/                   # FastAPI endpoints
│   └── main.py
├── ui/                    # React/Next.js frontend
├── tests/                 # Test suite
│   ├── unit/
│   ├── integration/
│   └── fixtures/
└── configs/               # Configuration files
```

---

## 4. Testing Guidelines

### Test Structure

```python
import pytest
from strategies.sma_crossover import SMACrossoverStrategy

class TestSMACrossover:
    @pytest.fixture
    def sample_data(self):
        # Load or generate test data
        pass

    def test_generate_signal_bullish(self, sample_data):
        strategy = SMACrossoverStrategy(short_window=10, long_window=30)
        signal = strategy.generate_signal(sample_data)
        assert signal == "BUY"

    def test_generate_signal_bearish(self, sample_data):
        pass

    def test_insufficient_data_raises_error(self):
        with pytest.raises(InsufficientDataError):
            strategy = SMACrossoverStrategy()
            strategy.generate_signal(pd.DataFrame())
```

### Test Naming

- `test_<method>_<expected_behavior>`
- Use descriptive fixture names
- One assertion per test when possible

---

## 5. Git Conventions

- **Branch naming**: `feature/<description>`, `bugfix/<description>`, `refactor/<description>`
- **Commits**: Conventional commits (`feat:`, `fix:`, `refactor:`, `docs:`)
- **PRs**: Clear description, link to issue

---

## 6. Security & Risk Management

- Never hardcode API keys - use environment variables
- All trading operations must pass through Risk Manager
- Log all trade decisions for audit trail
- Validate all external data inputs

---

## 7. API Design Guidelines

- RESTful endpoints with clear nouns
- Use Pydantic models for request/response validation
- Versioned API (`/api/v1/`)
- Proper HTTP status codes

---

## 8. Performance Considerations

- Vectorize calculations with NumPy/pandas (no loops over series)
- Cache frequently accessed data
- Use async/await for I/O-bound operations
- Lazy loading for heavy ML models

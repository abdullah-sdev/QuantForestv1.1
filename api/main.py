"""Flask API for QuantForest."""

import logging

from flask import Flask, jsonify, request
from flask_cors import CORS

from data.collectors import collector
from features import FeaturePipeline
from models import RandomForestModel
from risk import RiskManager
from strategies import HybridStrategy, Signal, SMACrossoverStrategy

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

model: RandomForestModel | None = None
risk_manager = RiskManager()
pipeline = FeaturePipeline(symbols=[])


@app.route("/api/health", methods=["GET"])
def health_check():
    """Health check endpoint."""
    return jsonify({"status": "healthy", "version": "0.1.0"})


@app.route("/api/data/<symbol>", methods=["GET"])
def get_market_data(symbol: str):
    """Get historical market data for a symbol."""
    period = request.args.get("period", "1y")
    try:
        df = collector.fetch_historical(symbol, period=period)
        return jsonify({"symbol": symbol, "data": df.to_dict(orient="records")})
    except Exception as e:
        logger.error(f"Error fetching data: {e}")
        return jsonify({"error": str(e)}), 400


@app.route("/api/features/<symbol>", methods=["GET"])
def get_features(symbol: str):
    """Get features for a symbol."""
    try:
        df = pipeline.generate_features(symbol)
        return jsonify({"symbol": symbol, "features": df.to_dict(orient="records")})
    except Exception as e:
        logger.error(f"Error generating features: {e}")
        return jsonify({"error": str(e)}), 400


@app.route("/api/train", methods=["POST"])
def train_model():
    """Train the Random Forest model."""
    global model
    data = request.json
    symbol = data.get("symbol", "AAPL")
    try:
        x, y = pipeline.get_training_data(symbol)
        model = RandomForestModel(n_estimators=100, max_depth=10)
        metrics = model.train(x, y)
        return jsonify({"status": "trained", "metrics": metrics})
    except Exception as e:
        logger.error(f"Error training model: {e}")
        return jsonify({"error": str(e)}), 400


@app.route("/api/predict/<symbol>", methods=["GET"])
def predict(symbol: str):
    """Get ML prediction for a symbol."""
    if model is None:
        return jsonify({"error": "Model not trained"}), 400
    try:
        df = pipeline.generate_features(symbol)
        prediction = model.predict(df.tail(1))[0]
        proba = model.predict_proba(df.tail(1))[0]
        return jsonify(
            {
                "symbol": symbol,
                "prediction": int(prediction),
                "probability": proba.tolist(),
            }
        )
    except Exception as e:
        logger.error(f"Error predicting: {e}")
        return jsonify({"error": str(e)}), 400


@app.route("/api/strategy/sma/<symbol>", methods=["GET"])
def sma_crossover_signal(symbol: str):
    """Get SMA crossover signal for a symbol."""
    try:
        df = collector.fetch_historical(symbol)
        strategy = SMACrossoverStrategy(short_window=20, long_window=50)
        signal = strategy.generate_signal(df)
        return jsonify(
            {
                "symbol": symbol,
                "signal": signal.value,
                "strategy": "SMA_Crossover",
            }
        )
    except Exception as e:
        logger.error(f"Error generating signal: {e}")
        return jsonify({"error": str(e)}), 400


@app.route("/api/strategy/hybrid/<symbol>", methods=["GET"])
def hybrid_signal(symbol: str):
    """Get hybrid ML + indicator signal for a symbol."""
    if model is None:
        return jsonify({"error": "Model not trained"}), 400
    try:
        df = pipeline.generate_features(symbol)
        strategy = HybridStrategy(model)
        signal = strategy.generate_signal(df)
        return jsonify(
            {
                "symbol": symbol,
                "signal": signal.value,
                "strategy": "Hybrid",
            }
        )
    except Exception as e:
        logger.error(f"Error generating hybrid signal: {e}")
        return jsonify({"error": str(e)}), 400


@app.route("/api/risk/limits", methods=["GET"])
def get_risk_limits():
    """Get current risk limits."""
    return jsonify(
        {
            "max_position_size": risk_manager.limits.max_position_size,
            "stop_loss": risk_manager.limits.stop_loss,
            "take_profit": risk_manager.limits.take_profit,
            "max_drawdown": risk_manager.limits.max_drawdown,
        }
    )


@app.route("/api/risk/position-size", methods=["POST"])
def calculate_position_size():
    """Calculate position size based on risk rules."""
    data = request.json
    symbol = data.get("symbol")
    price = data.get("price")
    direction = data.get("direction", 1)
    try:
        shares = risk_manager.calculate_position_size(symbol, price, direction)
        return jsonify({"symbol": symbol, "shares": shares, "value": shares * price})
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/backtest", methods=["POST"])
def backtest():
    """Run simple backtest."""
    data = request.json
    symbol = data.get("symbol", "AAPL")
    initial_capital = data.get("capital", 100000)
    try:
        df = collector.fetch_historical(symbol, period="2y")
        strategy = SMACrossoverStrategy(short_window=20, long_window=50)
        capital = initial_capital
        position = 0
        trades = []
        for i in range(50, len(df)):
            slice_df = df.iloc[:i]
            signal = strategy.generate_signal(slice_df)
            price = df["close"].iloc[i]
            if signal == Signal.BUY and position == 0:
                position = capital / price
                capital = 0
                trades.append({"type": "BUY", "price": price, "index": i})
            elif signal == Signal.SELL and position > 0:
                capital = position * price
                position = 0
                trades.append({"type": "SELL", "price": price, "index": i})
        if position > 0:
            capital = position * df["close"].iloc[-1]
        returns = (capital - initial_capital) / initial_capital
        return jsonify(
            {
                "symbol": symbol,
                "initial_capital": initial_capital,
                "final_capital": capital,
                "returns": returns,
                "num_trades": len(trades),
                "trades": trades,
            }
        )
    except Exception as e:
        logger.error(f"Error running backtest: {e}")
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True, port=5000)

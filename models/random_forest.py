"""Random Forest model for trading signals."""

import logging
import pickle
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score, train_test_split

logger = logging.getLogger(__name__)


class RandomForestModel:
    """Random Forest classifier for trading signals."""

    def __init__(
        self,
        n_estimators: int = 100,
        max_depth: int = 10,
        random_state: int = 42,
    ) -> None:
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.random_state = random_state
        self.model: RandomForestClassifier | None = None
        self.feature_importances_: np.ndarray | None = None

    def train(self, x: pd.DataFrame, y: pd.Series) -> dict[str, Any]:
        """Train the Random Forest model."""
        logger.info(f"Training Random Forest with {len(x)} samples")
        x_train, x_test, y_train, y_test = train_test_split(
            x, y, test_size=0.2, random_state=self.random_state
        )
        self.model = RandomForestClassifier(
            n_estimators=self.n_estimators,
            max_depth=self.max_depth,
            random_state=self.random_state,
            n_jobs=-1,
        )
        self.model.fit(x_train, y_train)
        self.feature_importances_ = self.model.feature_importances_
        train_score = self.model.score(x_train, y_train)
        test_score = self.model.score(x_test, y_test)
        cv_scores = cross_val_score(self.model, x, y, cv=5)
        logger.info(f"Train accuracy: {train_score:.3f}, Test accuracy: {test_score:.3f}")
        return {
            "train_accuracy": train_score,
            "test_accuracy": test_score,
            "cv_mean": cv_scores.mean(),
            "cv_std": cv_scores.std(),
        }

    def predict(self, x: pd.DataFrame) -> np.ndarray:
        """Predict trading signals."""
        if self.model is None:
            raise ValueError("Model not trained yet")
        return self.model.predict(x)  # type: ignore[no-any-return]

    def predict_proba(self, x: pd.DataFrame) -> np.ndarray:
        """Predict probability of each class."""
        if self.model is None:
            raise ValueError("Model not trained yet")
        return self.model.predict_proba(x)  # type: ignore[no-any-return]

    def get_feature_importance(self) -> dict[str, float]:
        """Get feature importance scores."""
        if self.feature_importances_ is None or self.model is None:
            return {}
        feature_names = self.model.feature_names_in_
        return dict(zip(feature_names, self.feature_importances_, strict=True))

    def save(self, path: Path) -> None:
        """Save model to disk."""
        with open(path, "wb") as f:
            pickle.dump(self.model, f)
        logger.info(f"Model saved to {path}")

    def load(self, path: Path) -> None:
        """Load model from disk."""
        with open(path, "rb") as f:
            self.model = pickle.load(f)
        logger.info(f"Model loaded from {path}")

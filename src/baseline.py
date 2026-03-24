"""
Baseline model for AGI Metacognition Benchmark.

This module provides a simple baseline using scikit-learn models.
Can be extended with transformer-based approaches.
"""

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.pipeline import Pipeline
import pickle
import logging
from typing import Optional, Tuple, Dict, Any
import argparse

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class BaselineModel:
    """Baseline model for cognitive ability classification."""
    
    def __init__(self, model_type: str = "random_forest", random_state: int = 42):
        """
        Initialize baseline model.
        
        Args:
            model_type: Type of model ("random_forest" or "logistic_regression")
            random_state: Random seed for reproducibility
        """
        self.model_type = model_type
        self.random_state = random_state
        self.pipeline = None
        self.is_trained = False
        
    def _create_pipeline(self) -> Pipeline:
        """Create sklearn pipeline with TF-IDF and classifier."""
        if self.model_type == "random_forest":
            classifier = RandomForestClassifier(
                n_estimators=100,
                max_depth=20,
                random_state=self.random_state,
                n_jobs=-1
            )
        elif self.model_type == "logistic_regression":
            classifier = LogisticRegression(
                max_iter=1000,
                random_state=self.random_state,
                n_jobs=-1
            )
        else:
            raise ValueError(f"Unknown model_type: {self.model_type}")
        
        pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(
                max_features=10000,
                ngram_range=(1, 2),
                stop_words='english',
                min_df=2
            )),
            ('classifier', classifier)
        ])
        
        return pipeline
    
    def train(self, X: pd.Series, y: pd.Series, validation_split: float = 0.2) -> Dict[str, Any]:
        """
        Train the baseline model.
        
        Args:
            X: Input text data
            y: Target labels
            validation_split: Fraction of data to use for validation
            
        Returns:
            Dictionary with training metrics
        """
        logger.info(f"Training {self.model_type} baseline model...")
        
        self.pipeline = self._create_pipeline()
        
        # Split data
        X_train, X_val, y_train, y_val = train_test_split(
            X, y, test_size=validation_split, random_state=self.random_state, stratify=y
        )
        
        logger.info(f"Training on {len(X_train)} samples, validating on {len(X_val)} samples")
        
        # Train
        self.pipeline.fit(X_train, y_train)
        self.is_trained = True
        
        # Evaluate
        train_pred = self.pipeline.predict(X_train)
        val_pred = self.pipeline.predict(X_val)
        
        train_acc = accuracy_score(y_train, train_pred)
        val_acc = accuracy_score(y_val, val_pred)
        
        logger.info(f"Train Accuracy: {train_acc:.4f}")
        logger.info(f"Validation Accuracy: {val_acc:.4f}")
        
        metrics = {
            'train_accuracy': train_acc,
            'validation_accuracy': val_acc,
            'classification_report': classification_report(y_val, val_pred),
            'confusion_matrix': confusion_matrix(y_val, val_pred).tolist()
        }
        
        return metrics
    
    def predict(self, X: pd.Series) -> np.ndarray:
        """
        Make predictions on new data.
        
        Args:
            X: Input text data
            
        Returns:
            Array of predictions
        """
        if not self.is_trained:
            raise RuntimeError("Model must be trained before prediction")
        
        return self.pipeline.predict(X)
    
    def predict_proba(self, X: pd.Series) -> np.ndarray:
        """
        Get prediction probabilities.
        
        Args:
            X: Input text data
            
        Returns:
            Array of prediction probabilities
        """
        if not self.is_trained:
            raise RuntimeError("Model must be trained before prediction")
        
        return self.pipeline.predict_proba(X)
    
    def save(self, filepath: str):
        """Save model to disk."""
        with open(filepath, 'wb') as f:
            pickle.dump(self.pipeline, f)
        logger.info(f"Model saved to {filepath}")
    
    def load(self, filepath: str):
        """Load model from disk."""
        with open(filepath, 'rb') as f:
            self.pipeline = pickle.load(f)
        self.is_trained = True
        logger.info(f"Model loaded from {filepath}")


def load_data(data_dir: str = "data") -> Tuple[Optional[pd.DataFrame], Optional[pd.DataFrame]]:
    """
    Load training and test data.
    
    Returns:
        Tuple of (train_df, test_df)
    """
    import os
    
    train_path = os.path.join(data_dir, "train.csv")
    test_path = os.path.join(data_dir, "test.csv")
    
    train_df = None
    test_df = None
    
    if os.path.exists(train_path):
        train_df = pd.read_csv(train_path)
        logger.info(f"Loaded {len(train_df)} training samples")
    else:
        logger.warning(f"Training data not found at {train_path}")
    
    if os.path.exists(test_path):
        test_df = pd.read_csv(test_path)
        logger.info(f"Loaded {len(test_df)} test samples")
    else:
        logger.warning(f"Test data not found at {test_path}")
    
    return train_df, test_df


def main():
    """Main training script."""
    parser = argparse.ArgumentParser(description="Train baseline model")
    parser.add_argument("--data-dir", default="data", help="Directory containing data files")
    parser.add_argument("--model-type", default="random_forest", choices=["random_forest", "logistic_regression"])
    parser.add_argument("--output", default="models/baseline.pkl", help="Output model path")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    
    args = parser.parse_args()
    
    # Load data
    train_df, test_df = load_data(args.data_dir)
    
    if train_df is None:
        logger.error("No training data available. Please download competition data first.")
        return
    
    # Train model
    model = BaselineModel(model_type=args.model_type, random_state=args.seed)
    
    # Assuming columns: input_text, task_type
    if 'input_text' not in train_df.columns or 'task_type' not in train_df.columns:
        logger.error("Expected columns 'input_text' and 'task_type' not found in data")
        logger.info(f"Available columns: {train_df.columns.tolist()}")
        return
    
    metrics = model.train(train_df['input_text'], train_df['task_type'])
    
    # Save model
    import os
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    model.save(args.output)
    
    logger.info("Training complete!")
    logger.info(f"\nClassification Report:\n{metrics['classification_report']}")


if __name__ == "__main__":
    main()

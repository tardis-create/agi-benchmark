#!/usr/bin/env python3
"""
Generate submission file for AGI Metacognition Benchmark competition.

This script loads the trained baseline model and generates predictions
on the test data in the format required by Kaggle.

Usage:
    python scripts/generate_submission.py --model models/baseline.pkl --output submissions/submission.csv
    
Optional - Submit directly to Kaggle:
    python scripts/generate_submission.py --submit --message "Baseline submission"
"""

import argparse
import logging
import os
import pickle
import sys
from pathlib import Path

import numpy as np
import pandas as pd

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from baseline import BaselineModel, load_data

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def load_trained_model(model_path: str) -> BaselineModel:
    """
    Load a trained model from disk.
    
    Args:
        model_path: Path to the saved model pickle file
        
    Returns:
        Loaded BaselineModel instance
    """
    model = BaselineModel()
    model.load(model_path)
    return model


def generate_predictions(model: BaselineModel, test_df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate predictions on test data.
    
    Args:
        model: Trained model
        test_df: Test data DataFrame
        
    Returns:
        DataFrame with predictions in Kaggle format
    """
    logger.info(f"Generating predictions for {len(test_df)} test samples...")
    
    # Check for required columns
    if 'input_text' not in test_df.columns:
        raise ValueError(f"Test data missing 'input_text' column. Available: {test_df.columns.tolist()}")
    
    # Get predictions
    predictions = model.predict(test_df['input_text'])
    
    # Get confidence scores (max probability)
    try:
        probabilities = model.predict_proba(test_df['input_text'])
        confidence = np.max(probabilities, axis=1)
    except Exception as e:
        logger.warning(f"Could not generate confidence scores: {e}")
        confidence = np.ones(len(predictions)) * 0.5  # Default confidence
    
    # Create submission DataFrame
    submission = pd.DataFrame({
        'id': test_df['id'] if 'id' in test_df.columns else range(len(test_df)),
        'prediction': predictions,
        'confidence': confidence
    })
    
    logger.info(f"Generated {len(submission)} predictions")
    return submission


def save_submission(submission_df: pd.DataFrame, output_path: str):
    """
    Save submission to CSV file.
    
    Args:
        submission_df: Submission DataFrame
        output_path: Path to save the submission file
    """
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Save to CSV
    submission_df.to_csv(output_path, index=False)
    logger.info(f"Submission saved to {output_path}")
    
    # Display sample
    logger.info(f"\nSubmission preview (first 5 rows):\n{submission_df.head()}")
    logger.info(f"\nSubmission shape: {submission_df.shape}")


def submit_to_kaggle(submission_path: str, message: str = "Baseline submission"):
    """
    Submit predictions to Kaggle using the Kaggle API.
    
    Args:
        submission_path: Path to submission CSV file
        message: Submission message
    """
    import subprocess
    
    competition = "kaggle-measuring-agi"
    
    cmd = [
        "kaggle", "competitions", "submit",
        "-c", competition,
        "-f", submission_path,
        "-m", message
    ]
    
    logger.info(f"Submitting to Kaggle competition '{competition}'...")
    logger.info(f"Command: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )
        logger.info("Submission successful!")
        logger.info(result.stdout)
    except subprocess.CalledProcessError as e:
        logger.error(f"Submission failed: {e}")
        logger.error(f"stdout: {e.stdout}")
        logger.error(f"stderr: {e.stderr}")
        logger.error("\nTo submit manually:")
        logger.error(f"1. Go to https://www.kaggle.com/competitions/{competition}")
        logger.error(f"2. Upload {submission_path}")
    except FileNotFoundError:
        logger.error("Kaggle CLI not found. Please install: pip install kaggle")
        logger.error("\nTo submit manually:")
        logger.error(f"1. Go to https://www.kaggle.com/competitions/{competition}")
        logger.error(f"2. Upload {submission_path}")


def main():
    """Main entry point for submission generation."""
    parser = argparse.ArgumentParser(
        description="Generate submission file for AGI Metacognition Benchmark"
    )
    parser.add_argument(
        "--model",
        default="models/baseline.pkl",
        help="Path to trained model file (default: models/baseline.pkl)"
    )
    parser.add_argument(
        "--data-dir",
        default="data",
        help="Directory containing test data (default: data)"
    )
    parser.add_argument(
        "--output",
        default="submissions/submission.csv",
        help="Output submission file path (default: submissions/submission.csv)"
    )
    parser.add_argument(
        "--submit",
        action="store_true",
        help="Automatically submit to Kaggle after generation"
    )
    parser.add_argument(
        "--message",
        default="Baseline submission",
        help="Submission message for Kaggle (default: 'Baseline submission')"
    )
    
    args = parser.parse_args()
    
    # Check if model exists
    if not os.path.exists(args.model):
        logger.error(f"Model file not found: {args.model}")
        logger.error("Please train the model first: python src/baseline.py")
        return 1
    
    # Load test data
    _, test_df = load_data(args.data_dir)
    
    if test_df is None:
        logger.error(f"No test data found in {args.data_dir}")
        logger.error("Please download competition data from Kaggle:")
        logger.error("  kaggle competitions download -c kaggle-measuring-agi -p data/")
        logger.error("  unzip data/kaggle-measuring-agi.zip -d data/")
        return 1
    
    # Load model
    logger.info(f"Loading model from {args.model}...")
    model = load_trained_model(args.model)
    
    # Generate predictions
    submission_df = generate_predictions(model, test_df)
    
    # Save submission
    save_submission(submission_df, args.output)
    
    # Submit to Kaggle if requested
    if args.submit:
        submit_to_kaggle(args.output, args.message)
    else:
        logger.info(f"\nTo submit to Kaggle, run:")
        logger.info(f"  kaggle competitions submit -c kaggle-measuring-agi -f {args.output} -m \"{args.message}\"")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())

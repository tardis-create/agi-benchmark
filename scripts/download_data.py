#!/usr/bin/env python3
"""
Download competition data from Kaggle.

This script handles downloading the AGI Metacognition Benchmark competition data.
It can use Kaggle API credentials or provide instructions for manual download.

Usage:
    python scripts/download_data.py
    python scripts/download_data.py --username YOUR_USERNAME --key YOUR_KEY
"""

import argparse
import json
import logging
import os
import subprocess
import sys
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

COMPETITION = "kaggle-measuring-agi"
DATA_DIR = Path("data")


def setup_kaggle_credentials(username: str, key: str):
    """
    Set up Kaggle API credentials.
    
    Args:
        username: Kaggle username
        key: Kaggle API key
    """
    kaggle_dir = Path.home() / ".kaggle"
    kaggle_dir.mkdir(parents=True, exist_ok=True)
    
    kaggle_json = kaggle_dir / "kaggle.json"
    
    credentials = {
        "username": username,
        "key": key
    }
    
    with open(kaggle_json, 'w') as f:
        json.dump(credentials, f)
    
    # Set proper permissions
    os.chmod(kaggle_json, 0o600)
    logger.info(f"Kaggle credentials saved to {kaggle_json}")


def check_kaggle_auth():
    """Check if Kaggle credentials are configured."""
    kaggle_json = Path.home() / ".kaggle" / "kaggle.json"
    return kaggle_json.exists()


def download_competition_data():
    """Download competition data using Kaggle API."""
    logger.info(f"Downloading competition data for '{COMPETITION}'...")
    
    cmd = [
        "kaggle", "competitions", "download",
        "-c", COMPETITION,
        "-p", str(DATA_DIR)
    ]
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )
        logger.info("Download successful!")
        logger.info(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        logger.error(f"Download failed: {e}")
        logger.error(f"stderr: {e.stderr}")
        return False
    except FileNotFoundError:
        logger.error("Kaggle CLI not found. Please install: pip install kaggle")
        return False


def unzip_data():
    """Unzip the downloaded competition data."""
    zip_file = DATA_DIR / f"{COMPETITION}.zip"
    
    if not zip_file.exists():
        logger.error(f"Zip file not found: {zip_file}")
        return False
    
    logger.info(f"Unzipping {zip_file}...")
    
    try:
        import zipfile
        with zipfile.ZipFile(zip_file, 'r') as zip_ref:
            zip_ref.extractall(DATA_DIR)
        logger.info("Unzip successful!")
        
        # Remove zip file after extraction
        zip_file.unlink()
        logger.info(f"Removed {zip_file}")
        return True
    except Exception as e:
        logger.error(f"Unzip failed: {e}")
        return False


def print_manual_instructions():
    """Print instructions for manual download."""
    print("\n" + "=" * 60)
    print("MANUAL DOWNLOAD INSTRUCTIONS")
    print("=" * 60)
    print(f"""
To download the competition data manually:

1. Visit: https://www.kaggle.com/competitions/{COMPETITION}/data

2. Click "Download All" to get the competition data

3. Extract the zip file to the 'data/' directory:
   unzip {COMPETITION}.zip -d data/

Expected data structure:
    data/
    ├── train.csv
    ├── test.csv
    └── sample_submission.csv

Alternative: Set up Kaggle CLI authentication:
    1. Go to https://www.kaggle.com/settings
    2. Click "Create New Token"
    3. Run this script with --username and --key options
""")
    print("=" * 60)


def verify_data():
    """Verify that required data files exist."""
    required_files = ['train.csv', 'test.csv', 'sample_submission.csv']
    
    print("\n" + "=" * 60)
    print("DATA VERIFICATION")
    print("=" * 60)
    
    all_exist = True
    for file in required_files:
        file_path = DATA_DIR / file
        exists = file_path.exists()
        status = "✓" if exists else "✗"
        print(f"  {status} {file}")
        all_exist = all_exist and exists
    
    if all_exist:
        print("\n✓ All required data files present!")
    else:
        print("\n✗ Some files are missing. Please download the data.")
    
    print("=" * 60)
    return all_exist


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Download AGI Metacognition Benchmark competition data"
    )
    parser.add_argument(
        "--username",
        help="Kaggle username (for setting up credentials)"
    )
    parser.add_argument(
        "--key",
        help="Kaggle API key (for setting up credentials)"
    )
    parser.add_argument(
        "--verify-only",
        action="store_true",
        help="Only verify data, don't download"
    )
    
    args = parser.parse_args()
    
    # Create data directory
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    
    # Verify only mode
    if args.verify_only:
        return 0 if verify_data() else 1
    
    # Setup credentials if provided
    if args.username and args.key:
        setup_kaggle_credentials(args.username, args.key)
    
    # Check if already authenticated
    if not check_kaggle_auth():
        logger.warning("Kaggle credentials not found")
        print_manual_instructions()
        return 1
    
    # Download data
    if download_competition_data():
        unzip_data()
        verify_data()
        return 0
    else:
        print_manual_instructions()
        return 1


if __name__ == "__main__":
    sys.exit(main())

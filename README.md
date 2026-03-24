# AGI Metacognition Benchmark

Kaggle competition entry for Google DeepMind Measuring Progress Toward AGI benchmark.

## Stakeholders
- Pronit
- Samarth  
- Bhram (primary contact)

## Coordination
WhatsApp group: 120363425112714544@g.us

## Timeline
Mar-Apr 2026

## Project Structure
```
agi-benchmark/
├── data/               # Competition datasets (not committed)
├── models/             # Model implementations
├── submissions/        # Kaggle submission files
├── notebooks/          # Exploration and analysis
├── src/                # Source code modules
├── tests/              # Unit tests
├── configs/            # Configuration files
├── docs/               # Documentation
└── scripts/            # Utility scripts
```

## Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install package in editable mode
pip install -e .
```

## Quick Start

```bash
# 1. Set up environment
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 2. Download competition data (requires Kaggle API authentication)
python scripts/download_data.py
# Or manually download from https://www.kaggle.com/competitions/kaggle-measuring-agi/data

# 3. Train baseline model
python src/baseline.py --data-dir data --output models/baseline.pkl

# 4. Generate submission
python scripts/generate_submission.py --model models/baseline.pkl --output submissions/submission.csv

# 5. Submit to Kaggle (optional)
python scripts/generate_submission.py --model models/baseline.pkl --submit --message "Baseline submission"
```

## Testing

For testing without downloading actual competition data:

```bash
# Generate sample data
python scripts/create_sample_data.py

# Use sample data in data/sample/
```

## Development Workflow

1. Create feature branch: `git checkout -b feat/description`
2. Make changes and test
3. Submit via: `kaggle competitions submit -c agi-metacognition -f submissions/submission.csv -m "Description"`

## Resources

- Kaggle Competition: https://www.kaggle.com/competitions/agi-metacognition
- DeepMind Blog: https://deepmind.google/discover/blog/

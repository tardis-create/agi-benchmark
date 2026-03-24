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

1. Download competition data from Kaggle
2. Place in `data/` directory
3. Run baseline model: `python scripts/run_baseline.py`
4. Generate submission: `python scripts/generate_submission.py`

## Development Workflow

1. Create feature branch: `git checkout -b feat/description`
2. Make changes and test
3. Submit via: `kaggle competitions submit -c agi-metacognition -f submissions/submission.csv -m "Description"`

## Resources

- Kaggle Competition: https://www.kaggle.com/competitions/agi-metacognition
- DeepMind Blog: https://deepmind.google/discover/blog/

# Data Schema Documentation

## Overview

This document describes the data format for the AGI Metacognition Benchmark competition.

**Note:** The actual competition data needs to be downloaded from Kaggle using the Kaggle API.

## Expected Data Files

Based on the competition structure, we expect the following data files:

### 1. Training Data (`train.csv`)

| Column | Type | Description |
|--------|------|-------------|
| `id` | int | Unique identifier for each sample |
| `task_type` | str | Cognitive track (learning, metacognition, attention, executive_functions, social_cognition) |
| `input_text` | str | The input prompt/question for the model |
| `target_output` | str | Expected correct output/answer |
| `difficulty` | float | Difficulty rating (0.0 to 1.0) |
| `cognitive_skills` | list | List of specific cognitive skills being tested |

### 2. Test Data (`test.csv`)

| Column | Type | Description |
|--------|------|-------------|
| `id` | int | Unique identifier for each sample |
| `task_type` | str | Cognitive track |
| `input_text` | str | The input prompt/question |

### 3. Sample Submission (`sample_submission.csv`)

| Column | Type | Description |
|--------|------|-------------|
| `id` | int | Identifier matching test data |
| `prediction` | str | Model's predicted output |
| `confidence` | float | Confidence score (0.0 to 1.0) |

## Data Download Instructions

```bash
# Install Kaggle API
pip install kaggle

# Set up Kaggle credentials
# Place kaggle.json in ~/.kaggle/kaggle.json

# Download competition data
kaggle competitions download -c kaggle-measuring-agi

# Unzip to data directory
unzip kaggle-measuring-agi.zip -d data/
```

## Data Directory Structure

```
data/
├── train.csv           # Training data
├── test.csv            # Test data (without targets)
├── sample_submission.csv  # Sample submission format
└── metadata/           # Additional metadata (if provided)
    ├── task_descriptions.json
    └── cognitive_framework.json
```

## Loading Data

```python
import pandas as pd

# Load training data
train_df = pd.read_csv('data/train.csv')

# Load test data
test_df = pd.read_csv('data/test.csv')

# Load sample submission
sample_sub = pd.read_csv('data/sample_submission.csv')
```

## Notes

- Data files are gitignored and should not be committed
- Ensure kaggle.json credentials are also gitignored
- Check for class balance across different cognitive tracks

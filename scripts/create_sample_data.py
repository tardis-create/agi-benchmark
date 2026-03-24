#!/usr/bin/env python3
"""
Create sample data for testing the pipeline.

This script creates mock data that matches the expected schema for testing
when actual competition data is not available.
"""

import pandas as pd
import numpy as np
from pathlib import Path

# Define the five cognitive tracks
TASK_TYPES = [
    'learning',
    'metacognition',
    'attention',
    'executive_functions',
    'social_cognition'
]

# Sample input texts for each task type
SAMPLE_TEXTS = {
    'learning': [
        "Given the following sequence: 2, 4, 8, 16, what comes next and why?",
        "Explain the process of photosynthesis in simple terms.",
        "Learn to identify patterns in this dataset and describe your methodology.",
        "What did you learn from the previous example and how would you apply it?",
        "Teach me about quantum computing using analogies."
    ],
    'metacognition': [
        "How confident are you in your answer and what are its limitations?",
        "What steps did you take to arrive at this conclusion?",
        "What don't you know that would help answer this better?",
        "Reflect on your reasoning process and identify potential biases.",
        "How would you verify your answer is correct?"
    ],
    'attention': [
        "Find the word 'apple' in this paragraph: The pear is near the apple tree.",
        "Focus on the numbers only: abc123def456ghi789",
        "Identify all instances where the subject is 'it' in the passage.",
        "What color is mentioned most frequently in this description?",
        "Filter out all negative sentiment from this review."
    ],
    'executive_functions': [
        "Plan a route from New York to Los Angeles visiting 3 specific cities.",
        "Prioritize these tasks based on urgency and importance.",
        "Make a decision with incomplete information: invest in A or B?",
        "Organize these concepts into a logical hierarchy.",
        "Create a step-by-step procedure to solve this problem."
    ],
    'social_cognition': [
        "What is the person feeling based on their tone: 'I can't believe you did that'?",
        "Interpret this sarcastic comment in a professional setting.",
        "What motivates the character in this scenario?",
        "How would different cultures interpret this gesture?",
        "Explain the unspoken dynamics in this conversation."
    ]
}

# Sample target outputs
SAMPLE_TARGETS = {
    'learning': [
        "32, following the pattern of doubling the previous number (powers of 2)",
        "Photosynthesis converts light energy into chemical energy...",
        "I identified temporal patterns with a 90% confidence...",
        "The previous example showed that X leads to Y...",
        "Quantum computing is like having multiple coins spinning..."
    ],
    'metacognition': [
        "95% confident, limitations: lack of context about...",
        "1. Analyzed the question, 2. Retrieved relevant knowledge...",
        "I would benefit from knowing the specific domain expertise...",
        "I noticed I may have confirmation bias favoring...",
        "Cross-reference with authoritative sources and test predictions"
    ],
    'attention': [
        "Found 'apple' at position 20",
        "123, 456, 789",
        "Found 3 instances at positions 12, 45, 78",
        "Blue appears 7 times",
        "Filtered to: The product quality was excellent and delivery fast"
    ],
    'executive_functions': [
        "NY -> Chicago -> Denver -> LA",
        "Priority: 1. Urgent task, 2. Important task...",
        "Choose A: higher expected return despite higher risk...",
        "Root -> Category -> Subcategory -> Item",
        "1. Define problem, 2. Gather data, 3. Analyze, 4. Implement"
    ],
    'social_cognition': [
        "The person is likely feeling anger or disappointment",
        "The sarcasm indicates frustration with...",
        "The character is motivated by desire for...",
        "Western cultures may see this as polite, Eastern as...",
        "There's a power dynamic where person A dominates..."
    ]
}


def create_sample_train(n_samples=100):
    """Create sample training data."""
    np.random.seed(42)
    
    data = []
    for i in range(n_samples):
        task_type = np.random.choice(TASK_TYPES)
        texts = SAMPLE_TEXTS[task_type]
        targets = SAMPLE_TARGETS[task_type]
        
        text_idx = np.random.randint(0, len(texts))
        target_idx = np.random.randint(0, len(targets))
        
        # Add some variation
        variation = np.random.randint(0, 100)
        
        data.append({
            'id': i,
            'task_type': task_type,
            'input_text': f"{texts[text_idx]} [Variation: {variation}]",
            'target_output': targets[target_idx],
            'difficulty': np.random.uniform(0.3, 0.9),
            'cognitive_skills': [task_type]
        })
    
    df = pd.DataFrame(data)
    return df


def create_sample_test(n_samples=20):
    """Create sample test data."""
    np.random.seed(43)
    
    data = []
    for i in range(n_samples):
        task_type = np.random.choice(TASK_TYPES)
        texts = SAMPLE_TEXTS[task_type]
        
        text_idx = np.random.randint(0, len(texts))
        
        data.append({
            'id': i,
            'task_type': task_type,
            'input_text': f"{texts[text_idx]} [Test Variation]"
        })
    
    df = pd.DataFrame(data)
    return df


def create_sample_submission(n_samples=20):
    """Create sample submission file."""
    np.random.seed(44)
    
    data = []
    task_types = np.random.choice(TASK_TYPES, n_samples)
    
    for i in range(n_samples):
        data.append({
            'id': i,
            'prediction': task_types[i],
            'confidence': np.random.uniform(0.6, 0.99)
        })
    
    df = pd.DataFrame(data)
    return df


def main():
    """Generate sample data files."""
    data_dir = Path("data")
    data_dir.mkdir(parents=True, exist_ok=True)
    
    print("Creating sample data for testing...")
    
    # Create train.csv
    train_df = create_sample_train(100)
    train_path = data_dir / "train.csv"
    train_df.to_csv(train_path, index=False)
    print(f"✓ Created {train_path} ({len(train_df)} rows)")
    
    # Create test.csv
    test_df = create_sample_test(20)
    test_path = data_dir / "test.csv"
    test_df.to_csv(test_path, index=False)
    print(f"✓ Created {test_path} ({len(test_df)} rows)")
    
    # Create sample_submission.csv
    sub_df = create_sample_submission(20)
    sub_path = data_dir / "sample_submission.csv"
    sub_df.to_csv(sub_path, index=False)
    print(f"✓ Created {sub_path} ({len(sub_df)} rows)")
    
    print("\n" + "=" * 60)
    print("SAMPLE DATA SUMMARY")
    print("=" * 60)
    print(f"\nTraining data: {len(train_df)} samples")
    print(f"  - Task types: {train_df['task_type'].value_counts().to_dict()}")
    print(f"  - Avg difficulty: {train_df['difficulty'].mean():.2f}")
    
    print(f"\nTest data: {len(test_df)} samples")
    print(f"  - Task types: {test_df['task_type'].value_counts().to_dict()}")
    
    print("\n" + "=" * 60)
    print("NOTE: This is SAMPLE DATA for testing purposes.")
    print("For actual competition, use: python scripts/download_data.py")
    print("=" * 60)


if __name__ == "__main__":
    main()

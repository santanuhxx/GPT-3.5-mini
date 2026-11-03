from typing import List , Dict, Optional , Tuple, Union
import numpy as np

def calculate_accuracy(predictions: List[int], labels: List[int]) -> float:
    """
    Calculate the accuracy of predictions against the true labels.

    Args:
        predictions (List[int]): A list of predicted labels.
        labels (List[int]): A list of true labels.

    Returns:
        float: The accuracy as a percentage.
    """
    if len(predictions) != len(labels):
        raise ValueError("The length of predictions and labels must be the same.")
    
    correct_predictions = sum(p == l for p, l in zip(predictions, labels))
    accuracy = correct_predictions / len(labels) * 100
    return accuracy 
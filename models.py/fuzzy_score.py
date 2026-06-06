import skfuzzy as fuzz
import numpy as np

def calculate_score(
        original_length,
        summary_length
):

    ratio = (
        summary_length /
        original_length
    ) * 100

    if ratio < 20:
        return 95

    elif ratio < 40:
        return 85

    elif ratio < 60:
        return 75

    else:
        return 65
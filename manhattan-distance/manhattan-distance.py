import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    x_array = np.array(x)
    y_array = np.array(y)

    total = np.abs(x_array - y_array).sum()
    return total
    pass
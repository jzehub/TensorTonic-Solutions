import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    x_a= np.array(x, dtype=float)
    y_a = np.array(y, dtype=float)

    total = np.sqrt(np.sum((x_a - y_a)**2))
    return total
    pass
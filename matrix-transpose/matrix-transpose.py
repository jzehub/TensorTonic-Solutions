import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    pass
    arr = np.array(A)
    rows, columns = arr.shape
    tranpose = np.empty([columns, rows])

    for i in range(rows):
        for j in range(columns):
            tranpose[j][i] = arr[i][j]
    return tranpose
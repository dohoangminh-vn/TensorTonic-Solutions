import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    arr = np.asarray(A)
    N, M = arr.shape
    result = np.empty((M, N), dtype=arr.dtype)
    for j in range(M):
        result[j, :] = arr[:, j]
    return result

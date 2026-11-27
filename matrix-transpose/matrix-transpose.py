import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A = np.asarray(A)
    N, M = A.shape
    result = np.empty((M, N), dtype=A.dtype)
    for j in range(M):
        result[j, :] = A[:, j]
    return result

import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    np.asarray(x, dtype=float)
    np.asarray(p, dtype=float)
    ev = np.dot(x, p)

    return float(ev)
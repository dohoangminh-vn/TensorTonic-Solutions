import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    r = 0
    for i in range(len(x)):
        r =  r + x[i]*y[i]
    return r
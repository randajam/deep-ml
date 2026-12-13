import numpy as np

def outer(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Outer product of 1-D arrays a and b via broadcasting."""
    res = []
    for i in range(len(a)):
        
        res.append(b * a[i])

    return np.array(res)


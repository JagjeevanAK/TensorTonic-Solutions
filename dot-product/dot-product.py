import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    arr1 = np.array(x);
    arr2 = np.array(y);
    
    dot = np.dot(arr1, arr2)
    
    return dot
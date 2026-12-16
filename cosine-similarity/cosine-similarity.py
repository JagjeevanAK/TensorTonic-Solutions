import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    arr1 = np.array(a)
    arr2 = np.array(b)

    dot = np.dot(arr1, arr2)

    nor1 = np.linalg.norm(arr1)
    nor2 = np.linalg.norm(arr2)

    if nor1 == 0 or nor2 ==0 :
        return 0
    
    cosine = dot / (nor1 * nor2)

    return cosine
    pass
#The following code normalises the coordinates of a vector.
import numpy as np

def normalize_3d(v: list) -> np.ndarray:

    v = np.asarray(v, dtype=float)
    norm = np.linalg.norm(v, axis=-1, keepdims=True)
    return np.divide(v, norm , out = np.zeros_like(v), where= norm != 0)
    pass
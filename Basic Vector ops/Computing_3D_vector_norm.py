# The following code computes the euclidean length of a vector or a batch of vectors.
import numpy as np

def vector_norm_3d(v: list) -> float | np.ndarray:

    v = np.asarray(v, dtype=np.float64)
    return np.sqrt(np.sum(v ** 2, axis=-1))
    pass
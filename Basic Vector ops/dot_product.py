# Following is a dot product of two vectors outputted as float.
import numpy as np

def dot_product(x: list, y: list) -> float:
    a = np.asarray(x,dtype = np.float64)
    b = np.asarray(y,dtype = np.float64)
    return float(np.dot(a,b))
    pass
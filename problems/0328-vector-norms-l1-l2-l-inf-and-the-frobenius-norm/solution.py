import numpy as np
import math

def compute_norm(arr: np.ndarray, norm_type: str) -> float:
    """
    Compute the specified norm of the input array.

    'l1', 'l2' and 'linf' are entrywise norms and accept a 1D or 2D array.
    'frobenius' is a matrix norm and must raise a ValueError if arr is not 2D.

    Args:
        arr: Input numpy array (1D or 2D)
        norm_type: Type of norm ('l1', 'l2', 'linf', or 'frobenius')

    Returns:
        The computed norm as a float
    """

    if np.isscalar(arr[0]) and norm_type == "frobenius":
            raise ValueError("Frobenius norm applied to non-2D vector")

    if norm_type == "l1":
        res = np.sum(np.abs(arr))

    elif norm_type == "l2" or norm_type == "frobenius":
        res = np.sqrt(np.sum(np.abs(arr)**2))

    elif norm_type == "linf":
        res = np.max((np.abs(arr)))

    else:
        raise ValueError("Invalid norm type")

    return float(res)

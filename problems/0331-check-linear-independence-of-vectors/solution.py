import numpy as np

def is_linearly_independent(vectors: list[list[float]]) -> bool:
    """
    Check if a set of vectors is linearly independent.
    
    Args:
        vectors: List of vectors, where each vector is a list of floats.
                 All vectors must have the same dimension.
        
    Returns:
        True if vectors are linearly independent, False otherwise.
    """
    if not vectors:
        return True

    A = np.array(vectors, dtype=float)
    return matrix_rank(A) == A.shape[0]

def matrix_rank(A, tol=1e-10):
    A = np.array(A, dtype=float, copy=True)
    m, n = A.shape
    rank = 0

    for col in range(n):
        if rank == m:
            break

        # Buscar el mayor valor absoluto en la columna
        pivot = rank + np.argmax(np.abs(A[rank:, col]))

        # Si todos son prácticamente cero, saltar la columna
        if abs(A[pivot, col]) <= tol:
            continue

        # Colocar el pivote en la fila actual
        A[[rank, pivot]] = A[[pivot, rank]]

        # Hacer ceros debajo del pivote
        for row in range(rank + 1, m):
            factor = A[row, col] / A[rank, col]
            A[row, col:] -= factor * A[rank, col:]

        rank += 1

    return rank
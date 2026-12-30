import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:

    res = []
    rows = len(matrix)
    cols = len(matrix[0])

    if mode == "row":
        for row in matrix:
            res.append(np.mean(row))
    else:
        res = np.mean(matrix, axis = 0).tolist()
        
    return res
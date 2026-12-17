def determinant_4x4(matrix: list[list[int|float]]) -> float:
    n = len(matrix)
    if n == 1:
        return matrix[0][0]
    determinant = 0
    for i in range(n):
        minor = [row[:i] + row[i+1:] for row in matrix[1:]]
        determinant += ((-1)**i * matrix[0][i] * determinant_4x4(minor))
    return determinant
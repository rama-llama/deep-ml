def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    # Your code here
    new_matrix = []
    for x in range(len(a[0])):
        mat = []
        for i in range(len(a)):
            mat.append(a[i][x])
        new_matrix.append(mat)
    return new_matrix
    
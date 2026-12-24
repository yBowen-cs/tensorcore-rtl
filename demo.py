"""Exact software reference for the first signed INT8 projection."""
def matmul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    for matrix in (a, b):
        if not matrix or not matrix[0] or any(len(row) != len(matrix[0]) for row in matrix):
            raise ValueError("Each matrix must be rectangular and nonempty.")
        if any(type(v) is not int or not -128 <= v <= 127 for row in matrix for v in row):
            raise ValueError("Operands must be signed INT8.")
    if len(a[0]) != len(b):
        raise ValueError("Inner dimensions must match.")
    cols = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col)) for col in cols] for row in a]


if __name__ == "__main__":
    inputs = [[2, -1, 3], [1, 0, -2]]
    weights = [[1, -2], [3, 1], [2, 0]]
    print("INT8 software reference | exact sums")
    print("Input:", inputs)
    print("Weights:", weights)
    print("Output:", matmul(inputs, weights))

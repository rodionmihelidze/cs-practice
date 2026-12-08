
import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    table = np.arange(rows * columns).reshape(rows, columns)
    return table.tolist()


def rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int
) -> list[list[float]]:
    arr = np.array(matrix)

    result = arr[row_start:row_stop, column_start:column_stop]

    return result.tolist()


def replace_rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
    value: float
) -> list[list[float]]:
    arr = np.array(matrix).copy()

    arr[row_start:row_stop, column_start:column_stop] = value

    return arr.tolist()


def matrix_vector_product(
    matrix: list[list[float]],
    vector: list[float]
) -> list[float]:
    arr_matrix = np.array(matrix)
    arr_vector = np.array(vector)

    result = arr_matrix @ arr_vector

    return result.tolist()


def matrix_multiply(
    left: list[list[float]],
    right: list[list[float]]
) -> list[list[float]]:
    result = np.array(left) @ np.array(right)

    return result.tolist()


def transpose_matrix(
    matrix: list[list[float]]
) -> list[list[float]]:
    result = np.array(matrix).T

    return result.tolist()


def solve_system(
    matrix: list[list[float]],
    vector: list[float]
) -> list[float]:
    result = np.linalg.solve(
        np.array(matrix),
        np.array(vector)
    )

    return [round(float(x), 6) for x in result]


def tensor_channel_mean(tensor: list) -> list:
    arr = np.array(tensor)

    result = arr.mean(axis=-1)

    return result.tolist()


def point_distance(
    first: list[float],
    second: list[float]
) -> float:
    point1 = np.array(first)
    point2 = np.array(second)

    result = np.linalg.norm(point1 - point2)

    return round(float(result), 6)

import os
import numpy as np
import scipy

class equation:
    left_hand_side: dict[str, int]
    right_hand_side: tuple[int, int]

class between(equation):
    def __init__(self, id: str, first: str, second: str):
        self.left_hand_side = dict[str, int]()
        self.right_hand_side = tuple[int, int]()
        self.left_hand_side[id] = -2
        self.left_hand_side[first] = 1
        self.left_hand_side[second] = 1
        self.right_hand_side = (0, 0)

class vector(equation):
    def __init__(self, id: str, source: str, dx: int, dy: int):
        self.left_hand_side = dict[str, int]()
        self.right_hand_side = tuple[int, int]()
        self.left_hand_side[id] = 1
        self.left_hand_side[source] = -1
        self.right_hand_side = (dx, dy)

class coordinate(equation):
    def __init__(self, id: str, x: int, y: int):
        self.left_hand_side = dict[str, int]()
        self.right_hand_side = tuple[int, int]()
        self.left_hand_side[id] = 1
        self.right_hand_side = (x, y)

def echeleon_reduce(matrix: np.array):
    for row in range(matrix.shape[0]):
        if matrix[row, row] == 0:
            found = False
            for other_row in range(row + 1, matrix.shape[0]):
                if matrix[other_row, row] != 0:
                    found = True
                    matrix[[row, other_row]] = matrix[[other_row, row]]
                    # TODO: vector rearrange
                    break
            if not found:
                for other_col in range(row + 1, matrix.shape[1]):
                    if matrix[row, other_col] != 0:
                        found = True
                        matrix[:, [row, other_col]] = matrix[:, [other_col, row]]
                        # TODO: vector rearrange
                        break
            if not found:
                raise Exception()
        for other_row in range(row):
            matrix[[row]] = matrix[[row]] - matrix[[other_row]] * matrix[row, other_row] / matrix[other_row, other_row]
        if matrix[row, row] == 0:
            raise Exception()
    print(matrix)

def solve(filename):
    filepath = os.path.join(os.path.dirname(__file__), filename)

    variable_map = {'SHOVEL': 0, 'X': 1}
    variables = ['SHOVEL', 'X']

    equations = list[equation]()
    with open(filepath) as f:
        for line in f:
            twoparts = line.strip().split(' is ')
            def_list = twoparts[1].split(' ')

            variable_name = twoparts[0]
            current_variables = [variable_name]

            match def_list[0]:
                case 'between':
                    first = def_list[1]
                    second = def_list[3]
                    equations.append(between(variable_name, first, second))
                    current_variables.extend([first, second])
                case 'at':
                    coor = def_list[1].split(',')
                    equations.append(coordinate(variable_name, int(coor[0]), int(coor[1])))
                case _:
                    vect = def_list[0].split(',')
                    equations.append(vector(variable_name, def_list[2], int(vect[0]), int(vect[1])))
                    current_variables.append(def_list[2])
            for variable in current_variables:
                if variable not in variables:
                    variable_map[variable] = len(variables)
                    variables.append(variable)

    matrix = np.zeros((len(equations), len(variables)), dtype=int)
    rhs_vector_x = np.zeros((len(equations), 1), dtype=int)
    rhs_vector_y = np.zeros((len(equations), 1), dtype=int)
    for i, eq in enumerate(equations):
        rhs_vector_x[i, 0] = eq.right_hand_side[0]
        rhs_vector_y[i, 0] = eq.right_hand_side[1]
        for k, v in eq.left_hand_side.items():
            matrix[i, variable_map[k]] = v

    needed_variables = np.zeros((len(variables)), dtype=bool)
    needed_equations = np.zeros((len(equations)), dtype=bool)
    needed_variables[variable_map['X']] = True
    while True:
        changed = False
        for col in np.ndarray.tolist(np.where(needed_variables)[0]):
            for row in np.ndarray.tolist(np.where(matrix[:, col] != 0)[0]):
                if not needed_equations[row]:
                    needed_equations[row] = True
                    changed = True
        for row in np.ndarray.tolist(np.where(needed_equations)[0]):
            for col in np.ndarray.tolist(np.where(matrix[row, :] != 0)[0]):
                if not needed_variables[col]:
                    needed_variables[col] = True
                    changed = True
        if not changed:
            break
    matrix = matrix[needed_equations, :]
    matrix = matrix[:, needed_variables]
    echeleon_reduce(matrix)
    rhs_vector_x = rhs_vector_x[needed_equations]
    rhs_vector_y = rhs_vector_y[needed_equations]

    #solx = np.dot(np.invert(matrix), rhs_vector_x)
    #soly = np.dot(np.invert(matrix), rhs_vector_y)
    solx = np.linalg.solve(matrix, rhs_vector_x)
    soly = np.linalg.solve(matrix, rhs_vector_y)

    print(f'SHOVEL: {(solx[0][0][0])},{(soly[0][0][0])}')
    print(f'X: {(solx[0][1][0])},{(soly[0][1][0])}')

if __name__ == "__main__":
    #solve("test.in")
    solve("input.in")
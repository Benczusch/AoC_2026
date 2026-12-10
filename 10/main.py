import os
import numpy as np
import math

INF = np.inf
directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
def print_grid(grid):
    print('\n'.join([''.join(row) for row in grid]))

def solve(filename):
    filepath = os.path.join(os.path.dirname(__file__), filename)
    grids = [[]]
    with open(filepath) as f:
        for line in f:
            L = line.strip()
            if len(L) == 0:
                grids.append([])
            else:
                grids[-1].append(list(L))

    sol = 1
    heading = []
    progress_maps = []
    for grid in grids:
        print_grid(grid)
        heading.append({})
        robots = []
        shelters = []
        route = [[np.uint16(0) if c == 'S' else INF for c in row] for row in grid]
        whose = [[-1 for _ in row] for row in grid]
        shelter_id = 0
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == '@':
                    robots.append((row, col))
                if grid[row][col] == 'S':
                    whose[row][col] = shelter_id
                    shelter_id += 1
                    shelters.append((row, col))
        changed = True
        n = False
        while changed:
            changed = False
            for row in range(len(grid)):
                for col in range(len(grid[row])):
                    if grid[row][col] in ['.', '@']:
                        poss = INF
                        for direction in directions:
                            if poss > route[row - direction[0]][col - direction[1]]:
                                poss = route[row - direction[0]][col - direction[1]]
                                who = whose[row - direction[0]][col - direction[1]]
                        if poss + 1 < route[row][col]:
                            changed = True
                            route[row][col] = poss + 1
                            whose[row][col] = who
        s = 0
        for sp in robots:
            s += route[sp[0]][sp[1]]
            heading[-1][sp] = shelters[whose[sp[0]][sp[1]]]
        sol *= s
        progress_maps.append(route)
    print(sol)
    print(heading)

    def recursive_grid_init(dimensions, default_value):
        if len(dimensions) == 1:
            return [default_value for _ in range(dimensions[0])]
        else:
            return [recursive_grid_init(dimensions[1:], default_value) for _ in range(dimensions[0])]

    def set_at_index(array, index, value):
        if len(index) == 1:
            array[index[0]] = value
        else:
            set_at_index(array[index[0]], index[1:], value)

    def get_at_index(array, index):
        if len(index) == 1:
            return array[index[0]]
        else:
            return get_at_index(array[index[0]], index[1:])

    def sparse_get_at_index(sparse_array, index):
        if index in sparse_array:
            return sparse_array[index]
        else:
            return np.inf

    def hyper_index_from(point_list):
        ret = []
        for point in point_list:
            ret.append(point[0])
            ret.append(point[1])
        return ret

    def distance_from_shelter(point, grid_id):
        distance = 0
        for i in range(len(point) // 2):
            distance += progress_maps[grid_id][point[i * 2]][point[i * 2 + 1]] ** 2
        return round(math.sqrt(distance))

    solution = 1
    for i, grid in enumerate(grids):
        robots = list(heading[i].keys())
        shelters = list(heading[i].values())

        assert(len(robots) == len(shelters))

        hyper_state_list = []
        for r in robots:
            hyper_state_list.append(r[0])
            hyper_state_list.append(r[1])
        goal_list = []
        for s in shelters:
            goal_list.append(s[0])
            goal_list.append(s[1])
        hyper_state = tuple(hyper_state_list)
        goal = tuple(goal_list)

        frontier = [(hyper_state, distance_from_shelter(hyper_state, i), 0)]
        seen = set()
        seen.add(hyper_state)

        found = False
        while not found:
            next = None
            best_priority = INF
            step_count = -1
            for j, (position, distance, steps) in enumerate(frontier):
                if distance + steps < best_priority:
                    best_priority = distance + steps
                    next = position
                    step_count = steps
                    next_id = j

            frontier.pop(next_id)
            for direction in directions:
                neighbour = []
                for dim in range(len(hyper_state) // 2):
                    row = next[2 * dim]
                    col = next[2 * dim + 1]
                    if grid[row + direction[0]][col + direction[1]] == '#':
                        neighbour += [row, col]
                    else:
                        neighbour += [row + direction[0], col + direction[1]]
                neighbour = tuple(neighbour)
                if neighbour == goal:
                    solution *= step_count + 1
                    print(step_count + 1)
                    found = True
                    break
                if neighbour not in seen:
                    seen.add(neighbour)
                    frontier.append((neighbour, distance_from_shelter(neighbour, i), step_count + 1))

    print(solution)
                



        
if __name__ == "__main__":
    solve("test.in")
    solve("input.in")
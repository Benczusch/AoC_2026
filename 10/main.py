import os
import numpy as np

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

    solution = 1
    for i, grid in enumerate(grids):
        if i == 10:
            continue
        robots = list(heading[i].keys())
        shelters = list(heading[i].values())

        assert(len(robots) == len(shelters))

        dimensions = [row, col] * len(robots)

        #routes = recursive_grid_init(dimensions, INF)
        sparse_routes = {}

        robots_hyper_index = hyper_index_from(robots)

        checked = set()
        to_check = set([tuple(robots_hyper_index)])

        #set_at_index(routes, shelter_hyper_index, 0)
        sparse_routes[tuple(robots_hyper_index)] = np.uint8(0)
        step = 0
        #while get_at_index(routes, hyper_index_from(shelters)) == INF:
        goal = tuple(hyper_index_from(shelters))
        while not goal in to_check: #sparse_get_at_index(sparse_routes, tuple(hyper_index_from(shelters))) == INF:
            step += 1
            print(f"Step {step}: {len(to_check)} possible positions")
            new_to_check = set()
            for field in to_check:
                checked.add(tuple(field))
                #route_here = get_at_index(routes, field)
                #route_here = sparse_get_at_index(sparse_routes, tuple(field))
                for direction in directions:
                    new_position = []
                    for robot_id in range(len(robots)):
                        current_position = (field[2 * robot_id], field[2 * robot_id + 1])
                        if grid[current_position[0] + direction[0]][current_position[1] + direction[1]] != '#':
                            new_position.append(current_position[0] + direction[0])
                            new_position.append(current_position[1] + direction[1])
                        else:
                            new_position.append(current_position[0])
                            new_position.append(current_position[1])
                    if tuple(new_position) not in checked:
                        new_to_check.add(tuple(new_position))

                        #if get_at_index(routes, new_position) > route_here + 1:
                        #if sparse_get_at_index(sparse_routes, tuple(new_position)) > route_here + 1:
                            #set_at_index(routes, new_position, route_here + 1)
                            #sparse_routes[tuple(new_position)] = route_here + np.uint8(1)
            #checked.clear()
            #checked = to_check
            to_check = new_to_check
        #print(get_at_index(routes, hyper_index_from(shelters)))
        print(step)#sparse_get_at_index(sparse_routes, tuple(hyper_index_from(shelters))))
        solution *= step#sparse_get_at_index(sparse_routes, tuple(hyper_index_from(shelters)))
    print(solution)


        
if __name__ == "__main__":
    #solve("test.in")
    solve("input.in")
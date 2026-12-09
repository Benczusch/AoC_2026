import os

def decode(char: str):
    assert len(char) == 1
    assert char in ['-', 'J', '7', 'L', 'F', '|', '#']
    openings = dict[str, bool]()
    openings['L'] = char in ['-', 'J', '7']
    openings['R'] = char in ['-', 'L', 'F']
    openings['U'] = char in ['|', 'L', 'J']
    openings['D'] = char in ['|', '7', 'F']
    return openings

def element_from_opened_directions(opened: set[str]):
    assert len(opened) == 2
    if 'L' in opened:
        if 'R' in opened:
            return '-'
        if 'U' in opened:
            return 'J'
        if 'D' in opened:
            return '7'
    if 'R' in opened:
        if 'U' in opened:
            return 'L'
        if 'D' in opened:
            return 'F'
    if 'U' in opened:
        if 'D' in opened:
            return '|'
    raise Exception()

def print_time(grid):
    time = 0
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            cost = 0
            match grid[row][col]:
                case '|':
                    cost = 2
                case '-':
                    cost = 3
                case 'F':
                    cost = 5
                case '7':
                    cost = 7
                case 'L':
                    cost = 11
                case 'J':
                    cost = 13
            position_factor = (1 + row + col * 1000)
            time += position_factor * cost
    return time

def solve(filename):
    filepath = os.path.join(os.path.dirname(__file__), filename)
    grid = list[list[str | None]]()
    with open(filepath) as f:
        for line in f:
            grid.append([char if char != '.' else None for char in line.strip()])

    directions = {'L': (0, -1), 'R': (0, 1), 'U': (-1, 0), 'D': (1, 0)}
    mirror_directions = {'R': (0, -1), 'L': (0, 1), 'D': (-1, 0), 'U': (1, 0)}
    mirror = {'L': 'R', 'R': 'L', 'U': 'D', 'D': 'U'}

    def in_bounds(row: int, col: int):
        return row >= 0 and col >= 0 and row < len(grid) and col < len(grid[0])
    def grid_at(row, col, _grid):
        if not in_bounds(row, col):
            return '#'
        else:
            return _grid[row][col]
    def opened(row, col, direction, _grid):
        return decode(grid_at(row, col, _grid))[direction]
    def print_grid(_grid):
        for line in _grid:
            print(''.join(['.' if char is None else str(char) for char in line]))
    def grid_full(_grid):
        for row in grid:
            for element in row:
                if element is None:
                    return False
        return True
    def neighbour_direction_status_of(row, col, _grid):
        closed_directions = set()
        opened_directions = set()
        for dir_char, direction in mirror_directions.items():
            if grid_at(row + direction[0], col + direction[1], _grid) is not None:
                if opened(row + direction[0], col + direction[1], dir_char, _grid):
                    opened_directions.add(mirror[dir_char])
                else:
                    closed_directions.add(mirror[dir_char])
        assert len(opened_directions) <= 2 and len(closed_directions) <= 2
        return opened_directions, closed_directions
    def sensible_fill(_grid):
        changed = True
        while changed:
            changed = False
            for row in range(len(_grid)):
                for col in range(len(_grid[row])):
                    if _grid[row][col] is None:
                        opened_directions, closed_directions = neighbour_direction_status_of(row, col, _grid)
                        if len(closed_directions) == 2:
                            opened_directions = set(['L', 'R', 'U', 'D']).difference(closed_directions)
                        if len(opened_directions) == 2:
                            _grid[row][col] = element_from_opened_directions(opened_directions)
                            changed = True
        return _grid
    def is_grid_valid(_grid):
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if _grid[row][col] is not None:
                    for opening_direction, open in decode(_grid[row][col]).items():
                        if open:
                            drdc = directions[opening_direction]
                            neighbour = grid_at(row + drdc[0], col + drdc[1],_grid)
                            if neighbour is None:
                                continue
                            if not decode(neighbour)[mirror[opening_direction]]:
                                return False
        return True
    def small_closed_loop(_grid):
        labeling = []
        for row in range(len(grid)):
            labeling.append([])
            for col in range(len(grid[row])):
                labeling[-1].append(None)

        next_label = 0
        found_loop = False
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if _grid[row][col] not in [None, '#'] and labeling[row][col] is None:
                    if found_loop:
                        return True
                    labeling[row][col] = next_label
                    count = 1
                    for dirstr, open in decode(_grid[row][col]).items():
                        if open:
                            next = (row + directions[dirstr][0], col +  directions[dirstr][1])
                            last_direction = dirstr
                            while grid_at(next[0], next[1], _grid) not in [None, '#']:
                                if labeling[next[0]][next[1]] is None:
                                    labeling[next[0]][next[1]] = next_label
                                    count += 1
                                    for dirstr_n, open_n in decode(_grid[next[0]][next[1]]).items():
                                        if open_n and dirstr_n != mirror[last_direction]:
                                            next = (next[0] + directions[dirstr_n][0], next[1] +  directions[dirstr_n][1])
                                            last_direction = dirstr_n
                                            break
                                else:
                                    found_loop = True
                                    break

                    next_label += 1
        #print_grid(labeling)
        return False

    def linear_solution():
        grid = sensible_fill(grid)
        print_grid(grid)
        assumptions_to_check = list[list[tuple[tuple[int, int],str]]]()
        assumptions_to_check.append([])
        count = 0
        while len(assumptions_to_check) > 0:
            assumption = assumptions_to_check.pop()
            count += 1
            depth = len(assumption) + 10
            #print(f'Assumption {count}: {', '.join([f'{elem[1]} at ({elem[0][0]},{elem[0][1]})' for elem in assumption])}')
            theory_grid = [r[:] for r in grid]
            for place, theory in assumption:
                try:
                    theory_grid = sensible_fill(theory_grid)
                    theory_grid[place[0]][place[1]] = theory
                except:
                    print("\tCan't fill sensibly")
                    continue
            if not is_grid_valid(theory_grid):
                print('\tInvalid grid')
            elif small_closed_loop(theory_grid):
                print('\tSmall loop found')
            else:
                found_empty = False
                for row in range(len(theory_grid)):
                    for col in range(len(theory_grid[row])):
                        if theory_grid[row][col] is None:
                            for th in ['|', '-', 'F', 'L', 'J', '7']:
                                fits = True
                                for dirstr, isopen in decode(th).items():
                                    n = grid_at(row + directions[dirstr][0], col + directions[dirstr][1], theory_grid)

                                    fits &= (n is None) or (isopen and decode(n)[mirror[dirstr]]) or (not isopen and not decode(n)[mirror[dirstr]])
                                if fits:
                                    assumptions_to_check.append(assumption + [((row, col), th)])
                            found_empty = True
                            break
                    if found_empty: break
                if not found_empty:
                    grid = theory_grid
                    print("FOUND SOLUTION")
                    break

    def recursive_wfc(previous_grid, new_assumption):
        new_grid = [r[:] for r in previous_grid]
        if new_assumption is not None:
            new_grid[new_assumption[0][0]][new_assumption[0][1]] = new_assumption[1]
        try:
            new_grid = sensible_fill(new_grid)
        except:
            print("\tCan't fill sensibly")
            return None
        if not is_grid_valid(new_grid):
            print('\tInvalid grid')
            return None
        elif small_closed_loop(new_grid):
            print('\tSmall loop found')
            return None
        
        found_empty = False
        for row in range(len(new_grid)):
            for col in range(len(new_grid[row])):
                if new_grid[row][col] is None:
                    for th in ['|', '-', 'F', 'L', 'J', '7']:
                        fits = True
                        for dirstr, isopen in decode(th).items():
                            n = grid_at(row + directions[dirstr][0], col + directions[dirstr][1], new_grid)

                            fits &= (n is None) or (isopen and decode(n)[mirror[dirstr]]) or (not isopen and not decode(n)[mirror[dirstr]])
                        if fits:
                            match recursive_wfc(new_grid, ((row, col), th)):
                                case None:
                                    pass
                                case solution:
                                    return solution
                    found_empty = True
                    break
            if found_empty: break
        if not found_empty:
            return new_grid
        

    grid = sensible_fill(grid)
    print_grid(grid)
    grid = recursive_wfc(grid, None)
    print_grid(grid)
    print(print_time(grid))
            

if __name__ == "__main__":
    solve("test.in")
    solve("input.in")
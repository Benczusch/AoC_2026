import os

def solve(filename):
    filepath = os.path.join(os.path.dirname(__file__), filename)
    grid = list[list[bool]]()
    with open(filepath) as f:
        for line in f:
            grid.append([field == '#' for field in list(line.strip())])
    print(grid)
    count = 0
    def grid_at(row : int, col :int):
        if row >= 0 and row < len(grid) and col >= 0 and col < len(grid[row]):
            return grid[row][col]
        return False
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col]:
                for other_row in range(len(grid)):
                    for other_col in range(len(grid[row])):
                        if row == other_row and col == other_col or not grid[other_row][other_col]:
                            continue
                        dR = (other_row - row - (other_col - col))
                        dC = (other_col - col + other_row - row)
                        if dR % 2 > 0 or dC % 2 > 0:
                            continue
                        dR //= 2
                        dC //= 2

                        if grid_at(row + dR, col + dC) and grid_at(row + dC, col - dR):
                            count += 1
                            #print(f"{row}, {col} - {other_row}, {other_col}")


                #for side in range(min(len(grid) - row - 1, len(grid[row]) - col - 1)):
                #    if grid[row + side + 1][col] and grid[row][col + side + 1] and grid[row + side + 1][col+side + 1]:
                #        count += 1
    print(count // 4)



if __name__ == "__main__":
    solve("test.in")
    solve("input.in")
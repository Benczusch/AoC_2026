import os
import numpy as np
import math

def solve(filename):
    filepath = os.path.join(os.path.dirname(__file__), filename)
    connections = dict[int, list[int]]()
    with open(filepath) as f:
        for line in f:
            split = line.strip().split('-')
            connections[split[0]] = [x for x in split[1].split(',')]
    #print(connections)

    nodes = set(connections.keys())
    for more_nodes in connections.values():
        for node in more_nodes:
            nodes.add(node)
    nodes = list(nodes)

    id_map = {}
    for i, node in enumerate(nodes):
        id_map[node] = i

    matrix = np.zeros((len(nodes), len(nodes)))

    for node, connected in connections.items():
        for target in connected:
            src_id = id_map[node]
            dst_id = id_map[target]
            matrix[src_id, dst_id] = 1
            matrix[dst_id, src_id] = 1

    if len(nodes) % 2 == 0:
        raise Exception("It's even - that's odd")
    radius = (round(math.sqrt(len(nodes))) - 1) // 2

    corners = np.where(np.sum(matrix, axis=0) == 2)[0]
    for corner in corners:
        current = corner
        previous = []
        for step in range(radius):
            neighbours = np.ndarray.tolist(np.where(matrix[current, :])[0])
            for prev in previous:
                neighbours.remove(prev)
            assert len(neighbours) == 2
            previous = neighbours.copy()
            seconds = np.ndarray.tolist(np.where((matrix[neighbours[0], :] + matrix[neighbours[1], :]) == 2)[0])
            seconds.remove(current)
            current = seconds[0]
        print(nodes[current])

    side = round(math.sqrt(len(nodes)))
    map = -np.ones((side, side), dtype=int)
    map[0,0] = corners[0]
    placed = set([corners[0]])
    next_ones = np.ndarray.tolist(np.where(matrix[corners[0], :] > 0)[0])
    map[0, 1] = next_ones[0]
    map[1, 0] = next_ones[1]
    placed.add(next_ones[0])
    placed.add(next_ones[1])

    for diagonal in range(2, 2 * side):
        for x in range(diagonal + 1):
            y = diagonal - x
            if x < side and y < side:
                known_neighbours = []
                if x > 0:
                    known_neighbours.append(map[x - 1, y])
                if y > 0:
                    known_neighbours.append(map[x, y - 1])
                if len(known_neighbours) == 1:
                    possible = np.ndarray.tolist(np.where(matrix[known_neighbours[0], :])[0])
                    for p in possible:
                        if p not in placed and np.sum(matrix[p, :]) < 4:
                            assert map[x, y] < 0
                            placed.add(p)
                            map[x, y] = p
                else:
                    for possible in np.ndarray.tolist(np.where(matrix[known_neighbours[0], :] + matrix[known_neighbours[1], :] > 1)[0]):
                        if possible not in placed:
                            assert map[x, y] < 0
                            placed.add(possible)
                            map[x, y] = possible
    #np.flip(map, 1)
    print(np.where(map == id_map['1']))
    print(np.where(map == id_map['2']))
    print(np.where(map == id_map['3']))
    if '2026' in nodes:
        print(np.where(map == id_map['2026']))




if __name__ == "__main__":
    solve("test.in")
    solve("input.in")
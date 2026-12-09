import os
import math

def solve(filename):
    filepath = os.path.join(os.path.dirname(__file__), filename)

    with open(filepath) as f:
        inputs = []
        for line in f:
            inputs.append(line.strip().split(' ')[-1])
        seed = inputs[0]
        start = int(inputs[1])
        length = int(inputs[2])

    start += 100000000000000
    seed_length_after_N_step = len(seed)
    N_needed = math.ceil(math.sqrt(1/4 + 2 * (start + length) - len(seed))-1/2)

    first_slice = seed
    last_slice = ""
    last_slice_start = 0

    N = 1
    while last_slice_start + len(last_slice) < start:
        segment_to_first = len(first_slice) < N_needed * 2
        segment_to_last = last_slice_start + N >= start
        if (segment_to_first or segment_to_last):
            segment = first_slice[(N-1):(2 * N - 1)]
            segment_reversed = segment[::-1]
        if segment_to_first:
            first_slice += segment_reversed
        if segment_to_last:
            last_slice += segment_reversed
        else:
            last_slice_start += N
        N += 1
    print(last_slice[(start- last_slice_start-1-len(seed)):(start-last_slice_start+length-len(seed)-1)])

if __name__ == "__main__":
    solve("test.in")
    solve("input.in")
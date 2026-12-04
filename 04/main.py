import os
import math

def shortest_barcode_instruction(barcode:str):
    for trial in range(1, len(barcode)):
        segments = []
        for i in range(math.ceil(len(barcode) / trial)):
            segments.append(barcode[(i * trial):min((i+1)*trial, len(barcode))])
        segments[-1] += (trial - len(segments[-1])) * '?'
        good = True
        for i in range(trial):
            place = None
            for j in range(len(segments)):
                if not segments[j][i] == '?':
                    if place is None:
                        place = segments[j][i]
                    else:
                        good = good and segments[j][i] == place
            if not good:
                break
        if good: return trial
        #print(segments)

    return len(barcode)

def solve(filename):
    filepath = os.path.join(os.path.dirname(__file__), filename)
    total = 0
    full = ""
    with open(filepath) as f:
        for line in f:
            total += shortest_barcode_instruction(line.strip())
            full += line.strip()
    print(total)
    print(shortest_barcode_instruction(full))

if __name__ == "__main__":
    solve("test.in")
    solve("input.in")
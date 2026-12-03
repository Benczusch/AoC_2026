import os

pattern = {'r':0, 'o': 1, 'y':2, 'g':3, 'b':4, 'v':5}

def solve(filename):
    filepath = os.path.join(os.path.dirname(__file__), filename)
    program = ""
    with open(filepath) as f:
        for line in f:
            program = line.strip()
    current = 0
    distance = 0

    program = sorted(program, key=lambda x:len(pattern) if pattern[x] == 0 else pattern[x], reverse=True)

    for field in program:
        next = pattern[field]
        if next <= current:
            distance += len(pattern.items())
        distance += next - current
        current = next
    print(distance)

if __name__ == "__main__":
    solve("test.in")
    solve("input.in")
import os

def solve(filename):
    filepath = os.path.join(os.path.dirname(__file__), filename)

    with open(filepath) as f:
        for line in f:
            line.strip()

if __name__ == "__main__":
    solve("test.in")
    #solve("input.in")
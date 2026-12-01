import os

def solve(filename):
    numbers = {}
    with open("01/" + filename) as f:
        for line in f:
            num = int(line.strip())
            if num in numbers:
                numbers[num] += 1
            else:
                numbers[num] = 1
        sorted_nubmers = [(k, v) for k, v in sorted(numbers.items(), key=lambda item: item[1], reverse=True)]


        #print(sorted_nubmers)
        print(sorted_nubmers[0][0] * sorted_nubmers[1][0] * sorted_nubmers[2][0])
        print(sorted_nubmers[-1][0] * sorted_nubmers[-2][0] * sorted_nubmers[-3][0])

solve("test.in")
solve("input.in")
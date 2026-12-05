import os
from itertools import zip_longest

def cleanup(time: str):
    while len(time) > 0 and time[0] == '0':
        time = time[1:]
    if len(time) == 0:
        return "0"
    return time

class operation():
    def execute(self, time: str) -> str:
        raise NotImplementedError()

class bksp(operation):
    def execute(self, time) -> str:
        return cleanup(time[:-1])

class append(operation):
    A: str
    def __init__(self, A: str):
        self.A = A
    def execute(self, time) -> str:
        return cleanup(time + self.A)

class replace(operation):
    A: str
    B: str
    def __init__(self, A: str, B: str):
        self.A = A
        self.B = B
    def execute(self, time) -> str:
        return cleanup(time.replace(self.A, self.B))

class multiply(operation):
    A: int
    def __init__(self, A: str):
        self.A = int(A)
    def execute(self, time) -> str:
        result = ""
        remainder = 0
        for digit in reversed(list(time)):
            remainder += int(digit) * self.A
            result = str(remainder % 10) + result
            remainder = remainder // 10
        return cleanup(str(remainder) + result)

class divide(operation):
    A: int
    def __init__(self, A: str):
        self.A = int(A)
    def execute(self, time) -> str:
        result = ""
        window = 0
        for digit in list(time):
            window *= 10
            window += int(digit)
            result += str(window // self.A)
            window %= self.A
        return cleanup(result)
    
class oct(operation):
    def execute(self, time) -> str:
        time_left = time
        divider = divide(8)
        result = ""
        while len(time_left) > 1 or not time_left == "0":
            result = str((int(("00" + time_left)[-3:])) % 8) + result
            time_left = divider.execute(time_left)
        return cleanup(result)

def solve(filename):
    filepath = os.path.join(os.path.dirname(__file__), filename)

    print("TEST")
    print(append("3").execute("0"))
    print(multiply("9").execute("0"))
    print(multiply("9").execute("54"))
    print(divide("7").execute("118"))
    print(replace("1", "8").execute("101"))
    print(oct().execute("173"))
    print(bksp().execute("26"))
    print("TEST END")

    operations = list[operation]()
    possible = set()
    with open(filepath) as f:
        for line in f:
            operation_strings = line.strip().split(' ')
            for opstr in operation_strings:
                opstr = opstr[1:-1]
                if "oct" in opstr:
                    operations.append(oct())
                elif "bksp" in opstr:
                    operations.append(bksp())
                elif '*' in opstr:
                    operations.append(multiply(opstr[1:]))
                elif '/' in opstr:
                    operations.append(divide(opstr[1:]))
                elif '->' in opstr:
                    operands = opstr.split('->')
                    operations.append(replace(operands[0], operands[1]))
                else:
                    operations.append(append(opstr))
    for first in operations:
        for second in operations:
            for third in operations:
                possible.add(third.execute(second.execute(first.execute("0"))))
    result = "0"
    for pos in possible:
        remainder = 0
        sum = ""
        for L, R in zip_longest(reversed(list(result)), reversed(list(pos)), fillvalue="0"):
            digitsum = int(L) + int(R) + remainder
            remainder = digitsum // 10
            sum = str(digitsum % 10) + sum
        result = (str(remainder) if remainder > 0 else "") + sum
    print(result)

    possible.clear()
    possible.add("0")
    while True:
        new_possibles = set()
        for op in operations:
            for pos in possible:
                new = op.execute(pos)
                if len(new) <= 4:
                    new_possibles.add(new)
        if possible.issuperset(new_possibles):
            break
        possible = possible.union(new_possibles)

    result = "0"
    for pos in possible:
        remainder = 0
        sum = ""
        for L, R in zip_longest(reversed(list(result)), reversed(list(pos)), fillvalue="0"):
            digitsum = int(L) + int(R) + remainder
            remainder = digitsum // 10
            sum = str(digitsum % 10) + sum
        result = (str(remainder) if remainder > 0 else "") + sum
    print(result)


if __name__ == "__main__":
    solve("test.in")
    solve("input.in")
import itertools
import time

import requests

day = 5
part1 = True
part2 = True
testing = True
active = True
timings = True

test_data = """[9] [*9] [/2] [1->9] [oct] [bksp]"""

test_data2 = test_data

test_ans1 = 4268
test_ans2 = 35332647


def parse(indata):
    return [b[1:-1] for b in indata.split()]


def multiply_base(button):
    val = int(button[1])
    def multiply(value):
        return value * val
    return multiply


def octal_base(button):
    def octal(value):
        return int(oct(value)[2:])
    return octal


def backspace_base(button):
    def backspace(value):
        val = str(value)
        if len(val) == 1:
            return 0
        return int(val[:-1])
    return backspace


def digit_base(button):
    def digit(value):
        if value == 0:
            return int(button)
        return int(str(value) + button)
    return digit


def divide_base(button):
    val = int(button[1])
    def divide(value):
        return value // val
    return divide


def replace_base(button):
    def replace(value):
        return int(str(value).replace(button[0], button[3]))
    return replace


def calc(data):
    buttons = []
    for b in data:
        if len(b) == 1:
            buttons.append(digit_base(b))
        elif b[0] == "*":
            buttons.append(multiply_base(b))
        elif b[0] == "/":
            buttons.append(divide_base(b))
        elif b[1] == "-":
            buttons.append(replace_base(b))
        elif b == "bksp":
            buttons.append(backspace_base(b))
        elif b == "oct":
            buttons.append(octal_base(b))

    numbers = set()
    for c in itertools.product(buttons, repeat=3):
        a = 0
        for p in c:
            a = p(a)
        numbers.add(a)

    return sum(numbers)


def calc2(data):
    buttons = []
    for b in data:
        if len(b) == 1:
            buttons.append(digit_base(b))
        elif b[0] == "*":
            buttons.append(multiply_base(b))
        elif b[0] == "/":
            buttons.append(divide_base(b))
        elif b[1] == "-":
            buttons.append(replace_base(b))
        elif b == "bksp":
            buttons.append(backspace_base(b))
        elif b == "oct":
            buttons.append(octal_base(b))

    numbers = {0}
    to_test = [0]
    while to_test:
        value = to_test.pop()
        for b in buttons:
            val = b(value)
            if val < 10000 and val not in numbers:
                numbers.add(val)
                to_test.append(val)
    
    return sum(numbers)


start_total = time.perf_counter()
if testing:
    if part1:
        start_test_part1 = time.perf_counter()
        test_data_p = parse(test_data)
        res1 = calc(test_data_p)
        end_test_part1 = time.perf_counter()
        print(
            f"Test part 1: {res1} ({test_ans1}){'   !!!' if res1 != test_ans1 else ''}"
        )

    if part2:
        start_test_part2 = time.perf_counter()
        test_data_p2 = parse(test_data2)
        res2 = calc2(test_data_p2)
        end_test_part2 = time.perf_counter()
        print(
            f"Test part 2: {res2} ({test_ans2}){'   !!!' if res2 != test_ans2 else ''}"
        )

if active:
    with open("cookie.dat") as f:
        cookies = {"session": f.read()}
    try:
        with open(f"{day}.txt") as f:
            raw = f.read()
    except FileNotFoundError:
        raw = requests.get(
            f"https://adventofcode.com/2026/day/{day}/input", cookies=cookies
        ).text
        with open(f"{day}.txt", "w") as outfile:
            outfile.write(raw)
    if part1:
        start_part1 = time.perf_counter()
        data = parse(raw)
        ans = calc(data)
        end_part1 = time.perf_counter()
        print(f"Part 1: {ans}")

    if part2:
        start_part2 = time.perf_counter()
        data = parse(raw)
        ans = calc2(data)
        end_part2 = time.perf_counter()
        print(f"Part 2: {ans}")

end_total = time.perf_counter()

if timings:
    print("Runtime:")
    if part1:
        if testing:
            print(f"Test 1: {end_test_part1 - start_test_part1} seconds")
        if active:
            print(f"Part 1: {end_part1 - start_part1} seconds")
    if part2:
        if testing:
            print(f"Test 2: {end_test_part2 - start_test_part2} seconds")
        if active:
            print(f"Part 2: {end_part2 - start_part2} seconds")
    print(f"Total: {end_total - start_total} seconds")
